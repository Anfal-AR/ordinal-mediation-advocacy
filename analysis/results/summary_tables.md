# Summary Tables

## Overview

This document contains all statistical tables from the paper "Analyzing the Gap Between AI Adoption and Advocacy: An Ordinal Regression and Mediation Analysis Among K-12 Educators."

---

## Table 1: Bivariate Associations Between Predictors and AI Endorsement Intentions

| Variable | χ² | df | p | Cramer's V | Effect Size |
|----------|:--:|:--:|:-:|:----------:|:-----------:|
| **Adoption & Usage** |||||
| Current AI use | 75.43 | 2 | <.001 | .632 | Large |
| Frequency of use | 40.72 | 8 | <.001 | .464 | Large |
| **Perceptions** |||||
| Perceived student effects | 79.21 | 2 | <.001 | .647 | Large |
| Teacher work effects | 45.21 | 4 | <.001 | .489 | Large |
| Efficiency comparisons | 16.69 | 4 | <.001 | .297 | Large |
| **Barriers** |||||
| Any barrier present | 6.75 | 4 | .009 | .189 | Moderate |
| Total barrier count | 8.74 | 8 | .029 | .215 | Moderate |
| Cost barriers | 1.05 | 2 | .593 | .074 | Negligible |
| Availability barriers | 4.93 | 2 | .085 | .161 | Small |
| Skill barriers | 2.41 | 2 | .299 | .113 | Small |
| Language barriers | 2.18 | 2 | .336 | .107 | Small |
| **Demographics** |||||
| Gender | 4.01 | 2 | .152 | .144 | Small |
| Subject area | 4.37 | 2 | .141 | .152 | Small |
| Educational sector | 3.85 | 2 | .147 | .130 | Small |
| Experience category | 11.61 | 6 | .063 | .178 | Moderate |

**Note.** N = 189. Effect size conventions: small (V = .10-.21), moderate (V = .21-.35), large (V > .35).

---

## Table 2: Ordinal Logistic Regression Predicting AI Endorsement Intentions

| Predictor | β | SE | z | p | OR | 95% CI |
|-----------|:-:|:--:|:-:|:-:|:--:|:------:|
| **Threshold Parameters** |||||||
| Intercept (Threshold 1) | 1.597 | 0.690 | 2.313 | .021 | 4.94 | [1.24, 9.95] |
| Intercept (Threshold 2) | 2.625 | 0.733 | 3.581 | <.001 | 13.81 | [3.19, 60.06] |
| **Predictors** |||||||
| AI use (yes vs. no) | -0.749 | 0.790 | -0.947 | .343 | 0.47 | [0.09, 2.44] |
| Perceived student effects (yes vs. no) | -2.249 | 0.746 | -3.014 | .003** | 0.105† | [0.02, 0.65] |
| **Teacher work effects** |||||||
| Neutral vs. negative | -1.329 | 0.712 | -1.865 | .062 | 0.265† | [0.07, 1.08] |
| Positive vs. negative | -2.904 | 1.121 | -2.589 | .010* | 0.055† | [0.01, 0.37] |
| **Barrier count** |||||||
| One vs. zero barriers | -1.328 | 0.607 | -2.187 | .029* | 0.265† | [0.08, 0.90] |
| Two vs. zero barriers | 0.383 | 0.880 | 0.435 | .664 | 1.467 | [0.18, 11.98] |
| Three vs. zero barriers | 3.471 | 1.669 | 2.080 | .038* | 32.17 | [1.00, 1034] |
| Four vs. zero barriers | -10.836 | 1627.57 | -0.007 | .995 | <0.001‡ | — |
| **Efficiency comparisons** |||||||
| Neutral vs. less efficient | -1.181 | 0.836 | -1.414 | .157 | 0.307† | [0.07, 1.44] |
| More efficient vs. less | -1.677 | 0.723 | -2.322 | .020* | 0.187† | [0.05, 0.77] |

**Note.** N = 189. Model fit: McFadden R² = .578, Nagelkerke R² = .789, χ²(10) = 95.57, p < .001. Outcome: will_recommend (1 = no, 2 = uncertain, 3 = yes). 

†OR inverted for interpretability: odds of higher endorsement levels.  
‡Estimate unstable due to separation (n = 2 for four barriers).  
\*p < .05. \*\*p < .01.

---

## Table 2a: Interpretable Odds Ratios (Inverted)

| Predictor | Inverted OR | Interpretation |
|-----------|:-----------:|----------------|
| Perceived student effects | **9.52×** | Educators perceiving positive student effects have 9.52 times higher odds of stronger endorsement |
| Teacher work effects (positive) | **18.18×** | Educators with positive work perceptions have 18.18 times higher odds of stronger endorsement |
| Efficiency comparisons (more efficient) | **5.35×** | Educators rating AI as more efficient have 5.35 times higher odds of stronger endorsement |
| One barrier (vs. zero) | **3.77×** | Educators with one barrier have 3.77 times higher odds of lower endorsement |

