# Six-shot semi-automatic rubber band gun

One plate, six printed parts, no supports, no screws, glue, metal or bought springs.
Each trigger pull releases exactly one band.

| | |
|---|---|
| Plates | 1 (`plates/plate1.stl`) |
| Print time | **1 h 59 min 52 s** (PrusaSlicer 2.7.2, normal mode) |
| Filament | **33.8 g** PLA |
| Bands | **#32** (3 x 1/8 in, about 76 x 3 mm) or **#33** (3-1/2 x 1/8 in, about 89 x 3 mm). Do not use 1/4 in wide bands. |

> **This has not been printed or fired.** It was checked by calculation and simulation only. See "Not verified".

## Print

1. Load `mini.ini`, then `print.ini` on top.
2. Slice `plate1.stl` as it lies: PLA, **no supports, no brim**. Everything is already flat side down.

`print.ini` sets 0.25 mm layers, 3 top and 3 bottom layers, somewhat faster speeds and no skirt.

    prusa-slicer -g --load mini.ini --load print.ini plates/plate1.stl

Parts: **frame** (with barrel), **cover** (plate with keyholes), **wheel** (14 teeth), **trigger**
(with a thin spring arm), **grip** (with trigger guard), **safety** (small lever).

## Assemble (no tools)

See `images/inside_cover_removed.png`. Every part goes in **the same way up as it was printed**.
Remove any stringing from the posts and holes first.

1. Lay the frame flat, posts up, barrel pointing right.
2. Push the **safety** onto its post at the lower front of the frame. It should be stiff to turn.
   Point its lever forward, towards the muzzle.
3. Drop the **grip** onto its three posts: two at the rear, one under the barrel for the guard.
4. Drop the **trigger** onto its post. Its thin spring arm must press against the front of the grip,
   so squeeze the arm slightly as you lower it.
5. Drop the **wheel** onto the big post, **small dimple facing up**. Turn it a little until it sits between
   the two trigger hooks. It should spin freely when the hooks are clear.
6. Place the **cover** about 5 mm too high (towards the top of the gun), so the four post heads pass through the
   round holes. Press it flat and **slide it down** until the tab at the lower rear clicks over its bump.

To open it, lift the tab at the lower rear with a fingernail and slide the cover up.

**Test it empty:** push the top of the wheel forward with a finger and work the trigger.
The wheel should move on by one tooth per pull and lock in between.

## Load and fire

1. Turn the safety lever **down** (SAFE).
2. Push the top of the wheel forward until it locks. One tooth now leans forward just behind the raised hump.
   This is the **front tooth**, and it fires first.
3. Load from the **back to the front**. For six shots, start at the sixth tooth, counting the front tooth as one.
   Hook a band in the muzzle notch, stretch it back **over the top of the hump** and hook it behind the tooth.
4. Work forward one tooth at a time and finish on the front tooth. The last band loaded fires first.
   You can load fewer, but always include the front tooth and leave no gaps.
5. Turn the lever **forward** (FIRE). Pull the trigger fully, then let it return fully. That is one shot.

Start with one band, then two, before trying six.

**Wear eye protection. Never aim at people or animals.** Unload it for storage: PLA slowly bends under load.

## Bonus features

- Semi-automatic, up to six shots.
- Working safety that blocks the trigger.
- Trigger guard with a built-in stop, so the trigger is not over-pulled.
- Printed trigger spring.
- Tool-free take-down with a slide-on, click-lock cover.
- Aiming: line up the upright tooth on top of the wheel with the tip of the muzzle.

## If something is off

| Problem | Try |
|---|---|
| Wheel or trigger drags | Clear the bore and post of blobs. For a reprint, raise `axle_fit` or `pin_fit` in the design. |
| Trigger does not return, or the spring arm broke | Loop a small rubber band round the trigger and the front of the guard. |
| Safety too stiff | Work it back and forth. If needed, open its slit slightly with a blade. |
| Two shots at once | Pull and release fully. Check that the wheel dimple faces the cover. |

## What was checked

- **One shot per pull:** the outlines were taken from the exported parts and run through the full trigger motion.
  The wheel moved exactly one tooth per pull for a full turn. It also worked in 12 cases with edges up to
  0.2 mm oversize or 0.25 mm undersize, worn-in play and a misplaced trigger stop.
- **Release:** in all of those cases the firing tooth drops below the hump during the pull, which pushes the band off.
- **Safety:** it stops the trigger before release from 0.15 mm oversize to 0.2 mm undersize.
- **Fit:** no unintended overlaps. The two intended ones are the safety's friction grip and the spring preload.
  The cover's slide path is clear.
- **Loads (estimated, six #32 bands):** about 32 N total, trigger pull about 7 to 10 N, barrel about 5 times
  stronger than needed against buckling. With one band the pull is under 2 N.
- **Printability:** six separate watertight parts, all flat on the bed, with no slicer stability warnings.

## Not verified

- Nothing has been physically printed, assembled or fired.
- Range, accuracy and velocity are unknown.
- Band behaviour in flight was not simulated. A fired band could brush the ones still loaded.
- Forces assume typical rubber stiffness and PLA friction of 0.3 to 0.4. The trigger should reset under load
  up to a friction of about 0.5.
- The spring arm's fatigue life is unknown (calculated peak stress about 38 MPa).
- The stiffness of the safety and the cover click depend on your printer's calibration.

## Files

- `design/rubber_band_gun.sc`: assembled design. Thicknesses and fits are named parameters; the outlines are fixed sketches.
- `design/plate1_layout.sc`: the same parts laid out for printing.
- `plates/plate1.stl`, `print.ini`: what to slice.
- `images/`: reference pictures.
