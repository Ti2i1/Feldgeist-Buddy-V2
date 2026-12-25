# Feldgeist library migration — Rev. A

Source: the original Rev. A design prior to the December 2026 library migration. The migrated revision preserves schematic connections and routed board placement.
Tested with KiCad 10.0.8.

## Contents
- Mgb/: migrated schematic hierarchy and project settings, with portable project library tables.
- Libraries/Feldgeist.kicad_sym: four newly drawn symbols, preserving original connection anchors, pin numbers, names and electrical types.
- Libraries/Feldgeist.pretty/: five newly drawn footprints, including two mechanical review candidates.
- Libraries/PogoPins.pretty/: existing user-owned library retained unchanged.
- footprint_map.json: old-to-new footprint identifiers.
- VALIDATION.txt: verification results.

The migrated PCB is included. All 91 footprint instances and 711 track/via objects were retained; eight footprint instances use replacement geometry. Pad-number/net assignments match the original. Zones were refilled. Verify against the original before fabrication. Open Mgb/Mgb.kicad_pro in KiCad 10 with both library directories.

## Review and next steps

The footprint updates were applied to the original routed PCB. Review the pad centers, orientation, dimensions, net assignments, clearances, solder mask/paste and mechanical clearances before approving each replacement. DRC after zone refill reported 18 errors (8 courtyard overlaps, 5 copper-edge errors, 5 barcode/graphic clearance errors), 303 warnings and zero unconnected items. This is not a fabrication-ready revision.

- BQ25185DLHR: official KiCad Texas DLH WSON footprint; review the exposed pad and land pattern.
- TPS631000DRLR: official KiCad SOT-583-8; pad dimensions differ from existing board. Inspect routing and solder mask.
- LSM6DSV32XTR: existing official KiCad LGA footprint retained.
- ESD441DPLR: fresh land pattern; existing generic bidirectional TVS symbol retained although the part is unidirectional. Confirm orientation and symbol semantics in a follow-up.
- ZTS6117: freshly drawn microphone footprint and symbol. Check pin 1 orientation; original pin types and stacked ground terminals were preserved.
- AFC07-S15ECA-00: freshly drawn connector pad pattern; confirm orientation, package outline, actuator clearance and courtyard against the actual mechanical drawing. Mount pad numbers 16/17 preserve the old board convention.
- SSAJ110100: **REVIEW**. Confirm exact locating lug geometry and PCB clearance or NPTH; the original footprint did not incorporate a locating hole.
- TC-1101DE-B-A: **REVIEW**. The old functional pad pitch and drill size were used as draft compatibility constraints; verify against a complete manufacturer drawing before use.
- ESP32-S3-MINI-1: the source schematic refers to KiCad's ESP32-S2-MINI-1 footprint. Retained as-is; independently verify the S3 module's land pattern before fabrication.
- Existing stock symbols with project-specific edits are unchanged; compare library mismatch warnings before applying global updates.
- The PCB references 13 official KiCad package models and 11 project-created models. The official KiCad model collection is not redistributed. The project-created representations are approximate; see [model provenance](Libraries/Models/README.md) and [license scope](../LICENSE-SCOPE.md).
- The custom symbols and footprints were redrawn from functional part data and manufacturer dimensions. Existing connection anchors, board placement and, for the two review-candidate switches, functional pad constraints were retained for compatibility; this was not a blind clean-room recreation.
- License scope and model documentation updated 2026-12-25. This documentation change does not alter electrical or mechanical geometry.

## Source references
- Texas Instruments BQ25185: https://www.ti.com/lit/ds/symlink/bq25185.pdf
- Texas Instruments TPS631000: https://www.ti.com/lit/ds/symlink/tps631000.pdf
- Texas Instruments ESD441: https://www.ti.com/lit/ds/symlink/esd441.pdf
- ST LSM6DSV32X: https://www.st.com/resource/en/datasheet/lsm6dsv32x.pdf
- ZillTek ZTS6117 datasheet: https://atta.szlcsc.com/upload/public/pdf/source/20200316/C481300_E502ED3C6CD2E047BF487B581971E50C.pdf
- JUSHUO AFC07-S15ECA-00 manufacturer drawing, revision A, 2024-05-18.
- ALPS Alpine SSAJ110100 product specifications; complete mechanical check pending.
- XKB TC-1101DE-B-A product specifications; complete mechanical check pending.
- Standard KiCad libraries: https://gitlab.com/kicad/libraries
