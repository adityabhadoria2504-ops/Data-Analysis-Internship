# Week 4 – HR Metrics & Predictive Analytics

**Final project | Exploratory employee attrition classification**

HR DATA ANALYST INTERNSHIP  |  WEEK 4
WEEK 4  |  FINAL PROJECT
HR Metrics & Predictive Analytics
Exploratory employee attrition classification
Prepared as the Week 4 deliverable for the HR Data Analyst Internship
Dataset: simulated HR employee records | 200 cleaned rows originally
	Executive finding: The exercise demonstrates a complete classification workflow, but the model does not show reliable predictive value. Training cross-validation ROC-AUC was below the 0.50 no-skill reference, and the holdout test is small. The model is for learning only and is not suitable for employee-level decisions.


Executive summary
This project investigates whether a small set of HR metrics can distinguish employees recorded as Active from employees recorded as Resigned. The Week 1 cleaned dataset contains 200 fictional employee records. Twenty employees marked On Leave were excluded because the file does not establish whether they subsequently returned or left. The analytical sample therefore contains 180 records: 148 Active and 32 Resigned.
A regularised logistic regression model was built as the primary interpretable classifier, with a shallow decision tree and a majority-class baseline used for comparison. Preprocessing was implemented in a reproducible scikit-learn pipeline. A stratified 75/25 holdout split and five-fold stratified cross-validation on the training data were used. Regularisation strength was tuned using training-only cross-validation.
On the 45-record holdout set, logistic regression achieved ROC-AUC 0.595, recall 0.625 and precision 0.250 at a 0.50 probability threshold. It identified five of eight resigned cases but incorrectly flagged 15 active employees. Importantly, mean training cross-validation ROC-AUC was only 0.431, below the 0.50 no-skill reference. This mismatch and the very small sample mean that the apparent holdout result is unstable and should not be interpreted as evidence of a useful attrition model.
The most important conclusion is methodological: the project can demonstrate the end-to-end predictive analytics workflow, but the dataset is not sufficient for credible forward-looking attrition prediction. A real use case would require larger longitudinal records with features measured before the employee exit event, a clear prediction horizon, time-based validation, calibration and fairness review.
	Quick measure
	Result

	Original cleaned dataset
	200 employees

	Analytical sample
	180 employees (Active + Resigned)

	Resigned cases
	32 (17.8%)

	Holdout test set
	45 records (8 resigned)

	Logistic regression holdout ROC-AUC
	0.595

	Logistic regression training CV ROC-AUC
	0.431





1. Business question and target definition
Business question: Can the available HR attributes distinguish records labelled Resigned from those labelled Active in this simulated dataset?
This is framed as a binary classification task. The target was derived as follows:
	Employment_Status in source
	Model target
	Treatment

	Active
	0 – Active / not resigned
	Included

	Resigned
	1 – Resigned
	Included

	On Leave
	Not assigned
	Excluded from model sample



On Leave records were not forced into either class. A leave status is not the same as an exit, and the dataset does not provide enough follow-up information to decide the eventual outcome. The resulting target is therefore a classification of the supplied status field, not a forecast of a future resignation date or a defined 6- or 12-month attrition event.
2. Dataset and analytical preparation
The input was the cleaned CSV created during Week 1. The original cleaned file contains 200 rows and 14 columns. After excluding 20 On Leave records, 180 rows were retained. The sample includes 148 Active records and 32 Resigned records, giving a resignation share of 17.8% in the analytical sample.

Figure 1. Class distribution after excluding employees whose status is On Leave.
Predictor selection and leakage controls
	Predictor group
	Fields used
	Reason / handling

	Categorical
	Department, Job_Role, Location
	One-hot encoded; unseen categories ignored at scoring time.

	Numeric
	Annual_Salary_INR, Performance_Rating, Training_Hours, Absence_Days
	Median imputation and standardisation within the pipeline.

	Excluded identifiers
	Employee_ID, Employee_Name, Email
	Direct identifiers are not valid predictive features and are excluded.

	Excluded outcome
	Employment_Status
	Used only to construct the target; excluded from predictors to prevent target leakage.

	Excluded sensitive / weakly defined fields
	Age, Gender, Hire_Date
	Age and gender excluded for fairness-conscious feature selection; hire date omitted because tenure reference/snapshot timing is not defined and values include Unknown.



