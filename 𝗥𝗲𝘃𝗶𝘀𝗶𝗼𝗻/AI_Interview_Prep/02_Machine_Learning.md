# Machine Learning

**1. Supervised vs unsupervised vs reinforcement?**
Supervised: labeled data (churn prediction, fraud). Unsupervised: no labels, find structure (customer segmentation with KMeans). RL: agent learns via rewards.

**2. Overfitting vs underfitting? How to fix?**
Overfitting: great on train, poor on test (high variance). Underfitting: poor on both (high bias). Fix overfitting: more data, regularization (L1/L2), dropout, early stopping, simpler model, cross-validation. Fix underfitting: more complex model, better features, train longer.

**3. Bias-variance tradeoff?**
Bias = error from wrong/too simple assumptions. Variance = sensitivity to training data noise. Increasing model complexity lowers bias but raises variance. Goal: balance.

**4. Cross-validation?**
Split data into k folds, train on k-1, validate on 1, rotate, average score. Gives a more reliable estimate than a single split. Use stratified k-fold for imbalanced classes.

**5. Why train/validation/test split?**
Train to learn, validation to tune hyperparameters, test for final unbiased evaluation. Never tune on test.

**6. Data leakage?**
When info from outside training (e.g. test data or future data) leaks into training, giving unrealistically good results. Example: scaling before splitting. Fix: split first, fit scaler on train only (use Pipeline).

**7. Precision, recall, F1, accuracy: when to use what?**
Precision = TP/(TP+FP). Recall = TP/(TP+FN). F1 = harmonic mean. For imbalanced data like fraud detection, accuracy is misleading, so use recall/precision/F1/PR-AUC. Fraud: high recall matters. Spam: high precision matters.

**8. ROC-AUC?**
Plots TPR vs FPR at all thresholds. AUC = probability model ranks a random positive above a random negative. 0.5 = random, 1 = perfect.

**9. How do you handle imbalanced data?**
Class weights, SMOTE/oversampling, undersampling, threshold tuning, and the right metrics (F1, PR-AUC). (Credit Card Fraud project.)

**10. Encoding techniques?**
Label (ordinal), One-hot (nominal, low cardinality), Target/frequency encoding (high cardinality).

**11. Normalization vs standardization?**
Normalization (MinMax): scales to 0-1. Standardization: mean 0, std 1. Needed for distance-based models (KNN, SVM) and gradient-based models (NNs). Not needed for tree models.

**12. Handle missing values?**
Drop (if few), mean/median/mode imputation, KNN/model-based imputation, or add "missing" indicator flag.

**13. Random Forest vs Decision Tree vs Gradient Boosting?**
DT: single tree, overfits easily. RF: many trees on bootstrapped data, averaged (bagging), reduces variance. Gradient boosting (XGBoost): trees built sequentially, each fixing previous errors, reduces bias.

**14. L1 vs L2 regularization?**
L1 (Lasso) adds |w|, can make weights zero (feature selection). L2 (Ridge) adds w^2, shrinks weights smoothly.

**15. Hyperparameter tuning?**
GridSearchCV (exhaustive), RandomizedSearchCV (faster), Bayesian/Optuna (smart). Always with cross-validation.

**16. Feature selection / importance?**
Correlation, tree feature importance, L1, permutation importance. Removes noise, reduces overfitting.

**17. KMeans and how to choose K?**
Clusters points around k centroids. Elbow method (inertia) and silhouette score. (Retail Customer Segmentation project.)

**18. Linear vs Logistic Regression?**
Linear predicts continuous value. Logistic predicts probability via sigmoid, used for classification.
