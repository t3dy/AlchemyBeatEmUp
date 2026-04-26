-- alchemical_images.db schema
-- Companion DB for the beat-em-up alchemy project. Hosts the image catalog,
-- the asset taxonomies (furniture, materials, cascades, statuses, etc.),
-- and cross-links to the scholarly DBs.

PRAGMA foreign_keys = ON;

-- ===== Image database (Report 01) =====

CREATE TABLE IF NOT EXISTS source_works (
    work_id          INTEGER PRIMARY KEY,
    slug             TEXT UNIQUE NOT NULL,
    full_title       TEXT,
    author           TEXT,
    date_text        TEXT,
    language         TEXT,
    region           TEXT,
    work_type        TEXT,
    license          TEXT,
    image_target     INTEGER,
    primary_url      TEXT,
    xref_db          TEXT,
    status           TEXT
);

CREATE TABLE IF NOT EXISTS images (
    image_id         INTEGER PRIMARY KEY,
    work_slug        TEXT REFERENCES source_works(slug),
    folio            TEXT,
    caption          TEXT,
    scene_summary    TEXT,
    master_path      TEXT,
    web_path         TEXT,
    pixel_path       TEXT,
    thumbnail_path   TEXT,
    width_px         INTEGER,
    height_px        INTEGER,
    license          TEXT,
    source_url       TEXT,
    retrieved_at     TEXT,
    source_method    TEXT,
    review_status    TEXT DEFAULT 'DRAFT'
);

CREATE TABLE IF NOT EXISTS icon_tags (
    tag_slug         TEXT PRIMARY KEY,
    category         TEXT NOT NULL,
    display_label    TEXT,
    description      TEXT
);

CREATE TABLE IF NOT EXISTS image_tags (
    image_id         INTEGER REFERENCES images(image_id),
    tag_slug         TEXT REFERENCES icon_tags(tag_slug),
    confidence       TEXT,
    PRIMARY KEY (image_id, tag_slug)
);

-- ===== Asset taxonomies (Assets 04-10) =====

CREATE TABLE IF NOT EXISTS palette_colors (
    idx              INTEGER PRIMARY KEY,
    slug             TEXT UNIQUE NOT NULL,
    hex              TEXT,
    r                INTEGER,
    g                INTEGER,
    b                INTEGER,
    color_group      TEXT
);

CREATE TABLE IF NOT EXISTS materials (
    slug             TEXT PRIMARY KEY,
    display          TEXT,
    periods          TEXT,
    found_in         TEXT,
    thermal_limit_c  REAL,
    compressive_mpa  REAL,
    impact_toughness REAL,
    density_gcc      REAL,
    failure_modes    TEXT,
    hp               INTEGER,
    threshold_thermal INTEGER,
    threshold_impact INTEGER,
    threshold_pressure INTEGER,
    cite             TEXT,
    note             TEXT
);

CREATE TABLE IF NOT EXISTS furniture (
    slug             TEXT PRIMARY KEY,
    display          TEXT,
    category         TEXT,
    period           TEXT,
    typical_contents TEXT,
    hp               INTEGER,
    primary_failure  TEXT,
    secondary_failure TEXT,
    cascade_chain    TEXT,
    sprite_size_w    INTEGER,
    sprite_size_h    INTEGER,
    cite             TEXT
);

CREATE TABLE IF NOT EXISTS furniture_materials (
    furniture_slug   TEXT REFERENCES furniture(slug),
    material_slug    TEXT REFERENCES materials(slug),
    weight           REAL,
    role             TEXT,
    PRIMARY KEY (furniture_slug, material_slug)
);

CREATE TABLE IF NOT EXISTS failure_modes (
    slug             TEXT PRIMARY KEY,
    trigger_type     TEXT,
    trigger_threshold REAL,
    applies_to       TEXT,
    spawns           TEXT,
    duration_frames  INTEGER,
    radius_px        INTEGER,
    damage_type      TEXT,
    damage           REAL,
    status_inflicted TEXT,
    cite             TEXT,
    note             TEXT
);

CREATE TABLE IF NOT EXISTS cascade_chains (
    chain_id         TEXT PRIMARY KEY,
    name             TEXT,
    cite             TEXT,
    rarity           TEXT,
    phase            INTEGER,
    trigger          TEXT,
    steps_json       TEXT
);

CREATE TABLE IF NOT EXISTS body_status_states (
    slug             TEXT PRIMARY KEY,
    body_class       TEXT,
    monster          TEXT,
    species          TEXT,
    medical          TEXT,
    alchemical       TEXT,
    duration_frames  INTEGER,
    damage_per_tick  REAL,
    movement_modifier TEXT,
    attack_modifier  TEXT,
    palette_swap     TEXT,
    animation        TEXT,
    cures            TEXT,
    note             TEXT
);

CREATE TABLE IF NOT EXISTS bestiary (
    slug             TEXT PRIMARY KEY,
    iconography      TEXT,
    alchemical_meaning TEXT,
    hp               INTEGER,
    attack           INTEGER,
    speed            INTEGER,
    sprite_w         INTEGER,
    sprite_h         INTEGER,
    resists_json     TEXT,
    weak_to_json     TEXT,
    states           TEXT,
    special          TEXT,
    drops            TEXT,
    role             TEXT
);

CREATE TABLE IF NOT EXISTS cures (
    slug             TEXT PRIMARY KEY,
    cure_type        TEXT,
    cures            TEXT,
    cure_strength    REAL,
    ingredients      TEXT,
    process          TEXT,
    duration_apply_frames INTEGER,
    side_effects     TEXT,
    availability     TEXT,
    scholarly_link   TEXT
);

-- ===== Pipeline log (provenance) =====

CREATE TABLE IF NOT EXISTS pipeline_log (
    log_id           INTEGER PRIMARY KEY AUTOINCREMENT,
    run_at           TEXT DEFAULT CURRENT_TIMESTAMP,
    script           TEXT,
    action           TEXT,
    table_name       TEXT,
    rows_affected    INTEGER,
    notes            TEXT
);
