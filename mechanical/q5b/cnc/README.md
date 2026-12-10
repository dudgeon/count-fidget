# Q5B CNC version: machined aluminium ring

This is option C ([`../sandwich/`](../sandwich/)) with the printed surround replaced by **one machined 6061 aluminium ring**. The owner asked for it on 10 Dec 2026. Their rules were: keep the acrylic front and back and the printed spacer, cut the ring in **one setup with no flipping**, and use **nothing smaller than a 1/8 in end mill** for inside corners.

![assembled](renders/1-hero.jpg)

| | |
|---|---|
| **Ring** | 47.0 × 63.25 × **14.32 mm**, 6061-T6, about 15 g |
| **Machining** | **One setup.** Every feature is cut from the top along Z: 2.5D, no undercuts, no side features, no threads. The back face is the stock face. |
| **Tools** | 4 mm (or 5/32 in) end mill for every R2.2 inside corner; a 1/8 in end mill for the two R1.7 corners; Ø2.9 and Ø1.6 drills |
| **Reused unchanged** | Back acrylic, printed upper piece, 4 × M2.5 × 25 + nuts, 2 × M2 × 10, feet |
| **New** | The ring, and a **full-size top acrylic** (`top-acrylic-cnc-Q5B.svg` / `.dxf`) that replaces the old inset faceplate |
| **Fit checks** | Zero intersections with the board, components, upper piece, acrylic, screws and keycaps (at rest and pressed). Zero collisions in 5,460 sampled drop-in tests (0.5 mm steps up to 30 mm). The USB-C plug envelope is clear. Bottom-side parts are checked as courtyard prisms read from the board file. See `fit-report.json`. |

## Files

| File | What it is |
|---|---|
| `ring-cnc-Q5B.step` | **Upload this to the CNC service.** The ring, centred, z = 0 on the back face |
| `ring-cnc-Q5B-drawing.pdf` | A3 drawing: material, finish, tolerances, the one-setup note, and the dimensions that matter. Attach it to the quote. |
| `top-acrylic-cnc-Q5B.svg` / `.dxf` | New top plate in 3/16 in clear acrylic: the same outline as the back panel, the same key opening and holes as before |
| `enclosure-Q5B-cnc.step` | The whole assembly, for checking |
| `ring-cnc-Q5B.stl` | Mesh, for quoting sites that want one, or for a test print |
| `renders/` | Hero, ring from the top, ring flipped, exploded and USB side |

Generators: `scripts/build_q5b_cnc.py` (geometry and checks), `scripts/draw_q5b_cnc.py` (drawing) and `scripts/render_q5b_cnc/render.py` (renders). They need CadQuery and bpy, but not KiCad: the neighbouring parts are read from `../sandwich/enclosure-Q5B-sandwich.step`.

## DFM: what drives the cost, and what changed

| Choice | Why it saves money |
|---|---|
| **The top acrylic sits on the ring, not inside it.** | This is what makes one setup possible. The printed ring had a bezel pocket round the top acrylic and a USB window in its side; the window needs a side or flipped setup. With the acrylic on top, the USB-C opening is a **13.4 mm slot cut straight down from the ring's top face**, and the acrylic roofs it. It also removes the 1.2 mm bezel lip, the thinnest wall in the old part, and drops the ring from 19.1 to **14.32 mm**, so it comes from 5/8 in plate. The cost is a new top plate cut from your 3/16 in sheet. |
| **No flipping.** | The back face is left as the stock face. It sits against the back acrylic and is never seen. |
| **Generous, standard inside corners.** | Every inside vertical corner is R2.2, which a 4 mm end mill cuts at about 3.6 × diameter for the deepest, through cut. The two exceptions are R1.7, at the step beside the key-end posts, cut with a 1/8 in tool 8.3 mm deep. They are smaller because the board's square corner sits 0.5 mm from that step; the board corner still clears them by 0.26 mm. |
| **Cavity 0.4 mm bigger per side** (1.6 mm walls instead of 2.0 mm). | The R2.2 corners then clear the board's sharp corners (by 0.36 mm) and the upper piece. The USB-C receptacle also clears the wall (0.33 mm), so the wall groove the printed ring needed is gone. |
| **USB shelf and backstop dropped.** | They were thin ribs on the printed ring, and a pocket inside a pocket in metal. The GCT USB4105 receptacle is held by four soldered through-hole shell stakes, which is how most USB-C devices are built. |
| **Drilled holes only, no threads.** | 4 × Ø2.9 clearance holes for the M2.5 screws, as before. 2 × Ø1.6 holes, the M2 tap drill, for the two M2 screws. You tap these by hand. |
| **Plain 6061-T6, bead blast.** | Anodize is optional. Clear or black Type II adds a finishing step to the quote. |

### Smaller changes
- A 0.77 mm sill runs under the USB slot, so the ring stays a closed loop. The sill is level with the bottom of the plug opening.
- No top chamfer. The ring's top edge is under the acrylic now, so the drawing only asks for a 0.1–0.3 mm edge break.

## Ordering

1. **Upload `ring-cnc-Q5B.step`** to the CNC service and attach `ring-cnc-Q5B-drawing.pdf`.
2. **Choose these options:**
   - **Material:** Aluminium 6061-T6.
   - **Finish:** bead blast, or as-machined if that is cheaper. Anodize is optional.
   - **Tolerance:** ISO 2768-m or "standard".
   - **Threads:** none.
   - **Inspection:** standard.
   - **Quantity:** 1–4.
3. **If the quote tool flags features, here are the answers:**
   - **Deep pocket:** 14.32 mm through with R2.2 corners. That is fine for a 4 mm tool.
   - **Small radius:** two R1.7 corners, which a 1/8 in tool cuts.
   - **Thin wall:** the 0.6 mm web between each key-end Ø2.9 hole and the post face. The printed ring had the same web.
4. **Laser-cut** `top-acrylic-cnc-Q5B.svg` from 3/16 in clear acrylic. Keep the existing back panel.

No order or quote has been placed.

## Assembly

The order is the same as option C:
1. Seat the board on the ring's four corner lands, with the USB-C receptacle in the slot.
2. Fit the upper piece and drive the two M2 screws into the tapped Ø1.6 holes. The thread is 4.4 mm long.
3. Clip the switches into the upper piece.
4. Fit the top acrylic, then the four M2.5 × 25 screws, through to the nuts in the back panel.
5. Press the keycaps on.

**Tapping:** use an M2 × 0.4 hand tap through the Ø1.6 holes. Both holes are through holes, so the chips fall out. Then use M2 × 10 pan-head machine screws, with a head of 3.8 mm or less. Your existing M2 self-tappers will also cut their own thread in 6061, but tapped holes last longer.

## Not checked

- **Nothing has been machined or fitted.** The neighbouring parts are option C's CAD envelopes, and the bottom-side components are courtyard prisms.
- **USB-C receptacle:** nothing supports it from below now. Plug and unplug it carefully on the first build.
- **Top acrylic support:** it rests on both the ring and the upper piece's bosses. Both are at the same nominal height, so the ring's height is toleranced +0/−0.10.
- **Side view:** the USB slot is a 13.4 × 13.6 mm window. Through it you see the board edge and the orange upper piece. That is intended, but check that you like it in the side render.