The decision to exclude Age and Gender is a precaution for this educational project, not a claim that these fields are irrelevant to workforce outcomes. The dataset has no formal observation date or documented business rationale for using them. Location remains in the feature set as a potentially sensitive proxy and would require review before any real-world use.
Preprocessing steps
Load the Week 1 cleaned CSV and validate that all required columns are present.
Create the binary target from Employment_Status, then remove On Leave rows from the modelling sample.
Separate predictors and target. Remove names, email addresses, employee IDs and the original status field from the features.
Impute categorical values with the most frequent category and numeric values with the median. This is implemented inside the pipeline to avoid fitting imputers on the test set.
One-hot encode categorical variables and standardise numeric features for logistic regression.
3. Train-test split and validation design
The data was split into 75% training and 25% test data using a fixed random seed (42) and stratification to preserve the class proportions. The training set contains 135 records (111 Active and 24 Resigned); the untouched holdout test set contains 45 records (37 Active and 8 Resigned). The small number of positive cases in the test set is a major source of uncertainty: each correctly or incorrectly classified resigned employee changes recall by 12.5 percentage points.
Five-fold StratifiedKFold cross-validation with shuffling and random state 42 was used on the training set. Logistic regression regularisation parameter C was selected through a grid search over 0.01, 0.1, 1 and 10, with ROC-AUC as the selection metric. The holdout set was reserved for final evaluation and was not used for tuning. A shallow decision tree (maximum depth 3, minimum leaf size 5) and a majority-class baseline were also evaluated.
4. Models considered
	Model
	Configuration
	Purpose

	Logistic regression
	L2-regularised; class_weight=balanced; liblinear solver; max_iter=3000; C chosen by training CV
	Primary interpretable binary classifier; class weighting addresses imbalance.

	Decision tree
	Maximum depth 3; minimum 5 records per leaf; class_weight=balanced
	Non-linear benchmark with constrained complexity.

	Majority-class baseline
	Predicts Active for every record
	Reference point showing why accuracy alone is misleading under class imbalance.



Class weighting was used for the logistic regression and decision tree to increase attention to the smaller Resigned class. The default classification threshold of 0.50 was retained for transparent reporting rather than tuned on the small holdout sample. Threshold choice is a business decision that would need to balance the cost of missed exits against the cost of unnecessary interventions.
5. Model evaluation and results
The results below use the 45-record holdout test set. ROC-AUC measures ranking quality across thresholds. Precision answers how many records flagged as Resigned were actually Resigned; recall measures how many actual Resigned cases were detected. F1 balances precision and recall. Balanced accuracy gives equal weight to sensitivity for each class.
	Model
	Accuracy
	Balanced acc.
	Precision
	Recall
	F1
	ROC-AUC
	PR-AUC

	Logistic regression
	0.600
	0.610
	0.250
	0.625
	0.357
	0.595
	0.261

	Decision tree
	0.244
	0.296
	0.094
	0.375
	0.150
	0.318
	0.154

	Majority-class baseline
	0.822
	0.500
	0.000
	0.000
	0.000
	0.500
	0.178



Training cross-validation check
	Model
	Mean 5-fold ROC-AUC
	Fold standard deviation
	Interpretation

	Logistic regression
	0.431
	0.061
	Below 0.50 reference

	Decision tree
	0.448
	0.089
	Below 0.50 reference

	Majority-class baseline
	0.500
	0.000
	At no-skill reference



The cross-validation scores do not support a reliable model: logistic regression averaged 0.431 and the decision tree 0.448, both below the 0.50 no-skill ROC-AUC reference. The majority-class baseline is exactly 0.500. The logistic regression holdout ROC-AUC of 0.595 is above 0.50, but the disagreement with training cross-validation suggests instability rather than a dependable signal.

Figure 2. Mean training-set five-fold ROC-AUC with fold standard deviation. The dashed line is the no-skill reference.

Figure 3. Holdout receiver operating characteristic curves for the three evaluated models.
Logistic regression confusion matrix

Figure 4. Confusion matrix at the default probability threshold of 0.50.
At this threshold the logistic model correctly identified 5 of the 8 resigned records (true positives) and missed 3 (false negatives). It correctly classified 22 Active records but incorrectly flagged 15 Active records as Resigned (false positives). Thus, 5 of the 20 records flagged by the model were truly Resigned, giving precision of 25.0%. The recall of 62.5% is not sufficient on its own to justify employee-level screening, especially given the false-positive burden.

