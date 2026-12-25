# Feldgeist Buddy V2

A compact, programmable handheld and keychain based on a custom ESP32-S3 board, with motion sensing, a round display interface and battery power.

> [!WARNING]
> **Hardware Rev. A — work in progress.** The board has not been manufactured or tested. The ECAD library migration is complete for the identified imported component symbols and footprints, but electrical and mechanical review is still required. Do not send this revision for fabrication yet.

| Front | Back |
| --- | --- |
| ![Front of PCB](docs/images/3D_RENDER_FRONT.png) | ![Back of PCB](docs/images/3D_RENDER_BACK.png) |

![Oblique PCB render](docs/images/3D_RENDER_PERSPECTIVE.png)

*KiCad renders of the design, not prototype photographs. The renders combine official KiCad STEP models with eleven independently created project models. Custom geometry is still a visual approximation and not a certified mechanical fit reference.*

## Hardware

| Subsystem | Design |
| --- | --- |
| MCU | ESP32-S3-MINI-1 |
| Motion sensor | LSM6DSV32XTR, six-axis IMU |
| Display | 1.28-inch round LCD interface (240 × 240, planned) |
| Input | Buttons, capacitive touch interface (planned) |
| Power | Single-cell LiPo, BQ25185 charger and TPS631000 3.3 V buck-boost |
| Connectivity | USB-C, I²C, UART service test points |
| PCB | Four layers, circular design |

The intended firmware includes a simple interactive companion, step counting, motion visualisation and sensor experiments. These features are planned, not implemented or validated.

## PCB layout

| Front copper / silkscreen | Back copper / silkscreen |
| --- | --- |
| ![Front copper layout](docs/images/F_CU.png) | ![Back copper layout](docs/images/B_CU.png) |

<details>
<summary>Schematics</summary>

| Main | MCU |
| --- | --- |
| ![Main sheet](docs/images/SCHEMATIC_MAIN.png) | ![MCU sheet](docs/images/SCHEMATIC_MCU.png) |

| Peripherals | Power |
| --- | --- |
| ![Peripherals sheet](docs/images/SCHEMATIC_PERIPHERALS.png) | ![Power sheet](docs/images/SCHEMATIC_POWER.png) |

</details>

## Development status

- Schematic and routed PCB: Rev. A.
- Identification and replacement of imported component libraries: completed for identified parts; mechanical review pending.
- PCB DRC after zone refill: 18 errors, 303 warnings, zero unconnected items in KiCad 10.0.8. Several warnings relate to unavailable global library tables in the validation environment.
- Firmware, enclosure, fabrication and prototype validation: pending.

Open `Kicad/Mgb/Mgb.kicad_pro` in KiCad 10. The local project library tables reference `Kicad/Libraries/`; install the official KiCad libraries separately.

## Repository layout

```text
Kicad/
├── Mgb/             # Schematic hierarchy, PCB and project
├── Libraries/       # Project symbols, footprints, PogoPins and 3D models
├── MIGRATION.md
├── VALIDATION.txt
└── footprint_map.json
docs/
└── images/          # Layout, schematic and 3D views
```

## License

The current revision uses official KiCad libraries and project-created symbols, footprints and 3D models. See [migration notes](Kicad/MIGRATION.md) and [3D model provenance](Kicad/Libraries/Models/README.md).

- Hardware, including original PCB artwork and project-created CAD models: [CERN-OHL-W-2.0](LICENSE).
- Rendering tools: [MIT](LICENSES/MIT.txt).
- Original documentation and images: [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- Official KiCad library material: [KiCad library license and design exception](https://www.kicad.org/libraries/license/).

See [LICENSE-SCOPE.md](LICENSE-SCOPE.md) for precise coverage and third-party exclusions.

Thanks to the electronics community for design feedback.
