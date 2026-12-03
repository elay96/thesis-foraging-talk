---
name: bento-deck
description: The bento design system behind Elay's thesis talk deck: tokens, fonts, geometry, the slide and step API, build and screenshot checks, and the review-before-change rule. Use for any slide work in thesis-foraging-talk.
---

# The bento deck

Elay's Technion thesis talk. One self-contained HTML file, 1920x1080, driven by arrow keys.
The layout system is measured from <https://dribbble.com/shots/23784886-Bento-Style-Presentation>.

## The repo

`~/Documents/repos/thesis-foraging-talk` on his machine.

| Path | What it is |
|---|---|
| `bento.html` | The source. Every slide, every drawing, every style. Edit this. |
| `Grove_Bento.html` | The built deck: same file with every asset inlined as base64. Never edit. |
| `tools/build.py` | Inlines the assets, asserts no placeholder survived, writes `Grove_Bento.html`. |
| `tools/shot.py` | Renders every slide with Playwright and reports page errors, frame overflow and cell spill. |
| `assets/` | Source images, video, fonts. Referenced by `__PLACEHOLDER__` tokens in `bento.html`. |
| `mocks/` | Scratch HTML for exploring ideas. Not part of the build. |
| `_attic/` | Frozen, read-only, cut work. Copy out before touching; `chmod u+w` after. |
| `references.md` | Every citation on every slide, and where each figure came from. Keep it current. |

Deploy: `vercel.json` rewrites `/` to `/Grove_Bento.html`. `.vercelignore` keeps
`assets/ mocks/ tools/ bento.html shotsB/ _attic/` off the deploy.

## Always, in this order

```bash
python3 tools/build.py     # writes Grove_Bento.html, asserts every placeholder resolved
python3 tools/shot.py      # errors / frame overflow / cell spill, plus shotsB/NN.png
```

Then **read the PNGs**. `shot.py` catches geometry, not ugliness: overlapping text inside
its own box, a clipped descender, an icon that reads as a blob. Only your own eyes catch those.
`errors: none` is necessary, not sufficient.

## Geometry

Frame is exactly 1920x1080. `fit()` scales it by `min(w/1920, h/1080)` with
`transform-origin:0 0`, so every number below is in frame pixels and never changes.

```js
const M=64, G=26;          // outer margin, gap between cells
```

- Full-bleed cell: `{x:M, y:M, w:1792, h:952}`  (1792 = 1920-2M, 952 = 1080-2M)
- With a footer line: `h:884`, then `'<div class="pagefoot" style="top:986px">...'`
- A `.cell` has `border-radius:28` and `padding:52`, so a full-width drawing inside one
  is **1688 wide** (1792 - 2*52). SVGs use `viewBox="0 0 1688 H"`.

## Tokens

```
--page #FFFFFF   --cell #F4F6F8   --ink #111315   --mut #6B737B   --say #39414A
--acc  #D98B1E   --accink #8A5A14 --line #A9B5A6  --leaf #EDF1EC
--c1 #E8615C  --c2 #F6C38A  --c3 #7FD6CB  --c4 #2E96CF
--c5 #F3DC45  --c6 #9A7FEA  --c7 #17B888  --c8 #A9CDF6
```

## Fonts

`assets/fonts2/embed4.css` carries eight `@font-face` rules, every one a base64 woff with
`font-display:block`. Nothing is fetched at runtime, so the built file renders identically
offline and on any machine.

| Family | Faces in the file | Used by the deck |
|---|---|---|
| `Pop` | 300, 400, 400 italic, 500, 700 | 400, 500, 700 |
| `Lora` | 400, 400 italic, 700 | none |

`--f: "Pop", system-ui, sans-serif` is the only family the deck sets. Lora and Pop 300 are
embedded but never referenced; they report `unloaded` at runtime. Leave them, they cost
nothing until used, but do not assume a serif is wired up.

**There is no 600 face.** The deck writes `font-weight:600` everywhere, including `.hl`, and
CSS resolves it upward to the 700 file. So in this deck 600 and 700 render identically, and
500 is the only true medium. Write 600 to match the existing source, or 700 if you prefer
honesty; they produce the same pixels. Never expect a weight between 500 and 700.

In SVG, set `font-family` through the `.es text{font-family:var(--f)}` pattern or inherit it;
a bare `<text>` inside `.vis` already inherits `Pop` from `body`.

