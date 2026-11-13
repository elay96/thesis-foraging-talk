# _attic — frozen, do not edit

Work that was finished, looked at, and then cut from the talk. Nothing in here is
part of the deck, nothing in here is deployed, and nothing in here should be
edited in place. It is kept so the thinking is not lost, not so it can be revived
by accident.

The files are checked in read-only on purpose. To work on something here, copy it
out first:

    cp _attic/opening-slides/bento_prop.html ./bento_prop.html
    chmod u+w bento_prop.html

## opening-slides — November 2026

Three slides that would have opened the talk from behavioural economics, before
the grove.

1. **The rational consumer.** Three cards, one per click: monotonicity,
   transitivity, and independence of irrelevant alternatives. Coins, coloured
   discs, and a set that grows without the pick moving.
2. **The environment decides.** The Economist subscription study. Two
   environments, the same two options in both, and a third that nobody takes:
   68/32 becomes 16/0/84. Figures as reported in Ariely (2008), from a
   demonstration with about 100 MIT students; the effect itself is Huber, Payne &
   Puto (1982).
3. **Every choice begins with a search.** Evolution researchers named that search
   in 1966: foraging. (MacArthur & Pianka and Emlen, back to back in *American
   Naturalist* 100.)

**Why they were cut.** They were argued correctly and they still opened the talk
one level too abstract. The grove, with a real foraging path drawn over a canopy,
says the same thing faster and without a list anyone can argue with. The decoy
could still earn a place later in the talk, as a supporting example rather than
the frame.

### What is here

| File | What it is |
|---|---|
| `bento_prop.html` | The deck source with the three slides appended as `PROP P1`–`P3`. Everything else in it is a copy of `bento.html` as of this date. |
| `build_prop.py` | Inlines the assets and writes `Grove_Prop.html`, the same way `tools/build.py` builds the real deck. |
| `shots/` | Rendered PNGs of every state, including the click steps. |

### To look at them again

    cp _attic/opening-slides/bento_prop.html .
    cp _attic/opening-slides/build_prop.py tools/
    chmod u+w bento_prop.html tools/build_prop.py
    python3 tools/build_prop.py        # writes Grove_Prop.html