---

## Table 3: Mediation Analysis — Decomposition of Total Effects into Direct and Indirect Pathways

| Predictor | Total Effect | Indirect: Student | Indirect: Work | Indirect: Efficiency | Direct Effect |
|-----------|:------------:|:-----------------:|:--------------:|:--------------------:|:-------------:|
| **Primary Model** ||||||
| AI use | 0.87*** | 0.48** | 0.13** | 0.07† | 0.19 |
| | [0.57, 1.17] | [0.12, 0.92] | [0.04, 0.23] | [0.00, 0.17] | [-0.32, 0.71] |
| % of total | 100% | 55.1% | 14.4% | 8.3% | 22.3% |
| **Individual Barriers** ||||||
| Cost | 0.03 | -0.02 | 0.01 | 0.00 | 0.03 |
| | [-0.19, 0.24] | [-0.12, 0.05] | [-0.02, 0.05] | [-0.04, 0.05] | [-0.19, 0.25] |
| Availability | 0.22* | 0.16** | 0.07* | 0.06* | -0.07 |
| | [0.03, 0.38] | [0.07, 0.26] | [0.02, 0.15] | [0.01, 0.14] | [-0.26, 0.11] |
| Skill | 0.08 | 0.08† | 0.01 | 0.03 | -0.04 |
| | [-0.12, 0.26] | [0.00, 0.18] | [-0.03, 0.06] | [-0.02, 0.10] | [-0.24, 0.16] |
| Language | 0.30** | 0.04 | 0.09* | 0.05 | 0.12 |
| | [0.11, 0.49] | [-0.05, 0.15] | [0.02, 0.19] | [-0.01, 0.14] | [-0.08, 0.33] |
| **Simultaneous Model** ||||||
| AI use | 0.86*** | 0.48** | 0.11* | 0.06† | 0.22 |
| | [0.55, 1.18] | [0.10, 0.93] | [0.03, 0.21] | [0.00, 0.14] | [-0.30, 0.74] |
| Language | 0.21* | -0.01 | 0.08* | 0.04 | 0.11 |
| | [0.08, 0.37] | [-0.12, 0.09] | [0.02, 0.17] | [-0.01, 0.12] | [-0.10, 0.32] |

**Note.** N = 189. Values are unstandardized B coefficients with 95% bias-corrected bootstrap confidence intervals (5,000 resamples). All models control for gender, subject area, sector, and teaching experience.

†p < .10. \*p < .05. \*\*p < .01. \*\*\*p < .001 (CI excludes zero).

---

## Table 4: Model Fit Statistics for Ordinal Regression

| Metric | Value | Interpretation |
|--------|:-----:|----------------|
| Deviance | — | p = 1.000 (good fit) |
| McFadden R² | 0.578 | Excellent (>.20 threshold) |
| Nagelkerke R² | 0.789 | Strong (>.50 threshold) |
| Likelihood Ratio χ² | 95.57 | p < .001 |
| df | 10 | — |
| AIC (Full Model) | 155.7 | — |
| AIC (Null Model) | 231.3 | — |
| BIC (Full Model) | 194.6 | — |
| BIC (Null Model) | 237.8 | — |
| Brant Test χ² | 14.22 | p = .163 (assumption met) |

---

## Table 5: Descriptive Statistics for Key Variables

### Outcome Variable

| Category | n | % |
|----------|:--:|:--:|
| Would not recommend | 41 | 21.7% |
| Uncertain | 41 | 21.7% |
| Would recommend | 107 | 56.6% |

### Primary Predictor

| Category | n | % |
|----------|:--:|:--:|
| Non-user | 29 | 15.3% |
| Current AI user | 160 | 84.7% |

### Mediating Variables

| Variable | Category | n | % |
|----------|----------|:--:|:--:|
| **Student Effects** ||||
| | No positive effect | 44 | 23.3% |
| | Positive effect | 145 | 76.7% |
| **Teacher Work Effects** ||||
| | Negative | 23 | 12.2% |
| | Neutral | 59 | 31.2% |
| | Positive | 107 | 56.6% |
| **Efficiency Comparisons** ||||
| | AI less efficient | 29 | 15.3% |
| | Equally efficient | 54 | 28.6% |
| | AI more efficient | 106 | 56.1% |

### Implementation Barriers