Figure 5. Holdout precision-recall curve; the horizontal reference is the 17.8% positive-class prevalence.
Why accuracy alone is misleading
The majority-class baseline achieved 82.2% accuracy by predicting Active for every test record, but it detected none of the eight resigned cases (recall 0.0%). The class-weighted logistic model reduced accuracy to 60.0% but detected five resigned cases. Neither result is sufficient to call the model useful: the logistic model generated 15 false positives, and its cross-validation ROC-AUC was below the no-skill reference.
6. Interpretation and HR implications
This analysis should be treated as a demonstration of the modelling workflow rather than a finding about the drivers of employee resignation. The model produced a weak and inconsistent signal. The small sample, limited number of resigned examples and synthetic data generation process make it inappropriate to infer that any listed factor causes attrition.
In an actual organisation, HR could use aggregate descriptive analysis to form questions about workload, attendance, employee development, role fit and compensation. Those questions should be investigated with validated HR processes and employee feedback, not inferred from these model scores.
7. Limitations and responsible-use safeguards
Synthetic dataset: the employee records and outcomes are fictional. Model performance on this dataset does not estimate performance in a real organisation.
Small sample and few positive outcomes: only 32 of 180 included cases are Resigned, and the holdout has only eight resigned examples. Metrics are highly sensitive to a few records.
No temporal prediction setup: the dataset does not contain a documented observation date, resignation date or prediction horizon. The exercise classifies a supplied status, rather than predicting future resignation before it occurs.
Potential label and selection ambiguity: On Leave records were excluded, but the source does not explain how employment statuses were recorded or when they were recorded.
Limited predictors: there are no measures of engagement, manager changes, workload, commute, career progression, compensation history or employee feedback. Unobserved factors may matter more than available fields.
Potential proxies and bias: Department, Job_Role and Location can reflect organisational and geographic differences. Age and Gender were excluded, but fairness cannot be guaranteed without group-specific data and evaluation.
Threshold and calibration: the 0.50 threshold is a transparent default, not an economically validated threshold. Predicted probabilities have not been calibrated.
No external or temporal validation: only one random split was used. Results may change materially with a different sample or time period.
Recommendations for a real HR attrition project
Build a larger longitudinal dataset with a well-defined snapshot date, resignation date, and prediction window (for example, resignation within the next 6 or 12 months). Use only features known before the prediction date.
Include relevant and ethically collected variables such as tenure, role and pay history, internal mobility, engagement survey trends, manager changes and workload indicators, subject to privacy and governance requirements.
Use a time-based train/validation/test design so later periods are held out. Compare regularised logistic regression with tree-based methods, but retain a simple baseline.
Evaluate ROC-AUC, PR-AUC, recall, precision, balanced accuracy, calibration and confidence intervals. Select thresholds based on the actual costs of false positives and false negatives.
Perform fairness analysis and adverse-impact review across appropriate groups. Do not create automated employee risk labels or use model outputs as grounds for adverse employment action.
If approved for a legitimate HR use case, use aggregate insights to improve organisational conditions, with human oversight, transparency and a clear process for employees to challenge errors.
8. Reproducibility and files included
The analysis is reproducible using the included Python script and the Week 1 cleaned CSV. Run the script from the Week 4 folder after installing the listed packages.
	File
	Purpose

	week4_attrition_model.py
	Complete preprocessing, model training, hyperparameter tuning, validation, evaluation and chart-generation code.

	hr_employee_data_cleaned.csv
	Copy of the cleaned Week 1 synthetic dataset used as the model input.

	week4_attrition_model.joblib
	Fitted logistic regression pipeline and metadata for reproducibility; educational use only.

	week4_model_metrics.csv
	Cross-validation and hyperparameter-grid ROC-AUC results.

	week4_model_evaluation.json
	Dataset counts, feature list, split settings and holdout metrics.

	week4_test_predictions.csv
	Anonymous holdout test predictions; contains no names, IDs or email addresses.

	figures/*.png
	Target balance, cross-validation benchmark, ROC, confusion matrix and precision-recall visualisations.

	requirements.txt
	Python package dependencies.



Run instructions
Install Python 3 and the packages listed in requirements.txt.
Place week4_attrition_model.py and hr_employee_data_cleaned.csv in the same folder.
Run: python week4_attrition_model.py
The script writes the fitted model, anonymous predictions, metrics, JSON summary and figures to that folder.
Conclusion
Week 4 completes the predictive analytics workflow by defining a target, preparing features, fitting and comparing classification models, tuning regularisation, validating with cross-validation and evaluating the final holdout. The exercise also demonstrates why model evaluation must go beyond accuracy and why weak or unstable performance should be reported honestly. The resulting artifact is suitable as an educational portfolio demonstration of the modelling process, but it is not a reliable employee attrition prediction system.
Dataset and ethical note: All source employee records are simulated. This report makes no claims about a real employer or real employees. Do not use the model to rank, monitor, hire, promote, discipline or terminate individuals.
Page

