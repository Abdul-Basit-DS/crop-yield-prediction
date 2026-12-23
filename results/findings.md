**Extra Trees / leaf 1** was the strongest ML candidate in validation. The overall validation leader was **Last observation**.

Across 2,937 records from 2009–2013, selected ML achieved **RMSE 2.170 t/ha**, MAE 1.065 t/ha and R² 0.9383. Its RMSE was **38.8% lower** than the historical median and **3.1% higher** than the last observation. Average predictions were 0.485 t/ha below observed yields.

The largest crop MAE was for **Potatoes** (2.15 t/ha). Compare crop scales before interpreting that gap. The biggest permutation effect came from **Item**. 26 holdout rows had a country–crop pair absent from training.

**Decision.** Keep the simple benchmarks in the decision process. The selected ML model did not consistently lead across validation and both holdout comparisons. The sample ends in 2013. For operational use, verify the source, add soil, irrigation and fertiliser measurements, and test on recent years. For pre-season forecasts use lagged inputs or archived forecasts. Evaluate unseen countries separately and calibrate prediction intervals on later data.