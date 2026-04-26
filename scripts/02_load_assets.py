"""
02_load_assets.py — parse YAML blocks from docs/assets/beatemup_alchemy/*.md
and load them into alchemical_images.db.

Each asset .md ends with one or more ```yaml fenced blocks containing the
machine-extractable representation. We extract those, parse, and insert.
"""
import json
import re
import sqlite3
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "db" / "alchemical_images.db"
ASSETS_DIR = ROOT / "docs" / "assets" / "beatemup_alchemy"

YAML_BLOCK_RE = re.compile(r"```yaml\n(.*?)\n```", re.DOTALL)


def extract_yaml_blocks(md_text: str):
    return [yaml.safe_load(m.group(1)) for m in YAML_BLOCK_RE.finditer(md_text)]


def first_with_key(blocks, key):
    for b in blocks:
        if isinstance(b, dict) and key in b:
            return b[key]
    return None


def jsonify(value):
    """Serialize lists/dicts to JSON for storage."""
    if value is None:
        return None
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False)
    return value


def load_palette(conn, blocks):
    palette_root = first_with_key(blocks, "palette")
    if not palette_root:
        return 0
    rows = palette_root.get("colors", [])
    n = 0
    for r in rows:
        rgb = r.get("rgb")
        conn.execute(
            "INSERT OR REPLACE INTO palette_colors (idx, slug, hex, r, g, b, color_group) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                r["idx"], r["slug"], r.get("hex"),
                rgb[0] if rgb else None, rgb[1] if rgb else None, rgb[2] if rgb else None,
                r.get("group"),
            ),
        )
        n += 1
    return n


def load_source_works(conn, blocks):
    rows = first_with_key(blocks, "source_works") or []
    n = 0
    for r in rows:
        conn.execute(
            "INSERT OR REPLACE INTO source_works "
            "(slug, full_title, author, date_text, language, region, work_type, license, "
            " image_target, primary_url, xref_db, status) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                r["slug"], r.get("full_title"), r.get("author"), str(r.get("date", "")),
                r.get("language"), r.get("region"), r.get("work_type"), r.get("license"),
                r.get("image_target"), r.get("primary_url"), r.get("xref_db"), r.get("status"),
            ),
        )
        n += 1
    return n


def load_icon_tags(conn, blocks):
    rows = first_with_key(blocks, "icon_tags") or []
    n = 0
    for r in rows:
        conn.execute(
            "INSERT OR REPLACE INTO icon_tags (tag_slug, category, display_label) "
            "VALUES (?, ?, ?)",
            (r["slug"], r["category"], r.get("display") or r["slug"].replace("_", " ").title()),
        )
        n += 1
    return n


def load_materials(conn, blocks):
    rows = first_with_key(blocks, "materials") or []
    n = 0
    for r in rows:
        physics = r.get("physics", {}) or {}
        stats = r.get("game_stats", {}) or {}
        conn.execute(
            "INSERT OR REPLACE INTO materials "
            "(slug, display, periods, found_in, thermal_limit_c, compressive_mpa, "
            " impact_toughness, density_gcc, failure_modes, hp, threshold_thermal, "
            " threshold_impact, threshold_pressure, cite, note) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                r["slug"], r.get("display"), str(r.get("periods")),
                jsonify(r.get("found_in")),
                physics.get("thermal_limit_c"),
                physics.get("compressive_mpa"),
                physics.get("impact_toughness_jcm2"),
                physics.get("density_gcc"),
                jsonify(r.get("failure_modes")),
                stats.get("hp"),
                stats.get("threshold_thermal"),
                stats.get("threshold_impact"),
                stats.get("threshold_pressure"),
                r.get("cite"),
                r.get("note"),
            ),
        )
        n += 1
    return n


def load_furniture(conn, blocks):
    rows = first_with_key(blocks, "furniture") or []
    n = 0
    n_mat = 0
    for r in rows:
        sprite = r.get("sprite", {}) or {}
        size = sprite.get("size") or [None, None]
        on_break = r.get("on_break", {}) or {}
        cascade = on_break.get("cascade") or r.get("cascade_risk") or r.get("cascade_chain")
        conn.execute(
            "INSERT OR REPLACE INTO furniture "
            "(slug, display, category, period, typical_contents, hp, primary_failure, "
            " secondary_failure, cascade_chain, sprite_size_w, sprite_size_h, cite) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                r["slug"], r.get("display"), r.get("category"), str(r.get("period", "")),
                jsonify(r.get("typical_contents")),
                r.get("hp") or r.get("rack_hp"),
                r.get("primary_failure"),
                r.get("secondary_failure"),
                cascade,
                size[0], size[1],
                r.get("cite"),
            ),
        )
        n += 1
        # join table — only for entries that specify materials as list-of-dicts
        materials = r.get("materials")
        if isinstance(materials, list):
            for m in materials:
                if isinstance(m, dict):
                    conn.execute(
                        "INSERT OR REPLACE INTO furniture_materials "
                        "(furniture_slug, material_slug, weight, role) VALUES (?, ?, ?, ?)",
                        (r["slug"], m["slug"], m.get("weight"), m.get("role")),
                    )
                    n_mat += 1
                elif isinstance(m, str):
                    conn.execute(
                        "INSERT OR REPLACE INTO furniture_materials "
                        "(furniture_slug, material_slug, weight, role) VALUES (?, ?, ?, ?)",
                        (r["slug"], m, None, None),
                    )
                    n_mat += 1
    return n, n_mat