The palette is used **by job, not by decoration**. In the deck's own words: amber is food
found and the path taken; the pill palette appears only where many words share one rule.
On any new slide, pick one rule, state it in a comment, and hold it: on the axioms slide
mint meant "the preferred option" and nothing else was mint; red was reserved for the
next slide, where something breaks.

## Type scale

| Class | Size | Notes |
|---|---|---|
| `.hl` | 86 / 600 / -.034em / 1.06 | one headline per cell |
| `.cell.h .hl` | 62 | |
| `.cell.m .hl` | 56 | |
| `.cell.s .hl` | 48 | |
| `.cell.giant .hl` | 158 / 1.0 | the title and the thank-you |
| `.cell.xl .hl` | max-width 1560 | stops a headline running the full width |
| `.say` | 38 / 1.34, top 28 | the one line under the headline |
| `.say.lead` | 52 | a statement slide with no graphic |
| `.vis` | margin-top 44 | wrapper for an SVG or image |
| `.pagefoot` | 27, `--mut` | left/right 64, `top` set inline |
| `.src` | 24, `--mut` | a source line inside a cell |
| `.fig` / `.figs` | 104 / 28 | big number and its caption, tabular-nums |

Size strings combine: `size:'xl center'`, `size:'col h'`, `size:'plate wallcell'`.
`center` centres the cell's content vertically, `col` makes it a column, `plate` drops the
padding for a full-bleed picture.

### How long a headline can be

Measured in the real font at 86 / 600 / -.034em, inside a full-bleed cell (1688 of inner width):

- **36 characters is safe** on one line.
- 39 characters is the hard edge: *"The Relationship Between Spatial Search"* measures 1684 of
  the 1688 available.
- `.cell.xl .hl` caps the line at 1560, which is the same ~36 characters, deliberately.

So when a headline wraps and you did not want it to, cut to 36. "A closer look at the third
one" (30) sits comfortably; "The decision changes with the environment" (40) wraps. A wrapped
headline is not a failure, but it pushes everything below it down by about 90, which is how
most of this deck's spill bugs started.

### Highlighting one word

```html
<span class="mk">foraging</span>
```

The deck's marker pen is yellow `--c5`, radius 8, padding 2px 10px, with
`box-decoration-break:clone` so it survives a line break.

**It is scoped.** The rule exists only as `.big .mk` and `.rd .rdb .mk`. A `class="mk"`
anywhere else inherits the unrelated SVG rule `.mk{fill:var(--ink)}` and does nothing visible.
To highlight inside an `.hl` or a `.say`, add a scoped rule of your own rather than widening
`.mk`; a gradient marker that stops above the baseline reads better on descenders:

```css
.hl .mark{background:linear-gradient(transparent 46%,#9FE3D6 46%,#9FE3D6 86%,transparent 86%);
          padding:0 .05em}
```

## Builders

```js
cell({x,y,w,h, size, attr, top, hl, say, body, vis, visx})
photoCell({x,y,w,h, size, shot, layer, hl, say})   // scrims top and bottom, white type
nums([['41','participants'], ...])                  // .fig over .figs
pillRow([['Spatial search','var(--c3)'], ...])
```

A slide is an object in `DECK`:

```js
{act:'study 1 · the result', steps:1, html:
  cell({x:M,y:M,w:1792,h:884,
    hl:'...', say:'...', vis:someDrawing(1688)})+
  '<div class="pagefoot" style="top:986px">source line</div>'},
```

`act` is the label in the bottom bar. Slide numbers are counted at runtime
(`(si+1)+' / '+ss.length`), so inserting a slide never needs renumbering.

## Clicks

`steps:N` on the slide, then inside it:

- `<g class="st" data-s="1">...</g>` appears on click 1 and stays. `data-s="2"` on click 2.
  Works on SVG groups and on HTML elements alike.
- `applySteps()` also toggles `.sl.stepN` while `sj === N` **exactly**, for anything that
  should only hold during one step (`.sl.step6 .wall{opacity:.42;filter:blur(7px)}`).
- For the inverse, something visible that must disappear: `class="hide1"` plus
  `.sl.step1 .hide1{opacity:0}`.

Keys: right arrow or space forward, left arrow back, `r` replays the slide. Clicking the
right half of the stage goes forward, the left half back.

Rhythm: one idea per click. Setup, then the surprise, then the evidence. Do not land the
numbers in the same click as the reversal, or the room reads instead of reacting.

## Drawing inside a slide

Every visual is hand-built SVG in a function returning a string.

