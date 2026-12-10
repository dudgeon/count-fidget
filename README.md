# Count Fidget

A pocket-sized, two-key clicker that counts every press. Click the **COUNT** key and the number goes up on a little OLED screen. Hold the other key for two seconds and let go to zero it. The count is kept in non-volatile memory, so it survives sleep, a flat battery and a reset. It charges over USB-C and switches itself off when you stop clicking.

<p align="center">
  <img src="docs/media/count-fidget-in-hand.gif" alt="A Count Fidget in hand: a green printed surround with a clear acrylic top, an OLED showing the count, and two pale keycaps being clicked" width="480">
</p>

The one above is a **Q5 board** in the **Q5B "clear sandwich" case**: clear acrylic top and back, a printed surround, Kailh Box Jade switches and standard MX keycaps.

> **Status (November 2026).** Five Q5 boards were made and assembled by JLCPCB. The first board (CF-01) has been flashed, commissioned and run on its battery; the others are being brought up one at a time ([board logs](verification/first-article/README.md)). The case is a first print. Things not yet proven on real hardware are listed under [Known unknowns](#known-unknowns).

## What it does

- **Count:** each press of COUNT adds one, up to 99,999,999. A held key never repeats.
- **Reset:** hold RESET for 2 s until **RST** appears, then let go. Pressing COUNT at any point cancels the reset, so a pocket press can't wipe your count.
- **Power:** COUNT also turns it on. After 30 s with no presses it switches itself off and draws about 8 µA.
- **Battery:** a rechargeable LIR2032 coin cell, charged over USB-C. A 4-bar gauge shows the charge, **LO** warns near empty, **CHG** shows while charging, and it saves the count and shuts down before the cell runs too low.
- **Memory:** the count lives in FRAM with a power-cut-safe journal.

## What you need

| Item | Qty | Notes |
|---|---|---|
| Assembled Q5 board | 1 | Ordered from JLCPCB with everything fitted, including the display. See [step 1](#1-order-the-board). |
| Kailh Box Jade switches | 2 | 3-pin, plate mount. They press into the board's hot-swap sockets: **no soldering**. Any clicky 3-pin MX switch should fit. |
| MX keycaps, 1u | 2 | Standard Cherry-MX-stem caps. The case opening fits a pair measuring up to 36.9 × 18.0 mm. |
| LIR2032 coin cell | 1 | **Rechargeable LIR2032 only.** Never a CR2032 or ML2032. |
| 3/16 in (4.76 mm) clear cast acrylic | ~50 × 130 mm | For the top and back panels. Laser cut. |
| PETG filament | a few grams | For the two printed parts and the feet. |
| M2.5 × 25 pan-head screws + M2.5 nuts | 4 + 4 | Straight through the whole case. |
| M2 × 10 self-tapping pan-head screws | 2 | Head 3.8 mm or less. Hold the board to the surround. |
| Stick-on feet, 2 mm or taller | 4 | Or print `foot-2.0-Q5B.stl`. They keep the screw tips off the table. |
| USB-C **data** cable | 1 | Charge-only cables won't flash. |

Tools: a 3D printer, access to a laser cutter, a 7/64 in (2.8 mm) drill bit, a small Phillips driver, a paper clip, and a Mac or Linux computer for flashing.

## Build it

### 1. Order the board

The board is a 42 × 54 mm, two-layer, 1.6 mm PCB. JLCPCB makes it and fits all the parts. Everything you upload is in [`procurement/q5/`](procurement/q5/):

| Upload | File |
|---|---|
| Gerbers | [`click-counter-Q5-Gerbers.zip`](procurement/q5/click-counter-Q5-Gerbers.zip) |
| BOM | [`BOM-JLCPCB-Q5-FULL-ASSEMBLY.csv`](procurement/q5/BOM-JLCPCB-Q5-FULL-ASSEMBLY.csv) |
| Placement (CPL) | [`CPL-JLCPCB-Q5-FULL-ASSEMBLY-JLC-CORRECTED.csv`](procurement/q5/CPL-JLCPCB-Q5-FULL-ASSEMBLY-JLC-CORRECTED.csv) |

Settings that worked for the first order: FR-4, 1.6 mm, ENIG, **Standard PCBA** (the coin-cell holder and USB-C connector are "Standard only" parts), and **Confirm Parts Placement** switched on. Five assembled boards cost $298.08 delivered in September 2026.

When JLC shows its placement preview or sends engineering photos, check every polarised part against [`POLARITY-REFERENCE-Q5.pdf`](procurement/q5/POLARITY-REFERENCE-Q5.pdf). On the first order JLC's engineer rotated two chips 180°; we asked them to put them back. The full story and the exact steps are in [the order record](procurement/q5/JLC-QUOTE-Q5.md) and [vendor clarity rules](docs/vendor-clarity-rules.md).

When the boards arrive, snap off the edge rails and smooth the edges.

### 2. Print the two case parts

Files are in [`mechanical/q5b/sandwich/`](mechanical/q5b/sandwich/). PETG, 0.4 mm nozzle, 0.2 mm layers, **no supports** for either part.

| Part | File | Orientation |
|---|---|---|
| Upper piece (switch plate + spacers) | [`upper-piece-Q5B.stl`](mechanical/q5b/sandwich/upper-piece-Q5B.stl) | As exported, board side down |
| Surround | [`surround-Q5B.stl`](mechanical/q5b/sandwich/surround-Q5B.stl) | Back-panel side down |
| Feet (optional) | [`foot-2.0-Q5B.stl`](mechanical/q5b/sandwich/foot-2.0-Q5B.stl) × 4 | Flat |

If your printer runs holes small, print [`plate-fit-coupon-printable-Q5B.stl`](mechanical/q5b/plate-fit-coupon-printable-Q5B.stl) first and check a switch clips in.

### 3. Laser-cut the two acrylic panels

From 3/16 in clear cast acrylic. Red lines are cuts (drawn 0.1 mm wide; set them to hairline if your laser needs it).

- **Top:** [`faceplate-acrylic-Q5B.svg`](mechanical/q5b/sandwich/faceplate-acrylic-Q5B.svg) / [`.dxf`](mechanical/q5b/sandwich/faceplate-acrylic-Q5B.dxf)
- **Back:** [`back-panel-acrylic-Q5B.svg`](mechanical/q5b/sandwich/back-panel-acrylic-Q5B.svg) / [`.dxf`](mechanical/q5b/sandwich/back-panel-acrylic-Q5B.dxf). It is drawn as seen from outside, so lay it outside face up. **Engrave the four grey hexagons 2.05 mm deep**; they are the nut pockets. Test the depth on scrap first. The small circle is the reset pinhole.

### 4. Drill the board

Drill the board's **two mounting holes at the display end** out to **7/64 in (2.8 mm)** so the M2.5 screws pass. They are unplated and the nearest trace is 0.4 mm clear of the bigger hole. Leave the two key-end holes alone.

### 5. Flash the firmware

The firmware is prebuilt in [`firmware/q5-stm32/build/`](firmware/q5-stm32/build/). It goes in over the board's own USB-C port through the chip's built-in bootloader, so you need no programmer, only `dfu-util` and Python 3:

```sh
brew install dfu-util            # macOS; on Linux use your package manager
python3 tools/clicker-flash/clicker_flash.py doctor
```

Push the two switches straight down into the board's sockets for now: **SW1 is COUNT** and **SW2 is RESET**. You'll pull them out again before assembly. Then put the board into bootloader mode:

1. Plug the board into the computer with a USB-C data cable.
2. **Hold RESET**, press and release the **reset pinhole button** (SW3) with a paper clip, then **let go of RESET**. The order matters. The screen stays dark.

Then flash, check and start it:

```sh
python3 tools/clicker-flash/clicker_flash.py flash --check
```

The tool writes the image, reads it all back and compares it, and only then starts the firmware. **Leave USB connected for 5 s after the first flash** while the firmware sets a one-time option byte. `--check` walks you through four on-screen checks: you should see `0`, **RST** on a 2 s hold, `3` after three presses, then `0` again. If the screen is still dark 2 s after flashing, press the pinhole once. If no device shows up, try another USB port on the computer (that fixed the first board). **Never unplug a board while it is in bootloader mode:** press the pinhole first.

More detail and troubleshooting: [flasher README](tools/clicker-flash/README.md). Claude users can run the in-repo `flash-clickers` and `board-bring-up` skills, which drive the whole process while you handle the board.

### 6. Assemble

The stack, bottom to top: feet, back acrylic, surround (with its corner standoffs), board, upper piece, top acrylic.

1. **Cell first, with USB plugged in.** With USB connected, fit the LIR2032 into the holder, **+ side as marked on the holder**. The screen should show **CHG**. Pull the two switches back out of their sockets, then drop the board into the surround, onto its four corner standoffs.
2. **Fix the board.** Lay the upper piece on the board and drive the two **M2 × 10** self-tappers through its key-end blocks and the board's key-end holes into the surround. Snug, not tight.
3. **Switches.** Clip the two Box Jades down through the upper piece's plate into the hot-swap sockets, COUNT in SW1 and RESET in SW2.
4. **Nuts.** Press the four M2.5 nuts into the back panel's pockets from outside. A strip of tape holds them.
5. **Close it.** Set the top acrylic into the surround, hold the back panel underneath and drive the four **M2.5 × 25** screws. Don't over-tighten acrylic, and **don't use threadlocker** like Loctite 242/243/271: it cracks acrylic and PETG.
6. **Finish.** Stick the feet on clear of the screw tips (the tips stand about 1.2 mm proud of the back). Press the keycaps on.

**Machined aluminium version:** [`mechanical/q5b/cnc/`](mechanical/q5b/cnc/README.md) has a one-setup CNC ring to replace the printed surround (STEP and drawing ready to upload to a CNC service). It uses a new full-size top acrylic.

Drawings of the agreed stack-up are in [`mechanical/q5b/sandwich/drawings/`](mechanical/q5b/sandwich/drawings/): [plan](mechanical/q5b/sandwich/drawings/C-0-plan.png), [screw section](mechanical/q5b/sandwich/drawings/C-1-section-A-screws.png), [section along the keys](mechanical/q5b/sandwich/drawings/C-2-section-B-key-lengthwise.png) and [across the keys](mechanical/q5b/sandwich/drawings/C-3-section-C-across-keys.png).

## Known unknowns

These are designed and checked in CAD or simulation but not yet confirmed on a built unit:

- the laser nut-pocket depth, and M2 thread strength in the printed standoffs;
- Box Jade clip fit under the printed plate's 0.6 mm lip;
- OLED readability through 4.76 mm of acrylic over time, and drop behaviour;
- first-article tests on boards CF-02 to CF-04 ([test plan](docs/q5-first-article-test-plan.md)).

If you build one, notes on any of these are welcome.

## What's in this repository

| Folder | What's there |
|---|---|
| [`electronics/q5/`](electronics/q5/) | KiCad 10 project, [schematic PDF](electronics/q5/schematic-Q5.pdf) |
| [`procurement/q5/`](procurement/q5/) | Gerbers, JLC BOM/CPL, polarity sheets, stock evidence, [order record](procurement/q5/JLC-QUOTE-Q5.md) |
| [`firmware/q5-stm32/`](firmware/q5-stm32/README.md) | STM32L072 firmware source and the prebuilt image |
| [`tools/clicker-flash/`](tools/clicker-flash/README.md) | The USB flasher |
| [`mechanical/q5b/`](mechanical/q5b/README.md) | The current case (option C, `sandwich/`) and two unbuilt alternatives (A lip, B four screws) |
| [`docs/`](docs/) | [Board bring-up](docs/board-bring-up.md), [firmware behaviour](docs/q5-firmware.md), [power design](docs/q5-power-design.md), [Q5 engineering review](docs/REVIEW-Q5-2026-09-25.md), design history |
| [`verification/`](verification/) | Check reports and [first-article board logs](verification/first-article/README.md) |
| [`simulation/`](simulation/) | Firmware emulation and power checks |

Earlier designs (Q1–Q4, the Q5 all-printed case in `mechanical/q5/`, and the Q5A acrylic-lid case in `mechanical/q5-acrylic/`) are kept as history. [PROJECT.md](PROJECT.md) has the engineering status and [HANDOFF.md](HANDOFF.md) is for picking up the work.

### Checking the design files

With Python 3 and a C compiler:

```sh
python3 scripts/verify_project.py              # files, package consistency
python3 scripts/run_host_tests.py              # portable firmware logic
python3 tools/clicker-flash/test_clicker_flash.py   # flasher against a simulated device
```

These check the files and logic, not physical hardware. The case generator is [`scripts/build_q5b_sandwich.py`](scripts/build_q5b_sandwich.py); it reports zero part intersections and zero collisions over 427 assembly poses.
