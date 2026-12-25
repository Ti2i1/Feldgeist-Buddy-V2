# Rendering

The PCB references original project-created WRL models in Kicad/Libraries/Models/ plus official KiCad standard STEP models in the KiCad installed libraries. Corresponding project-created STEP solids and their procedural FreeCAD generator are included.

1. Install KiCad 10 and the official KiCad 3D packages, or obtain the matching models from the official archives.
2. Run KICAD_MODEL_DIR=/path/to/kicad/3dmodels python3 docs/render-tools/generate_preview_models.py to resolve the models into a temporary local render-only copy.
3. Render preview-render/Mgb_render.kicad_pcb with kicad-cli pcb render.

The published render used the following official archived KiCad STEP paths, fetched directly from https://github.com/KiCad/kicad-packages3D (official archive). No archived model collection is redistributed here.
- Capacitor_SMD.3dshapes/C_0402_1005Metric.step
- Capacitor_SMD.3dshapes/C_0603_1608Metric.step
- Capacitor_SMD.3dshapes/C_0805_2012Metric.step
- Capacitor_SMD.3dshapes/C_1206_3216Metric.step
- Connector_PinHeader_2.00mm.3dshapes/PinHeader_1x03_P2.00mm_Vertical.step
- Diode_SMD.3dshapes/D_SOD-123.step
- Inductor_SMD.3dshapes/L_1008_2520Metric.step
- LED_SMD.3dshapes/LED_0603_1608Metric.step
- Package_LGA.3dshapes/LGA-14_3x2.5mm_P0.5mm_LayoutBorder3x4y.step
- Package_TO_SOT_SMD.3dshapes/SOT-23.step
- Package_TO_SOT_SMD.3dshapes/SOT-666.step
- Resistor_SMD.3dshapes/R_0402_1005Metric.step
- Resistor_SMD.3dshapes/R_0603_1608Metric.step

## License

The project-created Python tools are licensed under [MIT](../../LICENSES/MIT.txt). The model generator is also available under [CERN-OHL-W-2.0](../../LICENSE) as hardware design source. The generated project models and published renders have the licenses described in [LICENSE-SCOPE.md](../../LICENSE-SCOPE.md).
