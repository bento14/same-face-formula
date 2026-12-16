# Same Face Formula

One reusable AI image recipe that locks a face, a style, and a light
across scenes, so separate renders return the same character.

Run it:

    python3 -P -s main.py

It writes the formula to `/output/entry.txt` (UTF-8, under the
1000-character gate) and prints it. Edit only the braced slots —
scene, pose, wardrobe, camera. The face block, the four hex colours,
and the key/rim/shadow directions stay verbatim in every render;
that verbatim block is the lock. The checklist at the end is the
drift test: any failed line means reroll, two means repaste the
lock and change only the scene slot.
