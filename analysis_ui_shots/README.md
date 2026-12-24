# Data analysis screenshots

The 2026-09-18 refresh replaced 21 screenshots; the remaining UI captures are retained from 2026-09-09. The refreshed views show the MHz phasor controls. The 2D separation plot was refreshed on 2026-09-20 from the current exported facet layout, including a promoted panel and the **Main plot** marker. On 2026-10-22, the grouping views were refreshed and `config_group_edit.png` added for the column editor's bulk bar, and the five full-page overviews (`feature_comparison`, `feature_histogram`, `phasor_analysis`, `dimension_reduction`, `classification`) were recaptured in a 1440 px window without the removed table-source checkbox. On 2026-10-26 (v1.15.2), the linked column-editor views and the five overviews were recaptured for the editor that now opens on upload, and `config_review.png` and `config_doubts.png` (from the sample `wine_quality.csv`) were added. The `config_*_full.png` companions, `config_upload.png`, `config_save.png`, and `config_manage.png` predate this layout; no page links them. On 2026-12-02 (v1.16.0), seven views were recaptured and `classification_grouped.png` added; full-page shots are 2× tiles from Claude in Chrome, stitched, with `window.innerHeight` set to the image's CSS height because charts cap at 85% of it. On 2026-12-11 (v1.17.0), `phasor_analysis.png` and `phasor_encodings.png` were recaptured for the Phasor Plot's Collapse by picker and merged Opacity | Shape selector, and `phasor_collapse_by.png` was added; these are single captures from a headless Chrome window at 2× (1440 × 1015 for the overview, 1920 px wide for the two crops). Also on 2026-12-11 (v1.17.0), `classification_grouped.png` was recaptured with each of ten patients held out, from the synthetic `patients.csv`, and `classification_grouped_controls.png`, `classification_grouped_plots.png`, and `classification_grouped_fold.png` (Fold 7: P07) were added; all are 1844 px wide crops of captures from a headless Chrome window at 2× (1440 × 1700). The plots and one-fold views share one crop (Fold to plot row, ROC curve, confusion matrix) because the chapter shows them as two tabs. `classify_by.png` and `performance_metrics.png` were recaptured from `patients.csv` with random rows, because the chapter pairs them in tabs with `classification_grouped_controls.png` and `classification_grouped.png`; the two controls crops match (class-imbalance expander open, through the status line). Legend Font Size is 12 in these views (default 18), the largest size at which the ROC legend clears the curve for the pooled plot and for every fold. The grouped results are taller than before (1683 px, was 1592) because the table lists ten patients, and they now end at the table: the Fold to plot row is in the two plot crops. On 2026-12-14 (dev build v1.17.0-7, after 1.17.0), `config_applied.png` and the five full-page overviews (`feature_comparison`, `feature_histogram`, `phasor_analysis`, `dimension_reduction`, `classification`) were recaptured for the new summary row in the left column: **✏️ Edit column roles** (formerly Fix Categorical & Numerical features) beside **➕ Categorical feature**, no Data uploaded successfully line, the uploader's **+** beside the file, and a thin rule above the feature pickers. The overviews are single captures from a headless Chrome window at 2× at their earlier sizes (1440 px wide; 1116, 1107, 1015, 1165 and 1110 px high), with `inhibitors.csv` saved as the profile `flim`, so `phasor_analysis.png` now reads `flim:` instead of `Auto-detected:`. `config_applied.png` kept its width and is shorter (762 × 368, was 412) without the success line. `create_categorical_merge.png`, `create_categorical_split.png`, and `create_categorical_use.png` were added, 1844 px wide crops from `inhibitors.csv`: `treatment` merged into `pathway` (glycolysis: 2DG, IAA; OXPHOS: Antimycin, Cyanide), `Lifetime fit_nadh: tm` split at 900 and 1100, and `pathway` as a filter and Color by. `classify_by.png`, `classification_grouped_controls.png`, and `distribution_correlation.png` were not retaken; the app now prints the class names in their status line, and the group name in the Pearson line, in code font. On 2026-12-16 (dev build v1.17.0-27), `hierarchical_clustering.png` and `hierarchical_clustering_toy.png` were added, from a headless Chrome window at 2× and 1440 px wide in the light theme. The overview (2880 × 2455) is a full-page capture trimmed below the export button: `inhibitors.csv` with the profile `flim`, the Lifetime fit_nadh and Lifetime fit_fad groups plus `redox_ratio`, and Color by `cell_line` and `treatment`. The toy view (1845 × 984) is the plot alone for `hierarchical_toy.csv`, with all four features and Color by `treatment` and `mouse`. On 2026-12-16 (dev build v1.17.0-31), `config_applied.png`, the five full-page overviews and `hierarchical_clustering.png` were recaptured for the button renamed **✏️ Column roles**; the Multivariate overviews now also list Hierarchical Clustering. They keep the earlier method, sizes and settings (`config_applied.png` 763 × 368, `hierarchical_clustering.png` 2880 × 2424), except that `classification.png` picks the five-way class comparison, which is no longer the default. `create_categorical.gif` was added: 1320 × 900 at 1×, 10 fps, 36 s, from a headless Chrome screencast of `inhibitors.csv` with the profile `flim`, merging `treatment` into `pathway` (glycolysis: 2DG, IAA; OXPHOS: Antimycin, Cyanide) and then setting Color by to `pathway`. Headless Chrome draws no pointer, so the GIF's pointer and click rings are drawn into the page. Also on 2026-12-16, `create_categorical_split.png` and `create_categorical_use.png` were recaptured with a numerical example, because the GIF shows the merge: `Derived: redox_ratio` split at 0.88 (median 0.8775) into `redox_level` with the ranges renamed `1 low` and `2 high`, then `redox_level` as a filter and Color by over nadh τm separated by `cell_line`. Both are 1845 px wide crops (1118 and 1720 px high) from a headless Chrome window at 2×, 1440 px wide. No page links `create_categorical_merge.png` any more. On 2026-12-18, from the app's `main` branch after 1.17.1 (commit `929e6c0`, not yet released), `explore_mode.png` was added: 2592 × 2430, the page below the top bar in a 1440 px window at 2×, `inhibitors.csv` with the guessed column roles, Explore mode on with every group except the two Intensity texture groups (26 features), and Color by `cell_line` on its Panc1 matrix, with the pointer on the square X nadh Perimeter, Y nadh Area so its hover box shows (r 0.89, n 4,563; headless Chrome draws no pointer). `distribution_correlation.png` (2480 × 170) and `2d_gmm_table.png` (2532 × 918; it was 932 high, and the app now leaves less space between the two tables) were recaptured in a 1920 px window because the statistics lines now name each color group in its plot color: X nadh τm, Y fad τm, treatment filter `0-control`, Color by `cell_line`, Regression line on, and 2D Gaussian Mixture Model on for the tables. Their numbers are unchanged. On 2026-12-22, from the app's `main` branch after 1.17.2 (commit `5c6e378`, not yet released), seven views were recaptured for Classification's new plots: each confusion matrix square now shows the percentage of its true label above the count, Axis Label Font Size now also sets the tick labels, the feature importance plot is drawn at the scale of the other two, and **All folds** (formerly All folds (pooled)) draws the mean ± SD of the folds' ROC curves. `roc_multiclass.png` (1233 × 1268), `confusion_matrix.png` (1233 × 1147), and `feature_importance.png` (2498 × 1256) use `inhibitors.csv` with both font sizes at 12 in a 1920 px window, and their numbers are unchanged. `classification_grouped_plots.png` and `classification_grouped_fold.png` use Axis Label Font Size 18 and Legend Font Size 12, and are 1112 px high (was 1148) to end above the feature importance plot. `performance_metrics.png` and `classification_grouped.png` were recaptured because the 2026-12-11 scores could not be reproduced from the published `patients.csv`; the chapter's numbers were updated to match (0.7735 for random rows, 0.7009 ± 0.0663 with patients held out). On 2026-12-23, from `main` at commit `56dcc36` (not yet released), four views were recaptured for the rewritten split-by-a-column section. `classification_grouped_plots.png` now shows **All folds** as one ROC curve of every held-out row over each fold's thin curve, with the point named `Operating point` (AUC 0.78, against the table's 0.8216 ± 0.0761). `classification_grouped.png` (1844 × 1712, was 1683) has the longer caption under the tables, and `classification_grouped_fold.png` was retaken with it; their numbers are unchanged. `feature_importance.png` (2498 × 1198, was 1256) has the title `Feature Importances` and no x-axis label, from the same 1920 px window with both font sizes at 12. Four views of the chapter's six-row toy table were added (`classification_toy_fold.png`, `classification_toy_fold_tuned.png`, `classification_toy_plots.png`, `classification_toy_plots_tuned.png`; 1844 × 1112, Logistic Regression, Axis Label Font Size 18, Legend Font Size 12), with **Threshold tuning** at `None` and at `Balanced Accuracy`. A **Fold to plot** box reads `All folds` only until a fold has been picked, so each view of all folds comes from a fresh upload.

