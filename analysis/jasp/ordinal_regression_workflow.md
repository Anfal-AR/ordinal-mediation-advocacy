# Ordinal Logistic Regression Workflow in JASP

## Overview

This document provides step-by-step instructions for replicating the ordinal logistic regression analysis examining predictors of AI endorsement intentions among K-12 educators.

**Software:** JASP 0.19.3 (or later)  
**Module:** Regression → Ordinal Regression  
**Outcome:** `will_recommend` (3-level ordinal)

---

## Prerequisites

### Data Preparation

Before importing into JASP, ensure your dataset includes:

| Variable | Type | Coding |
|----------|------|--------|
| `will_recommend` | Ordinal | 1=No, 2=Uncertain, 3=Yes |
| `ai_use` | Nominal | 0=Non-user, 1=User |
| `student_effect` | Nominal | 0=No effect, 1=Positive effect |
| `teacher_effect` | Ordinal | 1=Negative, 2=Neutral, 3=Positive |
| `ai_efficiency` | Ordinal | -1=AI worse, 0=Equal, 1=AI better |
| `barrier_count` | Nominal | 0, 1, 2, 3, 4 (treat as factor) |
| `gender` | Nominal | 0=Female, 1=Male |
| `subject_area` | Nominal | 0=Non-scientific, 1=Scientific |
| `sector` | Nominal | 0=Private, 1=Public |
| `sqrt_experience` | Scale | Continuous (transformed) |

### Variable Type Settings in JASP

1. Open your data file in JASP
2. Click on each variable name in the data view
3. Set variable types:
   - **Scale:** `sqrt_experience`
   - **Ordinal:** `will_recommend`, `teacher_effect`, `ai_efficiency`
   - **Nominal:** All others

---

## Analysis 1: Bivariate Associations

### Chi-Square Tests (Categorical Predictors)

**Navigation:** Frequencies → Contingency Tables

**Setup:**
1. **Rows:** `will_recommend`
2. **Columns:** One predictor at a time:
   - `ai_use`
   - `student_effect`
   - `gender`
   - `subject_area`
   - `sector`
   - Each barrier variable

**Statistics to Request:**
- [x] χ² (Chi-square)
- [x] Cramer's V

**Expected Results:**

| Predictor | χ² | df | p | Cramer's V |
|-----------|:--:|:--:|:-:|:----------:|
| `ai_use` | 75.43 | 2 | <.001 | .632 |
| `student_effect` | 79.21 | 2 | <.001 | .647 |
| `teacher_effect` | 45.21 | 4 | <.001 | .489 |
| `ai_efficiency` | 16.69 | 4 | <.001 | .297 |

### ANOVA (Continuous Predictors)

**Navigation:** ANOVA → ANOVA

**Setup:**
1. **Dependent Variable:** `sqrt_experience`
2. **Fixed Factors:** `will_recommend`

**Statistics to Request:**
- [x] ω² (omega-squared)

**Expected Result:** F(2, 186) = 0.01, p = .996, ω² = .006

---

## Analysis 2: Ordinal Logistic Regression

### Model Building Strategy

Build four nested models to assess incremental contributions:

| Model | Predictors |
|:-----:|------------|
| 1 | Demographics only |
| 2 | + AI use, barrier count |
| 3 | + Perceptions |
| 4 | Full model (all predictors) |

### Setting Up the Analysis

**Navigation:** Regression → Ordinal Regression

#### Step 1: Basic Setup

1. **Dependent Variable:** `will_recommend`
2. **Method:** Forward entry for nested comparison

#### Step 2: Model 1 (Demographics)

**Covariates (Factors):**
- `gender`
- `subject_area`
- `sector`

**Covariates (Scale):**
- `sqrt_experience`

**Options:**
- [x] Odds ratios
- [x] Confidence intervals (95%)
- [x] Model fit statistics

#### Step 3: Model 2 (+ Constraints)

Add to existing:
- `ai_use` (Factor)
- `barrier_count` (Factor, treat as categorical)

#### Step 4: Model 3 (+ Perceptions)

Add to existing:
- `student_effect` (Factor)
- `teacher_effect` (Factor)
- `ai_efficiency` (Factor)

#### Step 5: Full Model Specification

**All Variables:**

| Role | Variables |
|------|-----------|
| Outcome | `will_recommend` |
| Factors | `ai_use`, `student_effect`, `teacher_effect`, `barrier_count`, `ai_efficiency`, `gender`, `subject_area`, `sector` |
| Covariates | `sqrt_experience` |

---

## JASP Settings for Ordinal Regression

### Model Options

```
Link function: Logit (proportional odds)
```

### Statistics