def load_failure_modes(conn, blocks):
    rows = first_with_key(blocks, "failure_modes") or []
    n = 0
    for r in rows:
        conn.execute(
            "INSERT OR REPLACE INTO failure_modes "
            "(slug, trigger_type, trigger_threshold, applies_to, spawns, duration_frames, "
            " radius_px, damage_type, damage, status_inflicted, cite, note) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                r["slug"], r.get("trigger_type"), r.get("trigger_threshold"),
                jsonify(r.get("applies_to")),
                jsonify(r.get("spawns")),
                r.get("duration_frames"), r.get("radius_px"),
                r.get("damage_type"), r.get("damage"),
                r.get("status_inflicted"), r.get("cite"), r.get("note"),
            ),
        )
        n += 1
    return n


def load_cascades(conn, blocks):
    rows = first_with_key(blocks, "cascade_chains") or []
    n = 0
    for r in rows:
        conn.execute(
            "INSERT OR REPLACE INTO cascade_chains "
            "(chain_id, name, cite, rarity, phase, trigger, steps_json) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                r["id"], r.get("name"), r.get("cite"), r.get("rarity"), r.get("phase"),
                r.get("trigger"), jsonify(r.get("steps")),
            ),
        )
        n += 1
    return n


def load_status_states(conn, blocks):
    rows = first_with_key(blocks, "body_status_states") or []
    n = 0
    for r in rows:
        conn.execute(
            "INSERT OR REPLACE INTO body_status_states "
            "(slug, body_class, monster, species, medical, alchemical, duration_frames, "
            " damage_per_tick, movement_modifier, attack_modifier, palette_swap, animation, "
            " cures, note) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                r["slug"], r.get("body_class"), r.get("monster"), r.get("species"),
                r.get("medical"), r.get("alchemical"), r.get("duration_frames"),
                r.get("damage_per_tick"),
                str(r.get("movement_modifier")), str(r.get("attack_modifier")),
                r.get("palette_swap"), r.get("animation"),
                jsonify(r.get("cures")),
                r.get("note"),
            ),
        )
        n += 1
    return n


def load_bestiary(conn, blocks):
    rows = first_with_key(blocks, "bestiary") or []
    n = 0
    for r in rows:
        size = r.get("size") or [r.get("sprite_w"), r.get("sprite_h")]
        conn.execute(
            "INSERT OR REPLACE INTO bestiary "
            "(slug, iconography, alchemical_meaning, hp, attack, speed, sprite_w, sprite_h, "
            " resists_json, weak_to_json, states, special, drops, role) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                r["slug"], jsonify(r.get("iconography")),
                r.get("alchemical_meaning"),
                r.get("hp") or r.get("hp_per_instance"),
                r.get("attack"), r.get("speed") or r.get("speed_water") or 0,
                size[0] if size else None, size[1] if size else None,
                jsonify(r.get("resists") or r.get("resists_when_displayed") or r.get("resists_sol_side")),
                jsonify(r.get("weak_to")),
                jsonify(r.get("states")),
                r.get("special"),
                jsonify(r.get("drops")),
                r.get("role"),
            ),
        )
        n += 1
    return n


def load_cures(conn, blocks):
    rows = first_with_key(blocks, "cures") or []
    n = 0
    for r in rows:
        cures = r.get("cures")
        cures_str = (
            json.dumps(cures, ensure_ascii=False) if isinstance(cures, (list, dict)) else cures
        )
        conn.execute(
            "INSERT OR REPLACE INTO cures "
            "(slug, cure_type, cures, cure_strength, ingredients, process, "
            " duration_apply_frames, side_effects, availability, scholarly_link) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                r["slug"], r.get("type"), cures_str, r.get("cure_strength"),
                jsonify(r.get("ingredients")),
                r.get("process"), r.get("duration_apply_frames"),
                jsonify(r.get("side_effects")),
                r.get("availability"), r.get("scholarly_link"),
            ),
        )
        n += 1
    return n


def main():
    conn = sqlite3.connect(DB_PATH)
    summary = {}
    try:
        for md_path in sorted(ASSETS_DIR.glob("*.md")):
            text = md_path.read_text(encoding="utf-8")
            blocks = extract_yaml_blocks(text)
            if not blocks:
                continue

            base = md_path.stem
            if "PALETTE" in base:
                summary[base] = ("palette_colors", load_palette(conn, blocks))
            elif "SOURCE_WORKS" in base:
                summary[base] = ("source_works", load_source_works(conn, blocks))
            elif "ICON_TAGS" in base:
                summary[base] = ("icon_tags", load_icon_tags(conn, blocks))
            elif "MATERIALS" in base:
                summary[base] = ("materials", load_materials(conn, blocks))
            elif "FURNITURE" in base:
                fn, fmn = load_furniture(conn, blocks)
                summary[base] = (f"furniture(+materials_join {fmn})", fn)
            elif "FAILURE_MODES" in base:
                summary[base] = ("failure_modes", load_failure_modes(conn, blocks))
            elif "CASCADE_CHAINS" in base:
                summary[base] = ("cascade_chains", load_cascades(conn, blocks))
            elif "BODY_STATUS_STATES" in base:
                summary[base] = ("body_status_states", load_status_states(conn, blocks))
            elif "BESTIARY" in base:
                summary[base] = ("bestiary", load_bestiary(conn, blocks))
            elif "CURES" in base:
                summary[base] = ("cures", load_cures(conn, blocks))

        for fname, (table, count) in summary.items():
            conn.execute(
                "INSERT INTO pipeline_log (script, action, table_name, rows_affected, notes) "
                "VALUES (?, ?, ?, ?, ?)",
                ("02_load_assets.py", "LOAD", table, count, fname),
            )
        conn.commit()
    finally:
        conn.close()

    print("Loaded:")
    for fname, (table, count) in summary.items():
        print(f"  {fname:35s} -> {table:35s} {count} rows")


if __name__ == "__main__":
    main()
