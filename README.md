🎓 Career Choice and Employability Prediction using Machine Learning
📌 Project Overview

Choosing a university career is one of the most important decisions in a student’s life and has a direct impact on future employability.
This project applies Machine Learning techniques to analyze educational data and build predictive models that support academic and professional decision-making.

The project is divided into two main objectives:

Career-related analysis based on academic performance and student profiles.

Prediction of employability after graduation using supervised learning models.

The goal is not to replace human decision-making, but to provide a data-driven support tool.

🎯 Objectives

Build a classification model to predict student employability after graduation.

Apply data preprocessing and feature engineering techniques.

Train and evaluate different machine learning models.

Optimize model performance using cross-validation and hyperparameter tuning.

Interpret results and discuss ethical considerations and limitations.

📊 Dataset

The main dataset used in this project is:

Placement_Data_Full_Class.csv

It contains academic and demographic information about students, such as:

Gender

Secondary and higher secondary grades

Degree percentage

Specialisation

Work experience

Placement status (target variable)

⚠️ The salary column was removed from the feature set to avoid data leakage, since salary information is only available for placed students.

🧹 Data Preparation

The following preprocessing steps were applied:

Separation of numerical and categorical features.

Scaling of numerical variables using StandardScaler.

Encoding of categorical variables using OneHotEncoder.

Use of ColumnTransformer to apply transformations efficiently.

Train-test split with stratification to preserve class distribution.

🧠 Machine Learning Models

The main model implemented in this project is:

Gradient Boosting Classifier

Reasons for selection:

Handles non-linear relationships effectively.

Works well with mixed feature types.

Provides strong performance on structured tabular data.

A baseline model was trained first, followed by model optimization using GridSearchCV.

📈 Model Evaluation

The model was evaluated using the following metrics:

Accuracy

Precision, Recall and F1-score

Confusion Matrix

ROC-AUC score (main evaluation metric)

ROC-AUC was selected because it provides a robust measure of the model’s ability to distinguish between placed and non-placed students, even in the presence of class imbalance.

🔧 Hyperparameter Tuning

Hyperparameter optimization was performed using GridSearchCV with 5-fold cross-validation.

Tuned parameters included:

Number of estimators

Learning rate

Maximum depth of the trees

This process resulted in an improvement in the ROC-AUC score compared to the baseline model.

📌 Key Findings

Academic performance variables (such as degree percentage) have a strong influence on employability.

Work experience significantly increases the probability of being placed.

Ensemble models outperform simpler baseline models in this task.

⚖️ Ethical Considerations

The model may reflect existing social and educational biases present in the data.

Predictions should not be used as final decisions, but as support tools.

Sensitive attributes must be handled carefully to avoid discrimination.

🚧 Challenges and Limitations

Limited dataset size.

Potential bias in historical placement data.

Results may not generalize to all institutions or countries.

🔮 Future Work

Possible improvements include:

Incorporating additional datasets related to career choice.

Extending the model to salary prediction.

Developing a recommendation system for academic pathways.

Applying explainability techniques such as SHAP values.

🗂️ Repository Structure
career-education-ml/
│
├── data/
│   └── Placement_Data_Full_Class.csv
│
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 04_model_employability.ipynb
│
├── src/
│   ├── data_cleaning.py
│   ├── features.py
│   ├── models.py
│
├── slides/
├── README.md

👤 Author
Deysi Galvez M.