# Elay Guez — M.Sc. thesis talk

A 26-slide talk on whether a single Central Executive Search Process governs search in space,
creativity and information. Built as one self-contained HTML file: open `Grove_Bento.html` in any
browser, arrow keys or click to advance, `r` to replay a slide's animation.

## Layout

```
bento.html            the deck's source: slide definitions, the drawing functions, the engine
Grove_Bento.html      the built deck, every font, image and video inlined. This is what you present
references.md         every source behind the slides: the design reference, papers, pre-registrations,
                      which data file each figure is computed from, and the axis conventions
tools/build.py        inlines assets into Grove_Bento.html and fails loudly on any unreplaced one
tools/shot.py         headless check: renders every slide, catches page errors, and reports
                      anything that overflows the frame or spills out of its cell
assets/               fonts, generated figures, library figures, the EDA thumbnails, the data JSON
mocks/                the design explorations the deck's slides were chosen from
```

## Building

```
python3 tools/build.py     # writes Grove_Bento.html
python3 tools/shot.py      # renders shotsB/01..26.png and reports errors, overflow and spill
```

`build.py` expects to sit next to `bento.html`; run it from the repo root. `shot.py` needs
Playwright with Chromium.

## Where the numbers come from

Nothing on a results slide is typed by hand. Effect sizes and confidence intervals are computed
from the participant-level files named in `references.md`, and the two overlapping distributions on
slide 24 are a kernel density estimate over the 138 participants of Study 2. Every effect is
reported as clumpy minus diffuse, so the axis is labelled by group rather than by hypothesis.

## Design reference

The bento layout comes from https://dribbble.com/shots/23784886-Bento-Style-Presentation

## Putting it online (Vercel)

The deck is one static file, so there is nothing to build on the server.

```
npm i -g vercel        # once
vercel login           # once
vercel --prod          # from the repo root
```

`vercel.json` rewrites `/` to `Grove_Bento.html`, so the root URL opens the deck, and
`.vercelignore` keeps the build inputs out of the deployment, which makes each deploy about
9 MB instead of 30. Connecting the GitHub repo in the Vercel dashboard instead gives you a
deploy on every push, with no CLI.

The deck embeds its own fonts, images and the two screen recordings, so it also works offline
and from a USB stick. Nothing is fetched at runtime.
