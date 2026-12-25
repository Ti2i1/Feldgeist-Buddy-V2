# License scope

Copyright © 2026 Ti2i1, to the extent applicable.

The repository uses different licenses for its hardware, software and documentation. These licenses apply only to rights held by the project author.

## Hardware — CERN-OHL-W-2.0

The following original project material is Covered Source under the [CERN Open Hardware Licence Version 2 – Weakly Reciprocal](LICENSE):

- The KiCad schematics, PCB layout, routing and project configuration in `Kicad/Mgb/`, including the project's own embedded silkscreen artwork.
- Project-created symbols and footprints, including the PogoPins library, in `Kicad/Libraries/`.
- Project-created STEP and WRL models in `Kicad/Libraries/Models/` and their source generator, `docs/render-tools/build_feldgeist_models.py`.
- Project-created hardware design and migration information needed to use or modify the design.

Source location: https://github.com/Ti2i1/Feldgeist-Buddy-V2

The hardware is provided as is, without warranty, as described in Section 6 of the license. The board and approximate mechanical models are not yet validated for fabrication.

## Tools — MIT

The project-created Python scripts in `docs/render-tools/` are available under the [MIT License](LICENSES/MIT.txt). The model generator is additionally available under CERN-OHL-W-2.0 as hardware design source; recipients may choose either license for the generator itself. Dependencies retain their respective licenses.

Firmware and enclosure files are not included in this revision; their licenses will be specified when they are published.

## Documentation and artwork — CC BY 4.0

Original project documentation, screenshots, renders and standalone original project artwork are available under [Creative Commons Attribution 4.0 International](LICENSES/CC-BY-4.0.txt). Attribute them to Feldgeist Buddy V2 / Ti2i1 and link to this repository. Hardware design source (including the original silkscreen artwork as embedded in the board) remains available under CERN-OHL-W-2.0. Project artwork was created with AI assistance; the licensing grants apply to any rights held, without asserting exclusive statutory copyright over AI-generated content.

## Third-party material

- Official KiCad library material remains subject to [CC BY-SA 4.0 with the KiCad design exception](https://www.kicad.org/libraries/license/). The exception applies to designs and generated design files, not to redistributing the KiCad libraries as a collection. Install the standard libraries and 3D models separately.
- The current published design replaces identified SamacSys/Supplyframe component-library artwork and CAD geometry with official KiCad or project-created alternatives. No permission is granted to redistribute SamacSys or other restricted third-party library assets. The migration does not itself remove historical copies.
- Component names, manufacturer drawings and datasheet references identify parts and technical sources; referenced third-party documents and brand assets are not relicensed here.
- Third-party logos, trademarks and other third-party elements remain subject to their own applicable terms. No trademark license or manufacturer endorsement is implied.

See [migration notes](Kicad/MIGRATION.md) and [3D model provenance](Kicad/Libraries/Models/README.md).
