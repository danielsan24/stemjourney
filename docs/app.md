# The tablet and phone app

`site/app/` is the StemJourney app: <https://danielsan24.github.io/stemjourney/app/>. It is one static page with plain
HTML, CSS and ES modules: no library, no font file, no analytics, no request to another host. The only outside
addresses in it are the download links to the release and the link to this repository.

It shows the judged booklets reflowed for a screen (comics panel by panel, steps to tick, places to write and draw),
the journey map, a notebook and the safety page, in the six languages of the family site. It can be installed from
Chrome and used offline. The printed booklet of every adventure stays one tap away as a PDF. The activity cards the site offers (`extras` in `site-src/episodes.json`) are in the app too, in English.

## How it is generated

Everything in `site/app/` is generated: never edit it by hand.

| made from | into |
|---|---|
| the HTML and SVG that become each booklet's PDF (`content/<id>/`, and `tools/l10n.py` for a localized edition) | `site/app/data/<dir>/*.json` (pages as blocks of text, lists, tables, comics) and `site/app/img/*.svg` (the drawings, without their words, shared by the languages) |
| `site-src/app/` (page, scripts, styles, icons, manifest, service worker) | the same files in `site/app/`; `sw.js` gets the list of files to keep and a version |
| `site-src/app/strings/<dir>/*.json` | `site/app/strings/<dir>.json` (a missing key shows the English) |

```
make app                                         # everything (macOS and Chrome, like the booklets)
.venv/bin/python tools/app/build_app.py --static # only the files of site-src/app/, after changing them
```

The build fails when the words of a page in the app differ from the words of the booklet page, or when an edition's
places to write or steps differ from the English ones. `tools/site/build_site.py` leaves `site/app/` alone.

The words of the buttons and messages (not of the booklets) are in `site-src/app/strings/`. Change the English and then
the other five folders, and copy the new English into `strings/source.json` (`make app-check` fails while a key is
missing, or its English differs from the one recorded there). A word that is rightly the same as in English goes in
`strings/same.json`.

Two small files are made by a whole `make app` and committed with it: `tools/app/margins.json` (how far the words of a
picture reach over its sides, the widest of the six languages) and `site-src/app/js/letters.js` (the letter widths of the
booklets' type, so that words in a picture keep their printed width on a device without that type). MC-1 and MA-2 draw their
comic from built files that git does not hold: put them under `scratch/webapp/inputs/<ID>/` with their path from the
repository root (`make cad`, then the episode's `make_figs.py`). The localized editions are kept in
`scratch/webapp/editions/`; without them the first build takes about three quarters of an hour.

Safety words: a picture's words about safety are repeated as text beside it (`SAFE` and `WARN` in `tools/app/blocks.py`),
and beside every step the page's bans and dangers come first (`STRONG`, `CARE`). `make app-check` proves the first.

## Test it locally

```
python3 -m http.server 8765 --directory site     # then open http://localhost:8765/app/
make app-check                                   # files, links, strings, no outside address, sizes
.venv/bin/python tools/app/e2e/run.py            # end-to-end tests in headless Chrome (tablet and phone sizes)
.venv/bin/python tools/app/e2e/steps.py          # every step screen of every booklet holds all the words of its page
.venv/bin/python tools/app/chrome.py '#/en/DY-1' --device phone --out scratch/shot.png
```

A service worker needs `localhost` or HTTPS. After a change, reload the page and accept "A new version is ready".

## What is stored on the device

Nothing is sent anywhere: there is no account, no server of ours and no tracking. The app keeps, in the browser of
this device only:

- **IndexedDB `stemjourney`**: the children's names and colours (no name is needed), notes, ticks and drawings, and how
  far each adventure is.
- **localStorage** (keys `sj.*`): language, theme, text size and similar settings.
- **Cache storage**: the app itself and the adventures you read or keep for offline use.

Clearing the site's data in the browser, or removing the app with its data, deletes all of it. Export the notes from
the Notes page first to keep them.
