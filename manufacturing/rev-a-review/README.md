# Rev. A — manufacturing review exports

**NOT FOR FABRICATION OR ASSEMBLY.** These files are a preflight snapshot, not an approved production release. The board remains untested.

Source: Feldgeist Buddy V2, current KiCad PCB blob `472cce0eb22fbbb4877691887db28f54411149e2` and the matching Rev. A schematic hierarchy. Exported on 2026-12-25 with KiCad 10.0.8. No design geometry or component selection was changed.

## Contents

- `Feldgeist_RevA_Gerbers_REVIEW.zip`: four copper layers, two solder-mask layers, two silkscreen layers, two paste layers, outline, Gerber job metadata and separate PTH/NPTH Excellon drill files (absolute coordinates, mm).
- `BOM_full_REVIEW.csv`: ungrouped schematic BOM, 67 references, including test pads and through-hole parts.
- `Positions_all_REVIEW.csv`: native KiCad coordinates for 69 references, including five bare test pads and two mounting holes. Not an assembly instruction.
- `BOM_candidate_REVIEW.csv` and `CPL_candidate_REVIEW.csv`: 58 candidate SMT references. Four SMD footprints (MIC1, SW8, SW11, Jrd1) were manually included because the KiCad SMD-only export omitted them due to footprint attributes. J13 pogo pads, test points, mounting holes and through-hole parts are excluded. This does **not** settle the final assembly or hand-soldering variant. 42 candidate SMT references lack a designated JLC/LCSC part number. No missing part numbers or rotation corrections have been guessed.

## Blocking issues

- Fresh DRC: 18 errors, 303 warnings, zero unconnected items. Eight courtyard overlaps, five copper-to-NPTH clearance errors at USB-C J12, and five barcode visual-clearance errors.
- SW3, SW8 and SW11 need mechanical review; verify the exact switch and connector package drawings and ESP32-S3 module footprint before fabrication.
- Confirm assembly side, every component identity, actual population options and pick-and-place rotations with the assembler. The candidate placement file uses KiCad absolute coordinates in mm; the BOM is not an approved purchasing list.
- The export environment substituted the unavailable fonts Segoe UI Black and MV Boli with OpenAI Sans Bold. Silkscreen appearance and clearances therefore need review; re-export from a machine with the intended fonts if exact appearance is required.
- The Gerber job reports 42.55 × 42.55 mm, 4 copper layers and nominal design thickness 1.5862 mm. Surface finish, stackup and manufacturing tolerances have not been approved.

Hardware fabrication outputs are covered by CERN-OHL-W-2.0 to the extent applicable; see [LICENSE](../../LICENSE) and [LICENSE-SCOPE.md](../../LICENSE-SCOPE.md). Third-party rights remain subject to their own terms.
