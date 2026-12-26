"""Week 4 HR Predictive Analytics: exploratory employee attrition classification.

Input: hr_employee_data_cleaned.csv (place in the same folder as this script).
Outputs: fitted pipeline, evaluation metrics, anonymised holdout predictions and figures.

This is an educational demonstration on a small synthetic dataset. It must not be
used for employment decisions or real-world employee risk scoring.
"""
from __future__ import annotations

import json
import warnings
from pathlib import Path
from typing import Any

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    balanced_accuracy_score,
    ConfusionMatrixDisplay,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

warnings.filterwarnings("ignore", category=FutureWarning)
ROOT = Path(__file__).resolve().parent
INPUT_PATH = ROOT / "hr_employee_data_cleaned.csv"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(exist_ok=True)
RANDOM_STATE = 42

CATEGORICAL_FEATURES = ["Department", "Job_Role", "Location"]
NUMERIC_FEATURES = ["Annual_Salary_INR", "Performance_Rating", "Training_Hours", "Absence_Days"]
FEATURES = CATEGORICAL_FEATURES + NUMERIC_FEATURES
TARGET = "Attrition"


def load_and_prepare(path: Path) -> tuple[pd.DataFrame, pd.Series, pd.DataFrame]:
    if not path.exists():
        raise FileNotFoundError(
            f"Input file not found: {path}. Place hr_employee_data_cleaned.csv beside this script."
        )
    raw = pd.read_csv(path)
    required = set(FEATURES + ["Employment_Status"])
    missing = required.difference(raw.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")

    # 'On Leave' is not treated as retained or resigned because the dataset does
    # not tell us whether those employees later returned or left.
    usable = raw.loc[raw["Employment_Status"].isin(["Active", "Resigned"])].copy()
    usable[TARGET] = (usable["Employment_Status"] == "Resigned").astype(int)
    if usable[TARGET].nunique() != 2 or usable[TARGET].sum() < 10:
        raise ValueError("Not enough examples in both target classes to run this demonstration.")

    # Never include personal identifiers or the target-defining status as predictors.
    # Age and Gender are excluded to reduce sensitive-attribute exposure.
    X = usable[FEATURES].copy()
    y = usable[TARGET].copy()
    metadata = usable[["Employment_Status"]].copy()
    return X, y, metadata


def build_preprocessor() -> ColumnTransformer:
    categorical = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
    numeric = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scale", StandardScaler()),
        ]
    )
    return ColumnTransformer(
        transformers=[
            ("categorical", categorical, CATEGORICAL_FEATURES),
            ("numeric", numeric, NUMERIC_FEATURES),
        ],
        remainder="drop",
    )


def calculate_metrics(y_true: pd.Series, probabilities: np.ndarray, threshold: float = 0.5) -> dict[str, Any]:
    predictions = (probabilities >= threshold).astype(int)
    return {
        "threshold": threshold,
        "accuracy": float(accuracy_score(y_true, predictions)),
        "balanced_accuracy": float(balanced_accuracy_score(y_true, predictions)),
        "precision_resigned": float(precision_score(y_true, predictions, zero_division=0)),
        "recall_resigned": float(recall_score(y_true, predictions, zero_division=0)),
        "f1_resigned": float(f1_score(y_true, predictions, zero_division=0)),
        "roc_auc": float(roc_auc_score(y_true, probabilities)),
        "average_precision_pr_auc": float(average_precision_score(y_true, probabilities)),
        "confusion_matrix_tn_fp_fn_tp": confusion_matrix(y_true, predictions, labels=[0, 1]).ravel().tolist(),
    }


