# Puzzle Boxes

Four mechanical puzzle games built with Blender and Three.js, plus the [shared website](https://glasswing-cabinet.ariustir2.chatgpt.site/). The playable website and all four models are included in this repository.

[Play locally](#play-locally) · [Make an edit](#make-an-edit) · [Find a box](#find-a-box) · [Rebuild a model](#rebuild-a-model) · [Offline players](#offline-players) · [Tests](#tests) · [Troubleshooting](#troubleshooting)

> **Spoiler warning** — This guide omits solutions. The rules, hints, tests, test output and Blender scenes can reveal solutions.

## Play locally

If you already have the project folder, open a terminal there. Otherwise sign in to Git with access to this private repository and run these commands.

```sh
git clone https://github.com/Apochry/puzzle-boxes-public.git
cd puzzle-boxes-public
```

**Run commands from the repository root**, the folder containing `package.json`, `Games` and `Website`, unless a step says otherwise.

1. Start the server with Python 3. This uses the included [website build](Website/dist/), so you can play without installing Node.js or Blender.

   ```sh
   python -m http.server 8075 --bind 127.0.0.1 --directory Website/dist
   ```

2. Open **[the local chooser](http://127.0.0.1:8075/)** in a browser with WebGL 2. You can also jump directly to a game below.
3. Leave this terminal running. Use a second terminal at the repository root for edits and builds. Press Ctrl+C in the server terminal to stop it.

| Game | Play locally | Edit guide and code | Packed Blender scenes |
| --- | --- | --- | --- |
| Glasswing · The Cabinet of Spring | [Open Glasswing](http://127.0.0.1:8075/?box=glasswing) | [Guide](#glasswing) · [Source](Games/Glasswing/Source/) | [Glasswing.blend](Games/Glasswing/Glasswing.blend) |
| Nacre · The Tide Clock | [Open Nacre](http://127.0.0.1:8075/?box=nacre) | [Guide](#nacre) · [Source](Games/Nacre/Source/) | [Nacre.blend](Games/Nacre/Nacre.blend) |
| Vesper · Palace of the Sunbird | [Open Vesper](http://127.0.0.1:8075/?box=vesper) | [Guide](#vesper) · [Source](Games/Vesper/Source/) | [Static](Games/Vesper/Vesper%20-%20Static.blend) · [Animated](Games/Vesper/Vesper.blend) |
| Rime · The Winter Garden | [Open Rime](http://127.0.0.1:8075/?box=rime) | [Guide](#rime) · [Source](Games/Rime/Source/) | [Rime.blend](Games/Rime/Rime.blend) |

On Windows you can substitute `py -3` for `python`. On macOS and Linux try `python3`. Keep the same browser, hostname and port to resume saves. Use a private window to try a fresh game without losing progress.

## Make an edit

Install **Node.js 22.12 or newer with npm**. One lockfile covers the whole collection. Run these once after cloning and again when the lockfile changes.

```sh
npm ci
npm run verify
```

Expect `Verified 21 website files.` Verification builds in memory and compares against the checked-in site. It leaves your files alone.

**Try a first change** — Edit the subtitle in [Nacre’s stage.html](Games/Nacre/Source/stage.html). Save it, run `npm run build`, then reload [Nacre directly](http://127.0.0.1:8075/?box=nacre) to see its title screen. The chooser skips the title screen when you click a card. To change the card too, edit [Website/src/index.html](Website/src/index.html). Undo your sample edits in the editor and rebuild when done.

| What you changed | What to run |
| --- | --- |
| Game code, title screen, styles, sounds, room image or website | `npm run build`, then refresh the browser |
| Blender geometry or data shared with the model | [Run that box’s Blender command](#rebuild-a-model), then `npm run build` |
| Standalone player | `npm run offline` after any required Blender step |
| Puzzle rules | `npm test`, then `npm run build` and play the changed section |

[build.cjs](build.cjs) always bundles **all four games**. You only need to regenerate geometry for the box you changed. There is no watcher or automatic reload. Keep the server running between builds.

## Find a box

Each game starts in `Games/<Name>/Source/game.js`. The paths below are relative to that box’s `Source` folder. Each section links to its own entry point and model builder.

### Glasswing

- [game.js](Games/Glasswing/Source/game.js) handles input, camera framing, hit testing and animation. Start with `look()`, `identify()` and `hit()` for interaction changes.
- [rules.js](Games/Glasswing/Source/rules.js) holds puzzle state and rules. See `hints.js` for guidance and `bench.js` for assembly interactions.
- [forge.py](Games/Glasswing/Source/forge.py) builds the model. Start with `cabinet.py` for the case and `ornament.py` for decorative details. Changes to `train.json` or `maze.json` affect both gameplay and geometry.

### Nacre

- [game.js](Games/Nacre/Source/game.js) handles input and inventory. Edit [views.js](Games/Nacre/Source/views.js) for camera shots and clickable areas, `mechanism.js` for moving parts and `bench.js` for assembly.
- [logic.mjs](Games/Nacre/Source/logic.mjs) defines rules and legal moves. Guidance lives in `guide.js`.
- [forge.py](Games/Nacre/Source/forge.py) assembles the geometry. Start with `chest.py` for the shell, `interior.py` for the inside and `mounts.py` for fittings.

### Vesper

- [game.js](Games/Vesper/Source/game.js) handles input. Use `views.js` for camera and hit testing, `mechanism.js` for movement and `guide.js` for hints.
- [logic.mjs](Games/Vesper/Source/logic.mjs) defines rules. If you change the city layout, keep `city.mjs` (game) and `city.json` (Blender) in sync. The module exports the same data with `export default`.
- [forge.py](Games/Vesper/Source/forge.py) loads `palace.py`, `facade.py`, `balconies.py` and `peacock.py` for the architecture and bird. The [animated Blender scene](#vesper-animation) has a separate build step.

### Rime

- [game.js](Games/Rime/Source/game.js) handles input. Use `views.js` for camera and clickable areas, `mechanism.js` for moving parts and `guide.js` for hints.
- [logic.mjs](Games/Rime/Source/logic.mjs) reads `pattern.json`, `lace.json` and `seeds.json`. Blender reads them too. Rebuild the model when these layouts change.
- [forge.py](Games/Rime/Source/forge.py) loads `body.py` for the shell and `filigree.py` for decorative work. [stag.py](Games/Rime/Source/stag.py) calls [hart.py](Games/Rime/Source/hart.py) to build the stag.

### Files in every box

Each box has its **own copy** of `engine.js` (Three.js rendering, materials and lighting), `sound.js` (audio), `room.png` (backdrop) and `stage.html` (markup and styling). Keep the `/*fonts*/` and `/*controls*/` placeholders in each stage. Vesper also uses `dawn.png`.

### The shared website

Edit [Website/src](Website/src/). The build overwrites files in `Website/dist`.

| File | Purpose |
| --- | --- |
| [index.html](Website/src/index.html) | Chooser text, cards and game templates. Preserve the four game insertion comments. |
| [cabinets.css](Website/src/cabinets.css) and the JPG/WebP covers | Chooser layout and art |
| [controls.css](Website/src/controls.css) | Control styles inserted into every game |
| [choose.js](Website/src/choose.js) | Game URLs, loading and saved-game detection |
| [games.json](Website/src/games.json) | Build-time mapping from each box to its output filenames. Update `choose.js` too if you rename a bundle, model or room. |

## Rebuild a model

Use **Blender 5.3** for geometry changes. You can open the packed scenes linked above to inspect the models. **Saving a `.blend` by hand does not update the game.** The web player loads `Source/case.bin`. There is no exporter here for arbitrary hand-edited Blender scenes.

**1. Save or commit your work first.** Edit the box’s modelling scripts in `Source`. Follow the load order in `forge.py`. The scripts share helpers from `foundry.py`. Keep part names and pivots consistent with the JavaScript that moves and selects them.

**2. Run one matching command from the repository root.** Each command runs Blender in the background and overwrites that box’s `Source/case.bin` and `Source/<Name>.blend`. Wait for Blender to finish successfully.

```sh
# Glasswing
blender -b --factory-startup --python-exit-code 1 -P Games/Glasswing/Source/forge.py

# Nacre
blender -b --factory-startup --python-exit-code 1 -P Games/Nacre/Source/forge.py

# Vesper
blender -b --factory-startup --python-exit-code 1 -P Games/Vesper/Source/forge.py

# Rime
blender -b --factory-startup --python-exit-code 1 -P Games/Rime/Source/forge.py
```

If PowerShell cannot find `blender`, use the full executable path. For example, adjust this path to your installation.

```powershell
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --factory-startup --python-exit-code 1 -P Games/Rime/Source/forge.py
```

**3. Rebuild and test the site.** Each box’s `pour.py` exports the browser model automatically. After these commands finish, refresh the local game to inspect the result.

```sh
npm run build
npm run verify
npm test
```

**4. Update the packed scene if needed.** Open the generated scene and inspect it first. Copy it to the destination below when ready. The generated scene inside `Source` is ignored by Git.

| Generated scene | Tracked scene to update | Browser model written by the web build |
| --- | --- | --- |
| `Games/Glasswing/Source/Glasswing.blend` | `Games/Glasswing/Glasswing.blend` | `Website/dist/case.bin` |
| `Games/Nacre/Source/Nacre.blend` | `Games/Nacre/Nacre.blend` | `Website/dist/tide.bin` |
| `Games/Vesper/Source/Vesper.blend` | `Games/Vesper/Vesper - Static.blend` | `Website/dist/sunbird.bin` |
| `Games/Rime/Source/Rime.blend` | `Games/Rime/Rime.blend` | `Website/dist/rime.bin` |

### Vesper animation

The browser game works with the static export. To recreate the animated Blender project, run Vesper’s `forge.py` first. The following command uses the generated static scene, `motion.json`, `screen.png` and `dawn.png`.

> **This overwrites the tracked animated scene at `Games/Vesper/Vesper.blend`.** Save any manual work elsewhere first.

```sh
blender -b Games/Vesper/Source/Vesper.blend --python-exit-code 1 -P Games/Vesper/Source/timeline.py
```

## Offline players

Run `npm run offline` to create four self-contained HTML files. Open any one directly in a browser. Each embeds its own code, fonts, images and model. You can copy the file to another machine.

```text
Games/Glasswing/Source/Glasswing.html
Games/Nacre/Source/Nacre.html
Games/Vesper/Source/Vesper.html
Games/Rime/Source/Rime.html
```

These files are ignored by Git. Rebuild them separately after edits. The website build leaves them untouched.

## Tests

| Command from the root | What it checks |
| --- | --- |
| `npm test` | All four games’ logic checks. Also generates data used by the browser walkthroughs. |
| `npm run verify` | Checks that the 21 files in `Website/dist` match a fresh build. Run after `npm run build` to check your updates. |
| `node Website/check.cjs` | With the local server running on port 8075, opens the chooser in Microsoft Edge, launches every game, checks Continue labels and reopens a Rime save. Writes `boxes*.jpg` screenshots in the current directory. |

### Optional browser walkthroughs

Install Microsoft Edge. These use the `playwright-core` dependency installed by `npm ci`. Prepare standalone players with test controls enabled.

```sh
npm test
node build.cjs --offline --test
```

Open a terminal **in the indicated folder** and run the matching command. No server is needed for these tests.

| Working directory | Command |
| --- | --- |
| `Games/Glasswing/Source` | `node check.cjs` |
| `Games/Nacre/Source` | `node check.cjs` |
| `Games/Vesper/Source` | `node check.cjs` |
| `Games/Rime/Source` | `node check.cjs interact through` |

Return to the repository root and run **`npm run offline` before sharing any HTML players**. This replaces the debug players with normal builds. The website always builds with debug controls disabled.

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| Blank screen or model fails to load | Use the HTTP link above. Opening `Website/dist/index.html` directly can block model requests. Check that WebGL 2 is enabled. |
| Port 8075 is busy | Choose another port in the Python command and browser URL. The website test expects 8075. |
| PowerShell blocks `npm.ps1` | Use `npm.cmd` in place of `npm`, for example `npm.cmd ci`. |
| Changes are missing | Check that you edited `Source` or `Website/src`, rebuild the correct output, then hard-refresh with Ctrl+Shift+R or Cmd+Shift+R. Model edits need the Blender step first. |
| Verification reports differences | Before editing, check `git status`, the Node version and `npm ci`. After edits, run `npm run build` and verify again. Keep extra files out of `Website/dist`. |
| A walkthrough cannot find test data or times out waiting for `window.test` | Run `npm test` and `node build.cjs --offline --test` at the root, then retry inside the game’s `Source` folder. |

## Saving and hosting changes

Review `git status --short` before committing. Include your source edits, any regenerated `Source/case.bin`, updated packed scenes and the corresponding `Website/dist` files. Leave generated screenshots, test saves and standalone players out of the commit.

Serve **only `Website/dist`**. Local builds do not deploy anything.

The original collection corresponds to public release 5. Third-party notices for Three.js, Cinzel and EB Garamond are in [Licenses](Licenses/).
