

\# ML Model Performance Comparison



\## Original Model — Three Features



\- files\_changed

\- lines\_changed

\- deps\_updated



\## Improved Model — Five Features



\- files\_changed

\- lines\_changed

\- deps\_updated

\- test\_duration\_trend

\- author\_recent\_commits



\## Before and After Comparison



| Metric | Original Model | Improved Model |

|---|---:|---:|

| Precision | 0.673 | 0.750 |

| Recall | 0.578 | 0.706 |

| False Alarm Rate | 0.209 | 0.195 |



\## Model Comparison



| Metric | Logistic Regression | Random Forest |

|---|---:|---:|

| Precision | 0.750 | 0.655 |

| Recall | 0.706 | 0.529 |

| False Alarm Rate | 0.195 | 0.232 |



\## Selected Model



Logistic Regression was selected because it achieved

higher precision and recall and a lower false alarm rate

than Random Forest.



\## Conclusion



The improved model uses two additional features:

test\_duration\_trend and author\_recent\_commits.



Compared with the original three-feature model, the

improved model achieved better precision and recall

while reducing the false alarm rate.



The improved Logistic Regression model was saved

successfully as ml/model.joblib.



