# Week 4 – HR Metrics & Predictive Analytics

## Project question
Can the available HR attributes distinguish records labelled **Resigned** from those labelled **Active** in the simulated Week 1 dataset?

## Dataset and target
The original cleaned dataset contains 200 fictional employees. The 20 records marked `On Leave` were excluded because their eventual employment outcome is unknown. The modelling sample contains 180 records: 148 Active and 32 Resigned. The target is retrospective classification of the provided status, not a true forecast of future resignation.

## Deliverables
- [Week 4 predictive analytics report](./Week_4_HR_Predictive_Analytics_Report.md) – report text and findings.
- [Python modelling script](./week4_attrition_model.py) – preprocessing, model training, tuning, validation, evaluation and figure generation.
- [Cleaned HR dataset](./hr_employee_data_cleaned.csv) – synthetic Week 1 data copied for reproducibility.
- [Model evaluation JSON](./week4_model_evaluation.json) – dataset counts, settings and holdout metrics.
- [Cross-validation metrics CSV](./week4_model_metrics.csv) – model comparisons and grid-search results.
- [Python requirements](./requirements.txt) – dependencies.

When the script is run, it also generates `week4_attrition_model.joblib`, `week4_test_predictions.csv` and five PNG figures in `figures/`.

## Method
- Primary model: L2-regularised logistic regression with class weighting.
- Comparator: shallow decision tree (maximum depth 3, minimum leaf size 5).
- Baseline: majority-class classifier.
- Stratified 75/25 training/test split, random state 42.
- Five-fold stratified cross-validation; logistic regularisation `C` selected from 0.01, 0.1, 1 and 10 using training-only ROC-AUC.
- Categorical predictors one-hot encoded; numeric predictors median-imputed and standardised within a scikit-learn pipeline.

Predictors: Department, Job_Role, Location, Annual_Salary_INR, Performance_Rating, Training_Hours and Absence_Days. Direct identifiers, the target-defining status, Age, Gender and Hire_Date are excluded.

## Main results and critical interpretation
The logistic regression model achieved holdout ROC-AUC **0.595**, recall **0.625** and precision **0.250** at a 0.50 threshold. Its confusion matrix was TN=22, FP=15, FN=3, TP=5. However, mean training cross-validation ROC-AUC was **0.431**, below the 0.50 no-skill reference. The holdout contains only eight resigned cases, so the result is unstable and does not establish reliable predictive value.

The majority-class baseline achieved 82.2% accuracy by predicting every record as Active, but recall for resigned employees was zero. This illustrates why accuracy alone is misleading for imbalanced outcomes.

## Reproduce
1. Install Python 3 and dependencies: `pip install -r requirements.txt`.
2. Keep this script and `hr_employee_data_cleaned.csv` in the same folder.
3. Run: `python week4_attrition_model.py`.
4. The script saves the fitted model, anonymised test predictions, evaluation JSON/CSV and charts in `figures/`.

## Limitations and responsible use
The dataset is synthetic, small and contains few resigned records. There is no observation date, resignation date or defined prediction horizon, so this is not a genuine forward-looking attrition model. Location may act as a proxy and requires review. Results must not be used for hiring, promotion, discipline, termination, employee monitoring or individual risk scoring. A real project would require larger longitudinal data, time-based validation, calibrated predictions, subgroup fairness assessment and human governance.
