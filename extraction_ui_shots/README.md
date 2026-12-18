# Data extraction screenshots

The 2026-09-18 refresh replaced 31 screenshots and added the three QPI views. The derived-feature detail and full views remain from 2026-09-09. On 2026-11-11 (v1.15.3), `config_2d_setting.png` was recaptured at the same size to show the new **Fit free background subtraction method** control. The current Numerical workflow combines metadata extraction, calibration, and numerical feature extraction in one step. On 2026-12-07 (v1.16.0-7, one lifetime fitter in place of Local and Hybrid), `irf_shift.png`, `time_gate.png`, `calibration_done.png` and `numerical_feature_extraction.png` were recaptured: the shifts now fall on 0.1-bin steps and the shift axis labels only those steps, and the Fitting Mode control is gone, so `calibration_done.png` kept its width and is shorter (1020 × 252). On 2026-12-11 (v1.17.0), `qpi_config.png`, `qpi_calibration.png` and `cat_slot_assign.png` were recaptured from a 1920 px wide headless Chrome window at 2×. `qpi_config.png` shows Effective magnification, the open Advanced: QPI constants expander and the Foreground mask suffix; `qpi_calibration.png` shows the new background-correction page on the bundled `flim_qpi` example. Both kept their width and are taller (3840 × 2640 and 3840 × 2688). `cat_slot_assign.png` shows the new dropdown label (2532 × 1250), from `inhibitors.csv` split by cell line with its three category columns removed. `cat.gif` and `cat.png` were not retaken and still show the old dropdown label, without Continue to Data Analysis. On 2026-12-18, from the app's `main` branch after 1.17.1 (commit `66553a2`, not yet released), `config_2d_setting.png` and `fov_decay_2d.png` were recaptured at their sizes (3552 × 532 and 1020 × 464) from a 1920 px wide headless Chrome window at 2×: 2D decay input now takes a laser rate and a bin width in place of the duration and time-bin count. Both show 50 MHz and 100 ps, the timing of the bundled `2d_decay` example, with `Lifetime fit` and `Lifetime fit free` selected. No page links `fov_decay_2d.png`. The same commit moved the fit-free calibration and background controls of every FLIM format to a second line; `config_calibration.png`, which no page links either, was not retaken and still shows one line without the background control.

Keep extraction UI screenshots in this folder, using stable lowercase `snake_case.png` filenames. Refresh existing views in place, preserving their dimensions and conceptual content. Use `_full.png` for the full viewport companion to a focused crop. Standalone overview captures retain their descriptive names, such as `config.png`, `fov.png`, and the three `qpi_*.png` views. Link to assets using repository-relative paths and list them below; temporary capture files belong outside the documentation assets.

## Extraction views

| View | Asset |
|---|---|
| calibration confirmed controls | [calibration_done.png](calibration_done.png) |
| categorical mapping full | [cat.png](cat.png) |
| categorical mapping preview | [cat_slot_assign.png](cat_slot_assign.png) |
| configuration 2d controls | [config_2d_setting.png](config_2d_setting.png) |
| configuration full | [config.png](config.png) |
| configuration profile | [config_profile.png](config_profile.png) |
| derived builder detail | [derived_features.png](derived_features.png) |
| extraction settings extractors | [config_feature_extractor.png](config_feature_extractor.png) |
| extraction settings suffixes | [config_file_suffix.png](config_file_suffix.png) |
| fitting options controls | [fitting_option.png](fitting_option.png) |
| metadata 2d controls | [fov_decay_2d.png](fov_decay_2d.png) |
| metadata full | [fov.png](fov.png) |
| metadata result | [fov_export.png](fov_export.png) |
| metadata steps | [extraction_steps.png](extraction_steps.png) |
| numerical result output | [feature_export.png](feature_export.png) |
| QPI configuration full | [qpi_config.png](qpi_config.png) |
| QPI calibration full | [qpi_calibration.png](qpi_calibration.png) |
| QPI results full | [qpi_results.png](qpi_results.png) |
| shift calibration diagnostic | [irf_shift.png](irf_shift.png) |
| standard calibration controls | [config_calibration.png](config_calibration.png) |
| time gates controls | [time_gate_choose.png](time_gate_choose.png) |
| time gates diagnostic | [time_gate.png](time_gate.png) |

## Numerical extraction progress and results

| View | Asset |
|---|---|
| extraction progress full | [numerical_feature_extraction.png](numerical_feature_extraction.png) |
