# Nucleardustry Fantasy Mod Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship an Android-importable JavaScript mod ZIP with fictional Nucleário mining, refining, and power generation.

**Architecture:** Keep all Mindustry content in `scripts/main.js`; store names/descriptions in the mod bundle and textures under `sprites/items` and `sprites/blocks`. A small Python packager creates a root-correct ZIP, while unit tests and GitHub Actions validate the source and package.

**Tech Stack:** Mindustry JavaScript mod API, Python 3 standard library, Node.js syntax check, GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-26-nucleardustry-fantasy-design.md`

## Global Constraints

- `minGameVersion` remains `160.7`.
- Mod ID remains `nuclear-factory`.
- The Nucleário resource chain is fictional and uses only abstract game mechanics.
- Do not restore the Java/Gradle pipeline.
- Mindustry sprite images use 8-bit RGBA PNG at `32 × block-size` pixels.
- The install ZIP must contain `mod.hjson` at its root.

## Review Focus

- Any missing or incorrectly dimensioned sprite must fail validation before packaging.
- ZIP must not include a project-folder prefix that prevents import.
- JavaScript syntax must be checked independently of Python structural tests.
- The refinery must create cells from the declared inputs; the generator must consume cells.
- Bundle keys must match the mod ID and exact item/block IDs.

---

### Task 1: Content, sprites, tests, and Android package

**Files:**
- Modify: `mod.hjson`, `scripts/main.js`
- Create: `bundles/bundle.properties`
- Create: `sprites/items/*.png`, `sprites/blocks/*.png`
- Create: `tools/package_mod.py`, `tests/test_mod_package.py`
- Modify: `.github/workflows/build.yml`, `README.md`

**Interfaces:**
- `tools/package_mod.py` creates `dist/Nucleardustry.zip` with `mod.hjson` at archive root.
- `scripts/main.js` registers `nucleario`, `celula-nucleario`, `ore-nucleario`, `nucleario-refinery`, and `nucleario-reactor`.

- [x] **Step 1: Write tests for the metadata, content chain, sprite PNG format/dimensions, bundle keys, and ZIP root layout.**
- [x] **Step 2: Run `python3 -m unittest discover -s tests -v` and confirm the tests fail against the current mod.**
- [x] **Step 3: Implement the JavaScript content and add the required original pixel-art PNG assets.**
- [x] **Step 4: Implement `tools/package_mod.py` and update the metadata/README.**
- [x] **Step 5: Replace the obsolete Android/Gradle workflow with Node syntax validation, Python tests, ZIP packaging, and artifact upload.**
- [x] **Step 6: Run `node --check scripts/main.js`, `python3 -m unittest discover -s tests -v`, and `python3 tools/package_mod.py`; inspect the ZIP entries.**
