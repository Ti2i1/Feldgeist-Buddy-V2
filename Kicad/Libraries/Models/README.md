# Project-created 3D models

These STEP and WRL models were generated independently from publicly documented package dimensions and the footprint-local coordinate system. They do not contain vendor-distributed CAD geometry, SamacSys assets, or downloaded third-party model files. STEP files are geometric solids; WRL files preserve the visual colours for KiCad. The generator is in docs/render-tools/build_feldgeist_models.py.

**Not certified for mechanical fit:** body dimensions are nominal when available; details such as actuator shapes, pin thickness, internal connector contacts, shield details and heights are approximations. The antenna artwork is illustrative and not an RF routing design. The two switch footprints still need mechanical verification.

### License

Project-created STEP and WRL model files are covered by [CERN-OHL-W-2.0](../../../LICENSE). Their procedural source is provided in [build_feldgeist_models.py](../../../docs/render-tools/build_feldgeist_models.py), additionally available under MIT. See [license scope](../../../LICENSE-SCOPE.md). Third-party manufacturer references remain subject to their own terms.

### Dimensional sources

- Espressif ESP32-S3-MINI-1 module datasheet, section 10: https://documentation.espressif.com/esp32-s3-mini-1_mini-1u_datasheet_en.pdf
- JAE DX07S016JA1R1500 package outline: https://www.mouser.com/pdfDocs/MB-0350E_DX07_16-POS_RECEPTACLE-2.pdf
- Hirose DF13-4P-1.25DSA: https://www.hirose.com/en/product/p/CL0536-0103-4-25
- Alps Alpine SSAJ110100: https://tech.alpsalpine.com/e/products/detail/SSAJ110100/
- XKB TC-1101DE-B-A product dimensions: https://item.szlcsc.com/586973.html
- XUNPU TS-1088 series: 3.9 x 3 x 2 mm nominal; check exact selected variant.
- TI BQ25185, TPS631000 and ESD441 component datasheets.
- ZillTek ZTS6117 and JUSHUO AFC07-S15ECA-00 package drawings (see migration notes).

The 13 other distinct package models used in the render are from the official KiCad model archive, referenced through the KiCad standard library path rather than redistributed in this repository. See docs/render-tools/README.md.
