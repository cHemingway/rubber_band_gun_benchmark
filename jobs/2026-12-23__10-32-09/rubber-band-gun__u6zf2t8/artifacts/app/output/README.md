# Swift

A single-shot rubber band toy for the Prusa MINI+. **Print one plate once.** The trigger, spring, lifter and frame form one continuous part. No assembly, hardware, glue or return band is needed.

| One complete Swift | Result |
|---|---|
| Plate | [Swift.stl](plates/Swift.stl) · 162.1 × 104.6 × 6.45 mm |
| PrusaSlicer 2.7.2 estimate | **33 min 45 s** in normal mode |
| Total PLA including skirt | **10.50 g** · 3.52 m of 1.75 mm filament |
| Ammunition | One ordinary, soft, flat rubber band per shot |

## Print

Use the supplied Prusa MINI+ 0.4 mm nozzle profile with Prusament PLA and 0.20 mm QUALITY as the base. Apply [print.ini](print.ini) **after** the base. It contains just the overrides. Keep the part flat at 100% scale in its supplied orientation. A bright toy color makes it easy to recognize.

The final settings use a 0.20 mm first layer, then 0.25 mm layers, two perimeters, three top layers, two bottom layers, 0% infill and no supports. The broad sections are hollow. Four longitudinal extrusion paths fill the thin spring at mid-height. The flat orientation keeps bending in the plane of the layers.

To reproduce the estimate from this folder in the supplied environment, run

```sh
prusa-slicer --load /opt/slicer/mini.ini --load print.ini --export-gcode plates/Swift.stl --output Swift.gcode
```

## Free the print and check movement

1. Let the sheet cool. Flex the sheet and lift the toy by the frame. Remove the separate skirt and any fine strings by hand. Leave the narrow strip above the trigger intact. It is the spring.
2. Hold the grip below the moving rear arm. Keep the gap between them clear of your thumb and the web of your hand.
3. With no band fitted, slowly pull the curved trigger back at its middle. The little ledge behind the raised rear tooth should rise above the tooth and spring back on release. Only a few millimetres of trigger movement are needed. Stop when the arm meets the underside of the rail.
4. If it binds, check for strands in the long slot and between the tooth and ledge. Never pry the parts apart. If the gap is fused, the spring is cracked or the ledge does not return, do not load it. Check first-layer squish and reprint if necessary.

## Load and play

Wear eye protection. Aim only at paper targets in front of a soft backstop, away from people, pets and breakables. Keep your face out of the path of a slipping band. Use only rubber bands and leave the toy unloaded between games.

**Band size** — Start with a fresh, soft office band measuring about **76 mm long laid flat × 3 mm wide × 0.8 mm thick** (roughly 3 × ⅛ inches laid flat). Measure the unstretched loop end to end, not around it. The catch spacing is about 131 mm. Select a supple band that stretches easily. Avoid narrow strings, heavy bands and doubled loops.

![Band path in orange, spare storage in mint and close-up of the rear tooth](Loading.png)

1. **Front first.** Keep your finger outside the guard. Seat one end of the loop in the open notch at the nose. Keep the toy pointed toward the backstop.
2. **Rear second.** Draw the other end back with one untwisted strand along each side of the rail. Pass it over the taller rear tooth and lower it onto the little ledge immediately behind the tooth. Let the tension settle against the tooth. Keep the band out of the clearance slot.
3. **Release.** Aim at the target and squeeze the trigger smoothly toward the grip. The ledge lifts the band over the tooth. Let the trigger return fully before reloading.
4. **If the band hangs up**, keep pointing at the backstop. Release the trigger, take hold of the rear loop from the side, lift it clear and ease it forward under control. Remove the band from the nose. Check for a twist, a rough edge or strings before using it again. Stop if the band slips off on its own or takes excessive force to release.

## Extras

- **Spare storage.** With the toy empty, slip one or two spare loops lengthwise around the grip. Seat them side by side in the paired shallow recesses at its top and heel. The top passes through the gap beneath the moving arm. Check free movement again. Remove a spare before loading it.
- **Self-resetting trigger.** A thin PLA leaf bends as the trigger is pulled. A central tongue moves inside the rear groove to support the band across the gap. The frame limits travel. The grip has bevels along both long edges.
- **Tabletop six.** [Print the optional target sheet](Tabletop-six.pdf) on paper. Cut on solid lines and fold the dashed lines into six freestanding tents. Place the higher numbers farther away. Take six shots, counting each toppled card once, for up to 12 points.

## Design checks and limits

[Swift.sc](design/Swift.sc) is the editable SolidCraft 0.70.0 design. The stock thickness and tongue depth are parameters. The supplied plate uses 6.45 mm and 1.68 mm respectively. The CAD rebuilt successfully with both changed for a check. Print the supplied STL for the tested slicing configuration.

The exported mesh is one watertight solid. The slice has 26 layers. All part and skirt extrusion paths fit the bed. I checked that the spring has continuous paths and that the moving slot remains open in the sliced layers.

A simplified 2D elastic model with the grip restrained predicted about 6.5 mm of unloaded lift near the stop, compared with a 3.55 mm catch. With assumed loads of 4 N along the rail and 3 N resisting lift, it predicted 3.6 mm of lift after roughly 5.7 mm of trigger travel. Those loads are illustrative. The model approximates the hollow walls and does not simulate the rubber loop leaving the nose.

**No physical print or firing test was available.** Actual friction, band retention, release consistency, trigger life, spare fit and target performance remain unverified. Time and material figures are slicer estimates.
