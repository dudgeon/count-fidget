# Instructions for agents

## Q5B enclosure — 24 November 2026 (supersedes Q5A for the owner's build)

The owner uses **Kailh Box Jade** switches and **standard MX keycaps**. Their rules for this enclosure:
- **a single one-piece acrylic top**; a two-part bottom is fine;
- a printed bezel, thicker walls and a bottom chamfer;
- keys that sit less proud;
- easy-to-buy fasteners into captive nuts under the case;
- printable spacers.

**Q5B** implements this in `mechanical/q5b/` (start at its README). Its generator is `scripts/build_q5b_enclosure.py` and its renders are in `scripts/render_q5b/`.

Key facts (25 Nov 2026; the owner built option C; A and B come from `Q5B_VARIANT=lip|four`, C from `scripts/build_q5b_sandwich.py`):
- **Owner's stock:** M2.5 × 20 / × 25 screws and M2.5 nuts only; 3/16 in clear acrylic. The board's two display-end holes are drilled to 7/64 in.
- **Keycaps:** measured as a pair at 36.9 × 18.0 mm. The faceplate opening is 38.1 × 19.2 mm.
- **Shared parts:**
  - one 3/16 in clear faceplate, 1.0 mm over the OLED;
  - a hidden 1.5 mm printed switch plate with integrated pegs, printed top face down.
- **The options:**
  - **A lip** (47 × 59): 2 × M2.5 × 20; the key-end acrylic edge sits under a printed lip; collars on top of the plate.
  - **B four** (47 × 63.25): 4 × M2.5 × 20; the key-end pair on tray posts outside the board edge.
  - **C sandwich** (47 × 63.25 × 23.8, `mechanical/q5b/sandwich/`): the owner's own design, and the one they are printing first. Clear 3/16 in top and back; two prints only (upper piece = plate + spacers; surround with corner standoffs, no floor); 4 × M2.5 × 25 into nuts in laser-pocketed hex recesses in the back; 2 × M2 × 10 self-tappers fix the upper piece and board to the surround. Goal: the most view of the board from above and below.
- **C CNC** (`mechanical/q5b/cnc/`, 10 Dec 2026, `scripts/build_q5b_cnc.py`): the surround as one 6061 ring, 47 × 63.25 × 14.32. Owner's rules: one setup (no flipping), min tool 1/8 in. The top acrylic sits on the ring (new full-size top plate), and the USB slot is cut down from the ring top. The USB shelf is dropped. 2 × Ø1.6 holes are hand-tapped M2 by the owner. Not machined yet; no order authorised.
- **Key-end board holes:** never take faceplate screws; they are about 0.2 mm from the key opening.
- **Checks:** zero intersections and zero assembly-path collisions in all three.
- **A and B shared parts** (below) do not apply to C: it has no separate plate, pegs or loose spacers.

Physical gates:
- plate fit (coupon);
- keycap skirt height;
- lip insertion and retention;
- laser pocket depth;
- nut pockets and spacers;
- acrylic crazing (no anaerobic threadlocker);
- OLED readability.

Q5A stays as it was. No purchase or order is authorised.

## Q5A acrylic-lid enclosure — 27 September 2026

The owner has ordered the Q5 board and asked for an alternate case. It keeps the 3D-printed tray and replaces the Q5 printed front cover and rear key plate with **one flat, clear, laser-cut acrylic lid**, as small as works well. The request included DFM and high-fidelity renders plus an assembly film.

**Q5A** implements this in `mechanical/q5-acrylic/` (start at its README). It has two sources:
- the generator `scripts/build_q5_acrylic_enclosure.py`, which reuses the Q5 board reader and envelopes read-only;
- the render pipeline `scripts/render_q5_acrylic/`.

It changes nothing on the board or in the Q5 printed-lid candidate.