- Give every picture in a row of cards **the same vertical centre line** and the same
  maximum height. Uneven optical weight is the most common reason a slide "feels wrong".
- Set `fill` once per element. Two `fill` attributes on one `<text>` silently keep the
  first, which once turned a red key grey.
- Check contrast. White on `--c5` yellow is unreadable; use a dark ink for labels on yellow.
- Size an icon so it reads from the back of a room but does not outrank the number next to it.
- Prefer drawn SVG over emoji PNGs. Glossy 3D emoji sit badly next to flat cards and clean
  type; they were tried on this deck and pulled back out.

## Figures, diagrams and video

```html
<img class="fg">        <!-- max-height 470, centred, radius 14 -->
<img class="fg mid">    <!-- height 510, width auto -->
<img class="fg wide">   <!-- height 610 -->
<img class="fg big">    <!-- height 620 -->
<img class="fg paths">  <!-- width 1688, margin-top 74, radius 20 -->
```

`.dgm` is an absolutely placed drawing: `left:52, top:252, width:1688`, and `.dgm.low` drops
it to `top:336`. Use it when a diagram must sit at a fixed height regardless of how the
headline wrapped; use `.vis` when it should flow under the text.

Video lives in `.vidbox` (1180x664, radius 22) or `.vid` (600x600). `render()` pauses and
rewinds every video on every other slide and restarts the active one from zero, so a slide
always replays identically. It also forces `void frame.offsetWidth` before adding `.on`,
which drops every running CSS animation so the grove's walk and trail start from the top.
If you add an animated element, it must survive that reset.

## The effect-size scale

`effectCI()` is the chart the results slides use, and `.es` is the one thing in the deck
never scaled down.

- `L=470`, `R=w-290`, and +-0.70 maps to the ends. Ticks at -0.6 to +0.6.
- **Axis direction is fixed: every effect size is clumpy minus diffuse.** Left means higher
  in diffuse, right means higher in clumpy. The key printing that is dropped when `w<1400`.
- The red dot at `PX=0.60` is the *predicted direction only*, never a predicted magnitude.
  The slide says so: "red: the direction we predicted".
- The shaded band is the minimum detectable effect, `d_min ~ (z+z)*sqrt(2/n)`.

## What goes on a slide

These are Elay's rules and they are not negotiable.

- **Never invent a result, a number or a method.** Where something is missing, use an
  elegant placeholder and say so.
- **Findings, hypotheses and exploratory measures are three different things** and the slide
  must make clear which one it is showing. Correlation is not causation anywhere on screen.
- **Pilot data is never shown as a registered-study result.**
- **The footer carries the provenance, honestly.** If the picture is an illustration and the
  numbers come from elsewhere, the footer says so in as many words. Example that shipped:
  `The Economist · Ariely (2008) · 100 MIT students`.
- Verify a citation against the primary source before it goes on a slide. Several claims on
  this deck were checked against the paper PDFs, and one popular example turned out to have
  no study behind it at all.
- Record every new citation and figure provenance in `references.md`.

## Working with him

- **Show before you change.** Render the slide, put before and after in a separate review
  page, and wait. The `html-findings-design` skill is that page's format. Explanations in
  Hebrew unless he says otherwise.
- Use `bento_prop.html` + a `build_prop.py` twin as the sandbox for anything speculative, so
  `bento.html` stays clean until he says go.
- When he rejects an idea twice, stop generating variants and ask him one direct question.
- Do not touch what he did not ask about.
- Cut work is not deleted. It moves to `_attic/`, read-only, with a README saying what it was
  and why it went, and `_attic/` stays in `.vercelignore`.

## Git on his machine

The device VM cannot delete files, so git leaves `.lock` and `tmp_obj_*` behind and the next
git command fails with "File exists". After **every** commit:

```bash
mkdir -p .git/stale-locks
for f in .git/HEAD.lock .git/index.lock .git/objects/maintenance.lock; do
  [ -e "$f" ] && mv "$f" ".git/stale-locks/$(basename $f).$RANDOM"
done
find .git/objects -name 'tmp_obj_*' -exec sh -c 'mv "$1" ".git/stale-locks/$(basename $1).$RANDOM"' _ {} \;
```

The VM has **no route to GitHub** (the proxy returns 403 on CONNECT) and the cloud container
has no credentials for this repo. Commit for him, then tell him to run `git push origin main`
himself. Never claim a push succeeded.