def save_figures(y_train: pd.Series, y_test: pd.Series, probas: dict[str, np.ndarray], metrics: dict[str, dict[str, Any]]) -> None:
    # 1. Outcome balance.
    counts = pd.Series({"Active": int((y_train == 0).sum() + (y_test == 0).sum()),
                        "Resigned": int((y_train == 1).sum() + (y_test == 1).sum())})
    fig, ax = plt.subplots(figsize=(7, 4.3))
    bars = ax.bar(counts.index, counts.values)
    ax.set_title("Analytical sample: employment outcomes")
    ax.set_ylabel("Employees")
    ax.bar_label(bars, padding=3)
    ax.text(0.98, 0.92, f"Resigned: {counts['Resigned'] / counts.sum():.1%}",
            transform=ax.transAxes, ha="right", va="top", fontsize=9)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "01_attrition_class_balance.png", dpi=180)
    plt.close(fig)

    # 2. ROC curves.
    fig, ax = plt.subplots(figsize=(6.8, 5.0))
    for name, scores in probas.items():
        fpr, tpr, _ = roc_curve(y_test, scores)
        ax.plot(fpr, tpr, linewidth=2, label=f"{name} (AUC={metrics[name]['roc_auc']:.3f})")
    ax.plot([0, 1], [0, 1], linestyle="--", linewidth=1.3, label="No-skill reference (AUC=0.500)")
    ax.set(xlim=(0, 1), ylim=(0, 1.02), xlabel="False positive rate", ylabel="True positive rate",
           title="Holdout ROC curves")
    ax.legend(loc="lower right", fontsize=8)
    ax.grid(alpha=0.2)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "02_roc_curves.png", dpi=180)
    plt.close(fig)

    # 3. Confusion matrix for the main logistic regression model at threshold 0.50.
    lr_pred = (probas["Logistic regression"] >= 0.5).astype(int)
    fig, ax = plt.subplots(figsize=(5.8, 4.8))
    ConfusionMatrixDisplay(confusion_matrix(y_test, lr_pred, labels=[0, 1]),
                           display_labels=["Active", "Resigned"]).plot(
        ax=ax, cmap="Blues", colorbar=False, values_format="d"
    )
    ax.set_title("Logistic regression: holdout confusion matrix")
    ax.set_xlabel("Predicted outcome")
    ax.set_ylabel("Actual outcome")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "03_logistic_confusion_matrix.png", dpi=180)
    plt.close(fig)

    # 4. Precision-recall curve for logistic regression.
    precision, recall, _ = precision_recall_curve(y_test, probas["Logistic regression"])
    prevalence = float(y_test.mean())
    fig, ax = plt.subplots(figsize=(6.8, 5.0))
    ax.plot(recall, precision, linewidth=2, label=f"Logistic regression (AP={metrics['Logistic regression']['average_precision_pr_auc']:.3f})")
    ax.axhline(prevalence, linestyle="--", linewidth=1.3, label=f"Positive-class prevalence ({prevalence:.3f})")
    ax.set(xlim=(0, 1), ylim=(0, 1.02), xlabel="Recall", ylabel="Precision",
           title="Holdout precision-recall curve")
    ax.legend(loc="upper right", fontsize=8)
    ax.grid(alpha=0.2)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "04_precision_recall_curve.png", dpi=180)
    plt.close(fig)

    # 5. Cross-validation AUC benchmark.
    cv_summary_path = ROOT / "week4_model_metrics.csv"
    if cv_summary_path.exists():
        cvdf = pd.read_csv(cv_summary_path)
        cvdf = cvdf[cvdf["metric"] == "CV_ROC_AUC"].copy()
        fig, ax = plt.subplots(figsize=(7.3, 4.5))
        bars = ax.bar(cvdf["model"], cvdf["mean"], yerr=cvdf["std"], capsize=5)
        ax.axhline(0.5, color="gray", linestyle="--", linewidth=1.2, label="No-skill reference (0.50)")
        ax.set_ylim(0, 1)
        ax.set_ylabel("Mean 5-fold ROC-AUC")
        ax.set_title("Training-set cross-validation benchmark")
        ax.tick_params(axis="x", rotation=12)
        ax.bar_label(bars, fmt="%.3f", padding=3, fontsize=8)
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(FIG_DIR / "05_cross_validation_comparison.png", dpi=180)
        plt.close(fig)