Check the following:
- [x] Coefficients
- [x] Odds ratios  
- [x] Standard errors
- [x] Confidence intervals (95%)
- [x] Wald test statistics
- [x] Model fit (Deviance, AIC, BIC)
- [x] Pseudo R² (McFadden, Nagelkerke)
- [x] Likelihood ratio test

### Assumption Checks

- [x] Test of parallel lines (Brant test)

---

## Interpreting Output

### Threshold Parameters

JASP reports threshold (intercept) parameters:
- **Threshold 1:** Separates "No" from "Uncertain + Yes"
- **Threshold 2:** Separates "No + Uncertain" from "Yes"

**Example from paper:**
```
Threshold 1: β = 1.597, SE = 0.690, z = 2.313, p = .021
Threshold 2: β = 2.625, SE = 0.733, z = 3.581, p < .001
```

### Predictor Coefficients

**Important:** JASP coding convention may invert signs. Check that:
- Positive perceptions → Higher endorsement (lower category values in JASP)
- Convert odds ratios if needed: OR_interpretable = 1/OR_jasp

**Key Results (from Table 2):**

| Predictor | β | SE | z | p | OR |
|-----------|:-:|:--:|:-:|:-:|:--:|
| `student_effect` (yes vs no) | -2.249 | 0.746 | -3.014 | .003 | 0.105 |
| `teacher_effect` (pos vs neg) | -2.904 | 1.121 | -2.589 | .010 | 0.055 |
| `ai_efficiency` (more vs less) | -1.677 | 0.723 | -2.322 | .020 | 0.187 |
| `ai_use` (yes vs no) | -0.749 | 0.790 | -0.947 | .343 | 0.47 |

**Interpretable Odds Ratios:**
- Student effects: 1/0.105 = **9.52× higher odds**
- Work effects: 1/0.055 = **18.18× higher odds**
- Efficiency: 1/0.187 = **5.35× higher odds**

### Model Fit Statistics

| Metric | Value | Interpretation |
|--------|:-----:|----------------|
| McFadden R² | 0.578 | Excellent (>.20) |
| Nagelkerke R² | 0.789 | Strong (>.50) |
| LR χ²(10) | 95.57 | p < .001 |
| Deviance | Good fit | p = 1.000 |

### Proportional Odds Assumption

**Brant Test Results:**
```
χ²(10) = 14.22, p = .163
```

**Interpretation:** Non-significant p-value indicates the proportional odds assumption is met. Predictor effects can be interpreted as constant across thresholds.

---

## Model Comparison

### Likelihood Ratio Tests

Compare nested models:

| Comparison | Δχ² | Δdf | p |
|------------|:---:|:---:|:-:|
| Model 2 vs Model 1 | — | — | — |
| Model 3 vs Model 2 | — | — | — |
| Model 4 vs Null | 95.57 | 10 | <.001 |

### Information Criteria

| Model | AIC | BIC |
|-------|:---:|:---:|
| Null | 231.3 | 237.8 |
| Full | 155.7 | 194.6 |

**Interpretation:** Lower AIC/BIC indicates better fit; full model substantially improves over null.

---

## Generating Predicted Probabilities

JASP may not directly output predicted probabilities. Use this approach:

### Manual Calculation

For proportional odds model:

```
P(Y ≤ j) = 1 / (1 + exp(-(αⱼ - Xβ)))
P(Y = j) = P(Y ≤ j) - P(Y ≤ j-1)
```

### Example: "Most Favorable" Profile

Profile: AI user, positive student effect, positive work effect, AI more efficient, 0 barriers

```
Linear predictor = β₁(1) + β₂(1) + β₃(1) + β₄(1) + β₅(0) + ...
                 = -0.749 + (-2.249) + (-2.904) + (-1.677) + ...

P(Would Not Recommend) ≈ 0.14 (14%)
P(Uncertain) ≈ 0.08 (8%)
P(Would Recommend) ≈ 0.78 (78%)
```

---

## Exporting Results

### For Tables

1. Right-click on output tables
2. Select "Copy" → "LaTeX" or "HTML"
3. Paste into document/manuscript

### For APA Format

1. Use JASP's built-in APA export
2. Results → Export → APA format

---

## Troubleshooting

### Common Issues

**Issue:** Convergence failure  
**Solution:** Check for separation; consider collapsing sparse categories

**Issue:** Very large standard errors  
**Solution:** Indicates perfect/quasi-separation; n=2 for 4 barriers caused instability in paper

**Issue:** Proportional odds violation  
**Solution:** Consider partial proportional odds model or variable transformation

---

## References

McCullagh, P. (1980). Regression models for ordinal data. *Journal of the Royal Statistical Society, Series B*, 42(2), 109–142.

Williams, R. (2016). Understanding and interpreting generalized ordered logit models. *Journal of Mathematical Sociology*, 40(1), 7–20.
