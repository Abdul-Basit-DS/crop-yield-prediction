# Crop Yield Prediction Using Machine Learning

We estimate annual country-level yield from country, crop, year, rainfall, pesticide use and temperature. The goal is to check whether regression improves on the last recorded yield. Annual inputs may be unavailable before planting.

## Data and workflow

Download yield_df.csv from [Rishi Patel on Kaggle](https://www.kaggle.com/datasets/patelris/crop-yield-prediction-dataset) and place it beside Crop_Yield_Prediction.ipynb. The local project folder already includes this file. The source credits FAO and the World Bank. Do not rename the columns.

Run the single notebook in order. It cleans 28,242 rows into 13,130 country–crop–year records, explores development data, trains models with expanding validation windows, tests on 2009–2013 and saves the fitted pipeline for the demo. All paths start at the repository root. Run the notebook before launching the demo.

## Key results

Extra Trees led trained models in validation. On 2,937 test rows it achieved MAE 1.065 t/ha, RMSE 2.170 t/ha and R² 0.9383. The last observed yield had the lowest overall RMSE at 2.104 t/ha. History Ridge achieved 2.110 t/ha. The evaluation ends in 2013 and covers national averages.

## Reproduce on Windows

From PowerShell in the project folder, use Python 3.10 with Tk support.

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -m ipykernel install --user --name crop-yield --display-name "Crop Yield"
    .\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=600 Crop_Yield_Prediction.ipynb

Alternatively open the notebook in VS Code with the Jupyter extension or an existing Jupyter installation, choose the Crop Yield kernel and Run All. The notebook creates or updates results in the current directory.

## Results directory


- clean.csv contains one record per country, crop and year.
- validation.csv records chronological model selection. scores.csv records final performance.
- predictions.csv gives individual test estimates and residuals. crop_errors.csv summarises performance by crop.
- Yield and errors use hg/ha unless marked t/ha. MSE uses squared units. Residual equals observed minus predicted. Bias uses predicted minus observed.
- Ten numbered PNG files provide figures for slides. findings.md contains the main conclusions.
- pipeline.joblib contains the fitted ML model, preprocessing, feature names, known pairs and training ranges.



## Demo

After running the notebook, run python demo.py from the activated environment. Choose a country, crop and year and click Estimate yield. The observed yield only applies to the original values. Load only trusted joblib files.