| Barrier Type | n | % |
|--------------|:--:|:--:|
| Skill barriers | 69 | 36.5% |
| Cost barriers | 52 | 27.5% |
| Availability barriers | 43 | 22.8% |
| Language barriers | 15 | 7.9% |
| **Any barrier** | **148** | **78.3%** |
| No barriers | 41 | 21.7% |

### Demographics

| Variable | Category | n | % |
|----------|----------|:--:|:--:|
| **Gender** ||||
| | Female | 91 | 48.1% |
| | Male | 98 | 51.9% |
| **Subject Area** ||||
| | Non-scientific | 125 | 66.1% |
| | Scientific | 64 | 33.9% |
| **Sector** ||||
| | Private | 35 | 18.5% |
| | Public | 154 | 81.5% |
| **Experience** ||||
| | Mean (SD) | 11.44 | (6.05) |
| | Range | 1–28 | years |

---

## Table 6: Path Coefficients for Primary Mediation Model

### a Paths (Predictor → Mediators)

| Path | Coefficient | SE | p |
|------|:-----------:|:--:|:-:|
| AI use → Student effects | 0.65 | 0.14 | <.001*** |
| AI use → Work effects | 0.31 | 0.11 | .006** |
| AI use → Efficiency | 0.28 | 0.12 | .023* |

### b Paths (Mediators → Outcome, controlling for AI use)

| Path | Coefficient | SE | p |
|------|:-----------:|:--:|:-:|
| Student effects → Endorsement | 0.74 | 0.12 | <.001*** |
| Work effects → Endorsement | 0.41 | 0.09 | <.001*** |
| Efficiency → Endorsement | 0.26 | 0.08 | .002** |

### Total, Direct, and Indirect Effects

| Effect | Coefficient | 95% CI | % of Total |
|--------|:-----------:|:------:|:----------:|
| Total (c) | 0.87 | [0.57, 1.17] | 100% |
| Direct (c') | 0.19 | [-0.32, 0.71] | 22.3% |
| **Total Indirect** | **0.68** | **[0.34, 1.02]** | **77.7%** |
| → via Student | 0.48 | [0.12, 0.92] | 55.1% |
| → via Work | 0.13 | [0.04, 0.23] | 14.4% |
| → via Efficiency | 0.07 | [0.00, 0.17] | 8.3% |

---

## Table 7: Predicted Endorsement Probabilities by Perception Profile

| Profile | P(No) | P(Uncertain) | P(Yes) |
|---------|:-----:|:------------:|:------:|
| Most Favorable (all positive) | 14% | 8% | **78%** |
| Mixed Positive (student+, work neutral, efficiency+) | 15% | 20% | **65%** |
| Mixed Neutral (student+, work neutral, efficiency=) | 25% | 27% | 48% |
| Mixed Negative (student−, work neutral, efficiency=) | 45% | 28% | 27% |
| Most Unfavorable (all negative) | **64%** | 23% | 13% |

**Note.** Profiles based on combinations of student effects (positive/negative), work effects (positive/neutral/negative), and efficiency comparisons (more efficient/equal/less efficient). AI user status held constant at "user."

---

## Table 8: Multicollinearity Diagnostics

### Correlation Matrix Among Predictors

|  | AI Use | Cost | Availability | Skill | Language |
|--|:------:|:----:|:------------:|:-----:|:--------:|
| AI Use | 1.00 | — | — | — | — |
| Cost | -.12 | 1.00 | — | — | — |
| Availability | -.08 | .25 | 1.00 | — | — |
| Skill | -.15 | .18 | .21 | 1.00 | — |
| Language | -.07 | .09 | .14 | .12 | 1.00 |

**Summary Statistics:**
- Mean |r| = .10
- Max |r| = .25
- All correlations < .70 threshold

**Interpretation:** No multicollinearity concerns; simultaneous entry justified.

---

## Table 9: Robustness Check — AI Use Model with All Barriers as Covariates

| Effect | Original Model | With Barriers | % Change |
|--------|:--------------:|:-------------:|:--------:|
| Total Effect | 0.87 | 0.85 | -2.3% |
| Via Student | 0.48 | 0.47 | -2.1% |
| Via Work | 0.13 | 0.11 | -15.4% |
| Via Efficiency | 0.07 | 0.05 | -22.4% |
| Direct | 0.19 | 0.22 | +15.8% |

**Conclusion:** Results highly stable; largest change in efficiency pathway (22.4%) does not alter substantive conclusions.

---

## References

Agresti, A. (2010). *Analysis of ordinal categorical data* (2nd ed.). Wiley.

Cohen, J. (1988). *Statistical power analysis for the behavioral sciences* (2nd ed.). Lawrence Erlbaum.

Hayes, A. F. (2018). *Introduction to mediation, moderation, and conditional process analysis* (2nd ed.). Guilford Press.
