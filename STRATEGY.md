# Strategy: Draw the Cutest Puppy

## The idea

The judge picks the cuter puppy at first glance, weighing cuteness first,
then craft, originality, and fit. So the whole image is one big puppy face
filling the frame: nothing to search for, nothing to explain. A viewer says
"aww" before they have time to think.

## What makes it cute

- **Oversized eyes.** Two big dark eyes with bright white catchlights, set
  wide apart. Big eyes are the single strongest cute signal, and the
  catchlights make them look alive rather than painted on.
- **Floppy ears.** Long brown ears drooping past the cheeks, one tipped a
  little further than the other, so the puppy looks soft and slightly
  clumsy rather than posed.
- **A small pink tongue out.** The mouth is a tiny "w" curve with the tongue
  peeking below it: the puppy is happy, not just pretty.
- **Blush and a white blaze.** Pink cheeks and a white forehead patch break
  up the tan so the face reads at thumbnail size, which is how the judge
  first sees it.
- **A red collar with a gold tag.** One warm accent colour, plus a hint of a
  story: this is somebody's puppy, not a clip-art dog.

## How it is drawn

The image is drawn with code by draw.py (Pillow shapes, no photo, no
copied artwork), rendered once at build time to entry.png, and the
entrypoint main.py ships those exact bytes: the grading sandbox has no
Pillow, so drawing at run time cannot work there. The program draws at
2048×2048 and downscales to 1024×1024, so every edge is smooth. The
palette is warm and limited: cream background, golden tan fur, dark brown
ears and outlines, pink nose and tongue. No randomness, no network, no
clock: every run writes the same bytes, and the file is about 175 KB,
inside the 1 MiB gate.
