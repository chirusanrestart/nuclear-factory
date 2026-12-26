# Nucleardustry fantasy-industrial design

## Intent

Make the existing Mindustry JavaScript mod install and load reliably on Android while giving its nuclear-industrial theme a coherent fictional setting. Mindustry's late-game factory progression makes a high-output energy branch a natural fit.

## Goals

- Preserve the current JavaScript mod architecture and Mindustry minimum version 160.7.
- Add an entirely fictional resource chain: Nucleário ore, Nucleário cells, a refinery, and a generator.
- Give every new item and block the correctly named PNG sprite and Portuguese bundle labels.
- Produce a ZIP with mod.hjson at archive root for manual Android import.
- Validate JavaScript syntax, sprite dimensions/format, required content references, and archive layout in GitHub Actions.

## Non-goals

- Reproducing real nuclear materials, chemistry, or engineering.
- Reintroducing the abandoned Java/Gradle build.
- Adding a campaign tech tree or additional weapon systems in this milestone.

## Approaches

1. **JavaScript-only (chosen):** extends the existing scripts/main.js, uses the built-in Mindustry content classes, and avoids Android/Gradle dependencies. This matches the current default branch and supports GitHub-based installation.
2. **Java/JAR:** requires restoring the old Java project and compiling Android-compatible bytecode. It adds needless build complexity for the current content scope.
3. **HJSON-only:** could define static content, but the existing project already uses JavaScript and the generator/refinery setup is easier to maintain there.

## Game logic

Nucleário is a fictional high-density energy mineral. Its ore is mined, a refinery combines it with silicon to create an energy cell, and a large generator consumes those cells. The refinery uses 2 Nucleário + 1 silicon per cell; the generator produces 9 power units per tick while a cell lasts 18 seconds. The generator has no custom destructive explosion behavior.

## Constraints

- Mod ID remains nuclear-factory; display name becomes Nucleardustry.
- minGameVersion remains 160.7.
- Item sprites are 32×32 RGBA PNG; ore variants are 32×32; the 2×2 refinery is 64×64; the 3×3 generator is 96×96.
- ZIP paths must start with mod.hjson, scripts/, sprites/, and bundles/ at the archive root, not under an enclosing project folder.
- GitHub Actions uses current Node 24-compatible major versions of official actions.