Keep analysis UI screenshots in this folder, using stable lowercase `snake_case.png` filenames. Refresh existing views in place, preserving their dimensions and conceptual content. Use `_full.png` for the full viewport companion to a focused crop. Standalone overview captures retain their established descriptive names, such as `feature_comparison.png` and `classification.png`. Link to assets using repository-relative paths and list them below; temporary capture files belong outside the documentation assets.

The configuration walkthrough uses [iris.csv](iris.csv). The split-by-patient views use [patients.csv](patients.csv), written by `scripts/make_patients_csv.py`. The Hierarchical Clustering chapter's four-cell toy table is [hierarchical_toy.csv](hierarchical_toy.csv). The Classification chapter's six-row toy table is [classification_toy.csv](classification_toy.csv). The scientific figures `gmm_example.png`, `gmm_hard1.svg`, and `gmm_hard2.svg` are retained separately from the UI captures.

## Configuration walkthrough

| View | Asset |
|---|---|
| 01 upload detail | [config_upload.png](config_upload.png) |
| 01 upload full | [config_upload_full.png](config_upload_full.png) |
| 01 editor on upload | [config_review.png](config_review.png) |
| 02 review detail | [config_columns.png](config_columns.png) |
| 02 review full | [config_columns_full.png](config_columns_full.png) |
| 02 flagged guesses | [config_doubts.png](config_doubts.png) |
| 03 grouping detail | [config_num_group.png](config_num_group.png) |
| 03 grouping full | [config_num_group_full.png](config_num_group_full.png) |
| 03 group edit detail | [config_group_edit.png](config_group_edit.png) |
| 04 save detail | [config_save.png](config_save.png) |
| 04 save full | [config_save_full.png](config_save_full.png) |
| 05 applied detail | [config_applied.png](config_applied.png) |
| 05 applied full | [config_applied_full.png](config_applied_full.png) |
| 06 reopen detail | [config_manage.png](config_manage.png) |
| 06 reopen full | [config_manage_full.png](config_manage_full.png) |

