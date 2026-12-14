# Puzzle Boxes

This is the complete source for Glasswing, Nacre, Vesper, Rime and Ember and their shared website. The first four correspond to public release 5 on [the cabinet site](https://glasswing-cabinet.ariustir2.chatgpt.site/).

The game logic, hint scripts, Blender models and tests contain spoilers.

## Open the collection

The release is already built. With Python 3 installed, run this from the folder containing this README.

```sh
python -m http.server 8075 --bind 127.0.0.1 --directory Website/dist
```

Open [the local cabinet](http://127.0.0.1:8075/) in a browser with WebGL 2. The web edition fetches its models over HTTP. Saves are local to the browser and site address.

## Where to edit

| Folder or file | Contents |
| --- | --- |
| [Games/Glasswing](Games/Glasswing/) | The Cabinet of Spring |
| [Games/Nacre](Games/Nacre/) | The Tide Clock |
| [Games/Vesper](Games/Vesper/) | Palace of the Sunbird, with static and animated Blender scenes |
| [Games/Rime](Games/Rime/) | The Winter Garden, including the rebuilt stag |
| [Games/Ember](Games/Ember/) | The Autumn Lantern |
| [Website/src](Website/src/) | Homepage, launcher, shared controls, game list, font and cover art |
| [Website/dist](Website/dist/) | Ready-to-serve files for the five games |
| [build.cjs](build.cjs) | Shared build for the site and offline editions |
| [Licenses](Licenses/) | Notices for Three.js, Cinzel and EB Garamond |

Each game has a packed Blender project and a **Source** folder. The entry point is **game.js**. It already includes the latest camera and input changes. The first three games previously kept these edits in a separate controls folder.

- **stage.html** contains the game’s markup and styles. The shared build fills in the fonts and shared control styles. Keep the placeholder comments in place.
- **engine.js** handles rendering. **sound.js** handles audio.
- **logic.mjs** holds the rules in Nacre, Vesper, Rime and Ember. Glasswing uses **rules.js**.
- **forge.py** runs the Blender modelling scripts. **case.bin** is the exported model used by the browser.
- **Website/src/index.html** contains the chooser and one insertion point per game. **choose.js** handles links and saved-game detection. **games.json** maps each game to its web assets.

## Rebuild and test

Use Node.js 22.12 or newer and npm. Run the following in the top-level folder. The games share a single dependency lockfile.

```sh
npm ci
npm test
npm run verify
```

The tests generate local test data in the game folders. Verification rebuilds in memory and checks all 25 files against the current **Website/dist**. Run it before editing if you want to check the original release.

| Command | Result |
| --- | --- |
| `npm run build` | Regenerates **Website/dist** from source |
| `npm run offline` | Creates a standalone HTML file in each game's **Source** folder |
| `node Website/check.cjs` | Tests the chooser, game launching and resume in Edge while the local server above runs |
| `node build.cjs --offline --test` | Builds standalone debug players for the optional browser checks |

For browser tests, install Microsoft Edge and run `npm test` first. In a game's **Source** folder run `node check.cjs` for Glasswing, Nacre or Vesper, or `node check.cjs interact through` for Rime. Run `npm run offline` again at the root before sharing any standalone players. The web build always disables debug hooks.

## Blender

The packed scenes can be opened directly. To regenerate the geometry, work in a copy of the game’s **Source** folder and use Blender 5.3.

```sh
blender -b --factory-startup --python-exit-code 1 -P forge.py
```

This writes a new static Blender scene and **case.bin** in that folder. To use a regenerated model on the site, put the new binary in the corresponding **Source** folder and run `npm run build` from the root. The web build reads the binary. Changes made manually to a Blender scene need a separate export.

Vesper’s optional animation uses **motion.json** and **screen.png**. Running `blender -b Vesper.blend -P timeline.py` in the Vesper source folder after generating the static scene writes the animated project one folder above. Work in a copy to preserve the included scene.

## Hosting

Serve only **Website/dist**. Building locally does not deploy anything.

Generated videos, temporary renders, prior revisions, personal browser data, Git history and installed dependencies are excluded.