def main() -> None:
    X, y, metadata = load_and_prepare(INPUT_PATH)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=RANDOM_STATE, stratify=y
    )
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    preprocessor = build_preprocessor()

    logistic_pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", LogisticRegression(
                max_iter=3000, class_weight="balanced", solver="liblinear", random_state=RANDOM_STATE
            )),
        ]
    )
    search = GridSearchCV(
        logistic_pipeline,
        param_grid={"classifier__C": [0.01, 0.1, 1.0, 10.0]},
        scoring="roc_auc",
        cv=cv,
        n_jobs=-1,
        refit=True,
    )
    search.fit(X_train, y_train)
    logistic_model = search.best_estimator_

    tree_model = Pipeline(
        steps=[
            ("preprocessor", build_preprocessor()),
            ("classifier", DecisionTreeClassifier(
                max_depth=3, min_samples_leaf=5, class_weight="balanced", random_state=RANDOM_STATE
            )),
        ]
    )
    dummy_model = Pipeline(
        steps=[("preprocessor", build_preprocessor()), ("classifier", DummyClassifier(strategy="most_frequent"))]
    )

    models = {
        "Logistic regression": logistic_model,
        "Decision tree": tree_model,
        "Majority-class baseline": dummy_model,
    }
    holdout_probabilities: dict[str, np.ndarray] = {}
    results: dict[str, dict[str, Any]] = {}
    cv_rows = []

    for name, model in models.items():
        if name != "Logistic regression":
            model.fit(X_train, y_train)
        probabilities = model.predict_proba(X_test)[:, 1]
        holdout_probabilities[name] = probabilities
        results[name] = calculate_metrics(y_test, probabilities)
        if name == "Majority-class baseline":
            # Constant probability 0 for the all-negative majority-class rule.
            results[name]["note"] = "All observations predicted Active; accuracy is inflated by class imbalance."
        cv_scores = cross_val_score(model, X_train, y_train, cv=cv, scoring="roc_auc", n_jobs=-1)
        cv_rows.append({"model": name, "metric": "CV_ROC_AUC", "mean": float(cv_scores.mean()), "std": float(cv_scores.std())})

    # Grid-search results for logistic regression, including tested regularisation values.
    for params, mean_score, std_score in zip(
        search.cv_results_["params"], search.cv_results_["mean_test_score"], search.cv_results_["std_test_score"]
    ):
        cv_rows.append({"model": f"Logistic regression C={params['classifier__C']}",
                        "metric": "GRIDSEARCH_CV_ROC_AUC", "mean": float(mean_score), "std": float(std_score)})

    # Save model artifact: selected logistic-regression pipeline + metadata.
    model_bundle = {
        "model": logistic_model,
        "features": FEATURES,
        "target": "Attrition = 1 when Employment_Status is Resigned; 0 when Active",
        "threshold": 0.5,
        "best_parameters": search.best_params_,
        "training_cv_roc_auc": float(search.best_score_),
        "random_state": RANDOM_STATE,
        "scikit_learn_version": sklearn.__version__,
        "warning": "Educational model trained on synthetic records; not for employment decisions.",
    }
    joblib.dump(model_bundle, ROOT / "week4_attrition_model.joblib")

    # Anonymous holdout predictions: no names, IDs or email addresses.
    preds = (holdout_probabilities["Logistic regression"] >= 0.5).astype(int)
    pred_df = pd.DataFrame({
        "Test_Record": [f"TEST_{i:03d}" for i in range(1, len(y_test) + 1)],
        "Actual_Attrition": y_test.to_numpy(),
        "Predicted_Probability_Resigned": holdout_probabilities["Logistic regression"],
        "Predicted_Attrition_at_0_50": preds,
    })
    pred_df.to_csv(ROOT / "week4_test_predictions.csv", index=False)

    cv_df = pd.DataFrame(cv_rows)
    cv_df.to_csv(ROOT / "week4_model_metrics.csv", index=False)

    report_summary = {
        "dataset": {
            "source": "Week 1 cleaned simulated HR dataset",
            "total_cleaned_records": int(len(pd.read_csv(INPUT_PATH))),
            "excluded_on_leave": int((pd.read_csv(INPUT_PATH)["Employment_Status"] == "On Leave").sum()),
            "analytical_records": int(len(y)),
            "active": int((y == 0).sum()),
            "resigned": int((y == 1).sum()),
            "resignation_prevalence": float(y.mean()),
            "train_records": int(len(y_train)),
            "test_records": int(len(y_test)),
            "test_active": int((y_test == 0).sum()),
            "test_resigned": int((y_test == 1).sum()),
        },
        "features": FEATURES,
        "excluded_from_features": ["Employee_ID", "Employee_Name", "Email", "Employment_Status", "Age", "Gender", "Hire_Date"],
        "split": {"test_size": 0.25, "random_state": RANDOM_STATE, "stratified": True},
        "logistic_grid_search": {"best_parameters": search.best_params_, "best_training_cv_roc_auc": float(search.best_score_)},
        "holdout_metrics": results,
        "interpretation": (
            "Results are unstable and do not establish reliable predictive value. The logistic model's single holdout "
            "ROC-AUC is above 0.50, but its training cross-validation ROC-AUC is below the no-skill reference. "
            "The holdout contains only eight resigned cases. Do not deploy or use for employee-level decisions."
        ),
        "software": {"python": "3.x", "scikit_learn": sklearn.__version__, "pandas": pd.__version__},
    }
    with open(ROOT / "week4_model_evaluation.json", "w", encoding="utf-8") as f:
        json.dump(report_summary, f, indent=2)

    save_figures(y_train, y_test, holdout_probabilities, results)

    print(json.dumps({"dataset": report_summary["dataset"],
                      "best_logistic_parameters": search.best_params_,
                      "holdout_metrics": results,
                      "training_cv": [r for r in cv_rows if r["metric"] == "CV_ROC_AUC"]}, indent=2))


if __name__ == "__main__":
    main()