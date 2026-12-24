# Machine Learning

**1. What's the difference between supervised, unsupervised and reinforcement learning?**
"In supervised learning we train on labeled data, so the model learns from known answers, like fraud detection. In unsupervised learning there are no labels, and the model finds patterns on its own, like customer segmentation. In reinforcement learning, an agent learns by trying actions and getting rewards or penalties."

**2. What are overfitting and underfitting, and how do you fix them?**
"Overfitting is when the model does very well on training data but poorly on new data, because it has basically memorised the noise. I'd fix it with more data, regularization, early stopping or a simpler model. Underfitting is when it does poorly even on training data. There I'd use a stronger model or better features, or train longer."

**3. Explain the bias-variance tradeoff.**
"Bias is the error we get when the model is too simple to capture the pattern. Variance is how much the model changes when the training data changes. As we make a model more complex, bias usually goes down and variance goes up. So the goal is to find the balance where error on unseen data is lowest."

**4. What is cross-validation?**
"Instead of relying on one train-test split, we divide the data into k parts. We train on k minus one parts, validate on the remaining one, and repeat until every part has been used once. Then we average the scores. It gives a much more reliable estimate. For imbalanced data I'd use stratified k-fold."

**5. Why do we need train, validation and test sets?**
"The training set is for learning, the validation set is for tuning, and the test set is for one final, fair check. If we tune on the test set, the score looks better than it really is."

**6. What is data leakage?**
"It's when the model gets information during training that it won't have in real life, so the results look unrealistically good. A common example is fitting a scaler on the full dataset before splitting. To avoid it, I split first and fit everything only on the training data, usually with a Pipeline."

**7. When would you use accuracy, precision, recall or F1?**
"Accuracy is fine when classes are balanced. Precision tells me how many of the predicted positives were correct, and recall tells me how many of the actual positives I caught. In fraud detection, missing a fraud is costly, so recall matters a lot. In spam filtering, I don't want real emails marked as spam, so precision matters. F1 balances the two."

**8. What is ROC-AUC?**
"The ROC curve plots the true positive rate against the false positive rate at different thresholds. AUC tells us how well the model ranks positives above negatives. 0.5 is random and 1 is perfect. For very imbalanced data, I'd also look at the precision-recall curve."

**9. How do you handle imbalanced data?**
"First, I stop relying on accuracy. Then I try class weights, oversampling like SMOTE, or undersampling, and I adjust the decision threshold. I apply SMOTE only to training data, otherwise it causes leakage."

**10. How do you encode categorical variables?**
"If the categories have an order, I use ordinal encoding. If they don't and there are only a few, I use one-hot encoding. If there are too many, I'd consider target or frequency encoding."

**11. Normalization vs standardization?**
"Normalization usually scales values between 0 and 1. Standardization makes the mean 0 and standard deviation 1. It matters for models like KNN, SVM and neural networks. Tree-based models generally don't need it."

**12. How do you handle missing values?**
"First I try to understand why they're missing. If there are very few, I may drop them. Otherwise I fill them with the median or mode, or use KNN imputation. Sometimes I also add a flag, because the fact that a value is missing can itself be useful."

**13. Decision Tree vs Random Forest vs Gradient Boosting?**
"A decision tree is easy to understand but overfits easily. A random forest trains many trees on random samples and combines them, which mainly reduces variance. Gradient boosting builds trees one after another, each correcting earlier errors. It's very powerful but needs more careful tuning."

**14. L1 vs L2 regularization?**
"Both penalise large weights. L1 can push some weights to exactly zero, so it also works as feature selection. L2 shrinks all weights smoothly without usually making them zero."

**15. How do you tune hyperparameters?**
"Grid search tries every combination, so it's thorough but slow. Random search is faster and often good enough. Tools like Optuna search more intelligently. In all cases I use cross-validation."

**16. How do you select features?**
"I look at correlation, model-based importance, L1 and permutation importance. Removing useless features makes the model simpler and can reduce overfitting."

**17. How does K-Means work, and how do you choose K?**
"It picks K centres, assigns each point to the nearest one, moves the centres to the average and repeats. To choose K, I use the elbow method and silhouette score, and I check whether the clusters make business sense."

**18. Linear vs logistic regression?**
"Linear regression predicts a continuous value, like a price. Logistic regression is used for classification. It passes a linear output through a sigmoid to get a probability."

**19. What is a confusion matrix? (new)**
"It's a table of true positives, false positives, true negatives and false negatives. It shows exactly what kind of mistakes the model is making."

**20. Bagging vs boosting? (new)**
"Bagging trains models independently on random samples and combines them. Boosting trains them one after another, with each one focusing on earlier mistakes."

**21. What would you do if your model works in testing but fails in production? (new)**
"I'd compare the production data with the training data to check for drift. I'd also check that preprocessing is identical in both places and look for leakage in my original evaluation."