Key facts:
- **Body:** 45.4 × 57.4 × 16.8 mm.
- **Lid:** 2.0 mm cast acrylic, underside at PCB top + 6.0 mm. That clears the OLED maximum by 0.3 mm and rests on the switch rims.
- **Display:** no cutout.
- **Key holes:** 15.2 × 12.9 mm; they capture the 15.6 × 13.96 mm rims.
- **Fixings:** 4 × M2 × 14 self-tapping screws through 6 mm spacers.
- **Keycaps:** 17 mm tiles.
- **Checks:** zero intersections and zero collisions over 244 vertical assembly poses.

Physical gates:
- rim capture (cut the laser coupon first);
- acrylic crazing at the screw holes;
- OLED readability through the lid;
- the 0.5 mm board clearance;
- self-tapping thread life;
- USB fit;
- variant B header-pin trim.

Merged to main on 30 Nov 2026 together with Q5B (PR #19); it remains history, not the owner's build. No purchase or order is authorised by this work.

## Active Q5 checkpoint — 25 September 2026

The user asked for all findings from the Q4 simulation review to be resolved, plus a soft power key, a battery gauge with low warning and storage cut-off, charge status, a reachable hardware reset, new key logic (**both keys: increment wins; reset only after a deliberate 2 s hold and release**), a smaller enclosure and a BOM of standard JLC inventory parts only. **Q5 implements this as a coordinated revision of Q4:**
- same STM32L072CBT6 / ROM USB DFU, FM25V02A FRAM journal (Q4-compatible), HS96L01W4S03 SPI OLED module and 42 × 54 mm two-layer board (now 1.6 mm);
- adds a COUNT-key soft power latch on U7 (~8 µA off), a vendor-soldered LIR2032 holder (BT1) with an onboard NTC in place of the pack harness, SYS/2 battery sense and BQ25185 STAT inputs;
- 96 references: 82 fitted (81 vendor SMT + the DS1 display, home-soldered in variant A or JLC-fitted in variant B), 42 exact MPNs (16 JLC Extended types after the 26 Sep Basic-part review), all passing a read-only 10-board JLC stock screen;
- five-part printed enclosure (base, front cover, rear key plate, two keycaps), 47.2 × 59.2 × 16.8 mm.

Start at `docs/REVIEW-Q5-2026-09-25.md`, then `docs/q5-power-design.md` and `docs/q5-firmware.md`. **Before any vendor order or design change, read `docs/vendor-clarity-rules.md`:** every polarised part must carry unambiguous pin-1 silkscreen (enforced by `verify_q5.py`); upload the JLC-corrected CPL; attach or offer `POLARITY-REFERENCE-Q5.pdf`; and check every polarised part in any engineer-"corrected" placement photo. Q5 lives in `electronics/q5/`, `firmware/q5-stm32/`, `mechanical/q5/`, `procurement/q5/`, `simulation/q5-*` and `scripts/*q5*`. Q1–Q4 artifacts are frozen; never run a Q4 builder against Q5.

Evidence:
- fresh KiCad 10.0.6 ERC/DRC/unconnected/parity all zero;
- 45/45 verifier corruptions rejected (including the pin-1 silkscreen rule);
- full and UBSan firmware suites plus 13 image negatives passed;
- 37 instruction-level emulator scenario records on the final ELF with zero failures;
- five valid/manifold enclosure parts with zero modelled collisions.

**None of it is a measurement.** Preserve the Q5 physical gates:
- latch timing with a real contact and clean release;
- ADC/gauge accuracy and STAT behaviour;
- holder contact/retention and USB-first cell insertion (the cold-insertion counterexample remains);
- the display module power tree and repeated hard resets;
- USB cable fit, printed keycaps, pinhole access;
- solder process.

**Quote authorization (user, 25 September 2026):** once the Q5 hardware design is locked, obtain **JLCPCB quotes** for two variants:
- (A) JLC performs SMT and the user solders the through-hole parts;
- (B) JLC assembles everything, including the through-hole parts.

This lifts the quote pause for JLCPCB quoting only. Uploading the locked design files to JLCPCB's quote tools is allowed. Placing an order, paying, allocating or preordering stock, releasing manufacturing, or contacting other vendors remains unauthorized. Record quote results in `procurement/q5/` and the quote tracker, without account IDs, personal data or private screenshots. Read-only public stock research is allowed. PR #10 was merged by the owner's request on 26 Sep 2026. Commit follow-up Q5 work to `claude/loving-noether-4qogm0` (restarted from `main`) and a new draft PR; do not merge without the owner's request.

**Design locked (25 September evening).** SW1/SW2 are vendor-SMT MX hot-swap sockets on a 1.6 mm PCB; the clicky switches K1/K2 press in without soldering. Ten passives/FETs moved to JLC Basic parts. Quote status is in `procurement/q5/JLC-QUOTE-Q5.md`:
- the public quote page gave PCB $22.10 and DHL $29.45 for 10 boards;
- the parts-matched PCBA step needs the user's JLCPCB sign-in;
- the estimate from published fees, shipped, for variant B (chosen): ≈ $156 for 2 boards, $200 for 5, $281 for 10.
The macOS flashing tool is `tools/clicker-flash/` (skill `flash-clickers`). The first-article plan is `docs/q5-first-article-test-plan.md`.

**First-order de-risking (26 September).** The owner decided on variant B (JLC assembles everything) and a small first batch. Three independent checks found no pinout, footprint or dead-on-arrival defect: a datasheet pinout audit, a fit against JLC's EasyEDA footprints and a DOA review. The resulting changes are the R39/C9 filter on U5's supply, C40 raised to 10 nF, the JLC-corrected CPLs with a preview checklist, and a flasher rule to press the pinhole before unplugging a unit in DFU; see the REVIEW-Q5 section. The owner may bring this session to their Mac and sign in to JLCPCB themselves; the agent may then drive the signed-in quote flow up to the order summary. **Payment or order placement needs the owner's explicit go-ahead at that moment.**

**First-article order placed (26 September 2026).** The owner signed in, reviewed JLC's binding quote and paid **$298.08**:
- 10 bare PCBs and **5 assembled boards**;
- variant B, Standard PCBA (BT1 and J1 are Standard-only parts), both sides so JLC fits the display;
- DHL Express, duties included.

The agent drove the signed-in browser flow and verified the parts matching and the placement preview; the owner confirmed the price and checked out. Details are in `procurement/q5/JLC-QUOTE-Q5.md`; order and account identifiers are deliberately not recorded. This is a first-article batch, not a production release. Any further order, or approval of a design change, needs the owner's explicit go-ahead.

JLC's placement was checked part by part and confirmed on 6 Oct. The boards were delivered on 14 Oct. No first-article results are recorded in the repo yet. Next steps:
- buy the switches, screws and LIR2032 cells;
- print the tolerance coupon and enclosure;
- snap off the edge rails and run `docs/q5-first-article-test-plan.md`.

**CircuitHub (owner, 26 October 2026):** "see if you can get this pcb made and manufactured at circuithub.com".
- **In scope:** feasibility, a CircuitHub upload package and a cost estimate (`procurement/q5/circuithub/CIRCUITHUB-Q5.md`). Uploading the package to CircuitHub's quote tool inside the owner's own signed-in session is in scope.
- **Not in scope:** placing an order, paying, consigning parts or contacting CircuitHub staff without the owner's explicit go-ahead at that moment.
- **The design stays unchanged:** the CircuitHub CSV BOM only swaps LCSC house-brand part numbers for same-footprint, stocked US-distributor parts (`crossref-q5.json`). Regenerate with `scripts/export_q5_circuithub.py`.
- **Result (26 Oct):** feasible with no board change.
  - 40 of the 41 placed lines are in stock at Digi-Key (re-read 25 Nov), including same-pad Keystone 1060, Kailh socket and C&K PTS820 equivalents for BT1, SW1/SW2 and SW3. These need checking on the first CircuitHub boards.
  - U5 TLV7012DDFR is back in stock (1,884 on 25 Nov). U3 TLV76701 is still out: TLV76701DRVT has 66 due 7 Dec 2026 and 184 on 27 Jan 2027; DRVR has 3,000 due 1 Apr 2027. DS1 is left for home soldering.
  - Estimate: about $1,090–1,270 for 5 boards before shipping, against $298.08 at JLC.
  - No CircuitHub account, upload, quote or order exists yet.

## Previous Q4 checkpoint — 24 September 2026 (superseded by Q5 where inconsistent)

The user authorized choosing and implementing the best product architecture, prioritizing reliability, simple integration and easy home bootloading over small price differences. **Q4 is implemented with STM32L072CBT6, factory ROM USB DFU, a complete SPI OLED module and external SPI FRAM.** It has a 42 × 54 × 1 mm two-layer PCB, 70 fitted parts (67 factory SMT plus three home through-hole placements) and four PCB mounting holes. The USB-C port supports the intended home programming workflow through a data cable; physical enumeration remains untested.

Start at `docs/REVIEW-Q4-2026-09-24.md` and `docs/Q4-implementation.md`. Native Q4 schematic/board, target firmware, stock evidence and four-part enclosure are separate from all historical Q1/Q2/Q3 artifacts. Independent review corrected firmware sleep/recovery faults, supply margin, display/header geometry and enclosure retention/clearances. Final native, firmware, inventory, routing, CAD and export evidence is bound to the frozen sources. Fresh native checks are zero ERC/DRC/unconnected/parity; all 42 verifier corruptions were rejected. Full/UBSan firmware tests, 13 image/protocol negatives, two identical builds and four valid/manifold enclosure parts passed. Use the linked review entry point for the exact scope and physical limits.

**The quote pause remains in force:** no uploads, quote-draft changes, vendor messages, paid sourcing, purchases or manufacturing release. Read-only public stock research is allowed. Commit/push coherent engineering work to `codex/q2-engineering-audit` and the existing draft PR #1; do not merge.

Preserve the explicit physical gates in the Q4 review: regulator/transient and memory-rail behavior, real USB/MCU operation, battery/protection/temperature and insertion/recovery, qualified pack/NTC harness, display current/runtime, solder process and enclosure fit. Cold insertion still has a conditional counterexample. USB-first commissioning is a proposed testable workflow, not a demonstrated guarantee. Native checks, host firmware tests and ideal ngspice subcircuits are not whole-board simulation or physical qualification. The selected PCB MPNs have timestamped positive stock evidence; stock is unallocated, and the offboard pack/keycaps/process are not qualified.

## Historical checkpoints — superseded where inconsistent with Q5

## Current task and authorization — 23 September 2026

Continue the Q3 engineering review on `codex/q2-engineering-audit` and the existing draft PR #1. Read `PROJECT.md`, `HANDOFF.md`, `docs/REVIEW-Q3-2026-09-22.md`, `docs/product-spec.md`, `docs/user-research.md`, `docs/decisions.md`, `docs/open-issues.md`, and `procurement/vendor-status.md`. The user's current instructions override historical checkpoints.

The latest task is to bring concrete MCU/home-programming options and continue engineering. Read `docs/mcu-options-2026-09-23.md` and its programming, hardware and stock evidence. STM32L072CBT6 is the recommended next architecture, not an implemented replacement or user-approved order. Fresh stock supports that candidate; all-MCU-domain 3.3 V regulation, OLED 3.0 V interfaces, ROM USB recovery and EEPROM journaling still require a coordinated design. Preserve Q3 as the baseline. The new ngspice study contains idealized subcircuits only; never describe it as a whole-board simulation or hardware pass.

**All new vendor quotations are paused until the user explicitly authorizes another.** Do not upload revisions, change quote drafts, advance automatic quotations, accept the old pending PCBWay Q3 notice, or send another technical review request. Read-only catalog/stock research and reading incoming replies are allowed. No spending, paid sourcing/preorder, order placement or manufacturing release is authorized.

The user requests adversarial functional review, meaningful deterministic simulation where useful, and a coherent committed review candidate for another agent. The user permits home programming and limited through-hole soldering when materially cheaper. This does not mandate an ESP32 redesign: the current MCU is **MSP430FR4133IG48R**, programmed with Spy-Bi-Wire. USB is charge-only. See the home-completion cost note for the supported scope and limits.

## Engineering truthfulness

- Q3 is a two-layer OLED candidate, not physically qualified. Source consistency, host tests, corner models and CAD checks are separate from measured electrical function, reliable assembly and manufacturing approval.
- Do not call September15 inventory observations current. Read the September22 stock report and distinguish in-house stock, MOQ/preorder, third-party stock, allocation and both-vendor acceptance.
- OLED X087-2832TSWIG02-H14/C18723015 is recognized by JLCPCB as an assembly component. Its corrected category is not an approved FPC heat/land/support process. Exact PCBWay sourcing/process acceptance remains open.
- Preserve the OLED I²C sink/rise margin, converter/cell current, capacitor inrush, charging/protection/thermal, battery-pack, FRAM brownout, effective-capacitance, fit and runtime gaps. Simulated assumptions must not become specifications.
- Preserve Q1/Q2 and the September15 Q3 RFQ archive as historical evidence. New analysis belongs in dated files. Do not overwrite frozen packages to make their old claims appear current.
- The original Q1 source/binary mismatch allegation was refuted: TI's LCD4MUX includes LCDSON, and an exact rebuild reproduced the HEX. Missing LCD reservoir capacitors were real; the Q3 OLED removes that LCD circuit.

## Active design and verification

Q3 native sources live in `electronics/q3/`, target firmware in `firmware/q3-oled/`, mechanics in `mechanical/q3/`, and procurement evidence in `procurement/q3/`. The top-level firmware and older directories are historical separate revisions. Never run a Q1/Q2 builder against Q3.

Run `scripts/verify_q3.py` for model/schematic/PCB/BOM/CPL consistency and source-bound native evidence; `scripts/test_verify_q3.py --full --bound` checks deliberate corruption rejection. A saved DRC report revalidated against unchanged inputs is not a new native DRC run. One exact documented J1/SW2 courtyard projection is disclosed; no electrical-clearance or connectivity exception is allowed.

Any actual design change requires corresponding native synchronization, fresh ERC/DRC/parity, exports, firmware and mechanics checks as affected. `build_q3_board.py` can discard routes; do not regenerate the routed board casually. Read `docs/build-and-verify.md` first. Retain four enclosure parts (base, front lid, rear lid, battery keeper), not the obsolete one-piece lid.

Firmware factory initialization clears exactly0x1800–0x1821. Ordinary updates must preserve all information FRAM0x1800–0x19FF. Verify sources, exact compiler flags, ELF/HEX/map/listing hashes and the factory/application separation. A successful flash does not qualify the hardware.

Run `scripts/verify_project.py` to preserve prior-revision provenance. Never infer physical qualification from a package existing or from old reports passing.

## Procurement and handoff

The September15 JLCPCB five-board automatic result was $255.86 plus separately displayed $3.28 depaneling; final freight, battery/harness, keycaps, programming/testing and delivered costs were incomplete. There is no observed ten-unit Q3 total. PCBWay Q3 calculators excluded components/services and its representative cautioned they were not final prices. The old pending Q3 agreement is inactive during the quote pause. No payment/manufacture occurred.

Preserve quote history in `procurement/q3/portal-quotes.json`, `procurement/quote-tracker.json` and the vendor ledger. Historical portal-first and correspondence instructions do not authorize activity during the current pause. When quoting is reauthorized, use one consolidated revision and one communication channel per unresolved matter.

## Repository maintenance and privacy

Commit/push coherent engineering progress to the existing branch/draft PR; do not merge or invent reviewer approval. Update the review entry point and current status after material findings. Distinguish planned, checked, submitted, acknowledged, quoted, paid and released.

This repository is public. Do not commit credentials, mail/account IDs, personal delivery/contact details, private screenshots or signed attachment links. The ignored Q3 DSN/SES are local router-exchange provenance; the DSN contains a local path and is checksum-bound. Do not stage or silently sanitize those files. They are excluded from the frozen RFQ. Keep private working material ignored.
