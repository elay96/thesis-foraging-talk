# Prompt for an external cut-out tool

Two of the five portraits need a real matting model. My own matte works from a
fitted backdrop surface, and it cannot separate Peter from the cast shadow
behind him, nor Tyler from a textured wall. Everything else below is already
done, so the external tool only has to return a clean PNG with alpha.

## Files to send

| person | file | what is wrong now |
|---|---|---|
| Peter M. Todd | `assets/people/PETER.jpg` | grey studio backdrop with a cast shadow; hair edge ragged |
| Tyler Pfahl | `assets/people/TYLER.png` | blurred stone wall behind him; a shadow survives at the left |

Yuval and Yoed are fine and need nothing.

## The prompt

> Remove the background from this portrait photograph and return a PNG with a
> real alpha channel.
>
> Requirements:
> - Keep the person exactly as photographed. Do not retouch, relight, smooth,
>   sharpen, restyle or regenerate any part of the face, hair, skin or clothing.
>   This is a cut-out job, not an edit.
> - Matte the hair properly: individual strands at the top and sides must keep
>   soft, partial transparency rather than a hard outline.
> - Remove the cast shadow behind the subject along with the backdrop.
> - Do not leave a halo or fringe of the old background colour around the hair
>   or the shoulders.
> - Keep the full head and both shoulders in frame. Do not crop.
> - Return the PNG at the original resolution, with the background fully
>   transparent. No new background colour, no drop shadow, no border.

## What I do with the result

Drop each returned PNG into `assets/people/cut2/<name>.png`, then run:

    python3 tools/people_frame.py     # one flat grey, one head size for everyone
    python3 tools/build.py

The framing is already calibrated, so nothing else has to change.