## Analysis views

| View | Asset |
|---|---|
| classification full | [classification.png](classification.png) |
| classification grouped controls | [classification_grouped_controls.png](classification_grouped_controls.png) |
| classification grouped one fold | [classification_grouped_fold.png](classification_grouped_fold.png) |
| classification grouped plots | [classification_grouped_plots.png](classification_grouped_plots.png) |
| classification grouped results | [classification_grouped.png](classification_grouped.png) |
| classification importance plot | [feature_importance.png](feature_importance.png) |
| classification metrics | [performance_metrics.png](performance_metrics.png) |
| classification roc confusion | [confusion_matrix.png](confusion_matrix.png) |
| classification roc roc | [roc_multiclass.png](roc_multiclass.png) |
| classification target controls | [classify_by.png](classify_by.png) |
| classification toy all folds | [classification_toy_plots.png](classification_toy_plots.png) |
| classification toy all folds tuned | [classification_toy_plots_tuned.png](classification_toy_plots_tuned.png) |
| classification toy one fold | [classification_toy_fold.png](classification_toy_fold.png) |
| classification toy one fold tuned | [classification_toy_fold_tuned.png](classification_toy_fold_tuned.png) |
| comparison encodings | [comparison_widget.png](comparison_widget.png) |
| comparison filters | [filter.png](filter.png) |
| comparison full | [feature_comparison.png](feature_comparison.png) |
| comparison plot | [feature_comparison_plot.png](feature_comparison_plot.png) |
| create categorical merge | [create_categorical_merge.png](create_categorical_merge.png) |
| create categorical split | [create_categorical_split.png](create_categorical_split.png) |
| create categorical use | [create_categorical_use.png](create_categorical_use.png) |
| create categorical animation | [create_categorical.gif](create_categorical.gif) |
| dimension encodings | [dimension_encodings.png](dimension_encodings.png) |
| distribution explore mode | [explore_mode.png](explore_mode.png) |
| distribution gmm plot | [feature_distribution_components.png](feature_distribution_components.png) |
| distribution results download | [2d_gmm_download.png](2d_gmm_download.png) |
| distribution results tables | [2d_gmm_table.png](2d_gmm_table.png) |
| gmm naming download | [gmm_download.png](gmm_download.png) |
| gmm naming table | [gmm_table.png](gmm_table.png) |
| gmm plot | [gmm.png](gmm.png) |
| hierarchical clustering full | [hierarchical_clustering.png](hierarchical_clustering.png) |
| hierarchical clustering toy plot | [hierarchical_clustering_toy.png](hierarchical_clustering_toy.png) |
| histogram full | [feature_histogram.png](feature_histogram.png) |
| phasor coordinates | [phasor_coordinate_select.png](phasor_coordinate_select.png) |
| styling export export | [analysis_export.png](analysis_export.png) |
| styling export reorder | [reorder_groups.png](reorder_groups.png) |
| styling export styling | [style.png](style.png) |
| superplot controls | [superplot_controls.png](superplot_controls.png) |
| superplot plot | [superplot.png](superplot.png) |

## Category selection and separation

| View | Asset |
|---|---|
| distribution correlation | [distribution_correlation.png](distribution_correlation.png) |
| distribution separate cell line plot | [distribution_separate_cell_line_plot.png](distribution_separate_cell_line_plot.png) |
| histogram separate cell line | [histogram_separate_cell_line.png](histogram_separate_cell_line.png) |
| multivariate picker except | [multi_select.png](multi_select.png) |
| phasor collapse by | [phasor_collapse_by.png](phasor_collapse_by.png) |
| phasor encodings | [phasor_encodings.png](phasor_encodings.png) |
| phasor full | [phasor_analysis.png](phasor_analysis.png) |
| phasor plot detail | [phasor_plot.png](phasor_plot.png) |
| umap overview | [dimension_reduction.png](dimension_reduction.png) |
| umap separate detail | [umap_separate.png](umap_separate.png) |
