# Unit 5 - Tutorial Solutions
**Name:** Prakash Kumar | **Roll No:** ERP:RU-25-10985
*Fundamentals of Machine Learning and AI Ethics*

---

## Tutorial 13 - Learning paradigms and preprocessing a dirty dataset

### (a) Which type of learning?

| # | Problem | Paradigm | Reason |
|---|---------|----------|--------|
| 1 | Detect whether an email is spam or not | **Supervised** (classification) | Training emails come with labels (spam / not spam) |
| 2 | Group supermarket customers into segments by buying behaviour | **Unsupervised** (clustering) | No labels; the algorithm discovers structure |
| 3 | Predict the selling price of a house from area, location, age | **Supervised** (regression) | Labelled with known prices; predicts a number |
| 4 | Train a robot / game agent that learns by trial, reward and penalty | **Reinforcement learning** | Agent interacts with an environment and maximises cumulative reward |

*Remember:* Supervised = labelled data; Unsupervised = unlabelled data; Reinforcement = rewards from interaction.

### (b) Preprocessing steps for a dirty dataset

Example of dirty data:

| ID | Name | Age | Gender | Salary | City |
|----|------|-----|--------|--------|------|
| 1 | Ravi | 25 | M | 40000 | Bhopal |
| 2 | Priya | NaN | female | 52000 | bhopal |
| 2 | Priya | NaN | female | 52000 | bhopal |
| 3 | Amit | 230 | Male | -1 | Indore |

Steps:
1. **Inspect** the data (shape, types, `describe()`, missing counts).
2. **Remove duplicates** (the repeated ID 2 row).
3. **Handle missing values** - drop rows/columns or impute (mean/median for numeric, mode for categorical): Age NaN -> median age.
4. **Fix inconsistencies** - standardise text (`female`/`F` -> `Female`, `bhopal` -> `Bhopal`), correct data types and formats.
5. **Detect and treat outliers / invalid values** - Age 230 and Salary -1 are impossible; correct, cap or remove (IQR or z-score rule).
6. **Encode categorical variables** - label or one-hot encoding (Gender, City).
7. **Scale features** - Min-Max scaling or standardisation (see Practical 26).
8. **Feature selection / engineering** - drop irrelevant columns (ID, Name), create useful features.
9. **Split** into training and test sets (e.g. 70/30 or 80/20) *before* fitting scalers to avoid data leakage.

---

## Tutorial 14 - Metrics from a confusion matrix

Given: **TP = 45, FP = 10, FN = 5, TN = 40** (total = 100)

| Metric | Formula | Calculation | Result |
|--------|---------|-------------|--------|
| Accuracy | (TP+TN)/Total | (45+40)/100 | **0.85 (85%)** |
| Precision | TP/(TP+FP) | 45/55 | **0.8182** |
| Recall (Sensitivity) | TP/(TP+FN) | 45/50 | **0.90** |
| F1-score | 2PR/(P+R) | 2 x 0.8182 x 0.90 / (0.8182 + 0.90) | **0.857** |

Extra: Specificity = TN/(TN+FP) = 40/50 = 0.80.

**Interpretation:** precision answers "of the items predicted positive, how many really are?"; recall answers "of all real positives, how many did we find?"; F1 is their harmonic mean and is more reliable than accuracy on imbalanced data.
(Run `T14_classification_metrics.py TP FP FN TN` for other values.)

---

## Tutorial 15 - Ethical issue in facial recognition and a mitigation

**Ethical issue: algorithmic bias and unequal accuracy across demographic groups.**
Facial-recognition systems trained mostly on images of lighter-skinned, male faces make more errors on women and on people with darker skin (shown in audits such as the 2018 *Gender Shades* study). In use by police, banks or airports, such errors cause wrongful identification, unfair denial of services and loss of trust. (A related issue is privacy and mass surveillance without consent.)

**Mitigation strategy:** build **diverse, balanced and well-documented training datasets** and **audit the model for accuracy by demographic group** (skin tone, gender, age) before and after deployment, retraining or re-weighting until error-rate gaps are acceptably small.
Supporting measures: human review of high-stakes matches, informed consent and clear data-retention limits, and transparent reporting of performance per group.
