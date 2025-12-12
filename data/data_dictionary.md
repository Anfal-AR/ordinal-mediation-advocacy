# Data Dictionary

## Overview

This document provides complete variable definitions for the dataset used in Paper 3 of the research series on AI adoption among K-12 educators in Jordan.

**Sample:** N = 189 K-12 educators  
**Collection Period:** April–August 2024  
**Method:** Face-to-face paper survey administration

---

## Outcome Variable

### `will_recommend` — Endorsement Intentions

| Attribute | Value |
|-----------|-------|
| **Description** | Teachers' likelihood to recommend AI tools to colleagues |
| **Type** | Ordinal (3 levels) |
| **Survey Item** | "Will you recommend using AI tools to your colleagues as a useful tool?" |

| Code | Label | n | % |
|:----:|-------|:--:|:--:|
| 1 | No, I would not recommend | 41 | 21.7% |
| 2 | I do not know (uncertain) | 41 | 21.7% |
| 3 | Yes, I would recommend | 107 | 56.6% |

**Analysis Notes:**
- Used as ordinal outcome in proportional odds model
- Treated as continuous for mediation analysis (linear approximation)
- Three-level structure captures genuine uncertainty distinct from opposition

---

## Primary Predictor

### `ai_use` — Current AI Tool Adoption

| Attribute | Value |
|-----------|-------|
| **Description** | Whether educator currently uses AI tools in teaching |
| **Type** | Binary (dichotomous) |
| **Survey Item** | "Are you using AI tools?" |

| Code | Label | n | % |
|:----:|-------|:--:|:--:|
| 0 | Non-user | 29 | 15.3% |
| 1 | Current user | 160 | 84.7% |

**Derived From:** Original 6-level frequency variable collapsed into binary

---

## Mediating Variables

### `student_effect` — Perceived Student Effects

| Attribute | Value |
|-----------|-------|
| **Description** | Belief that AI tools positively impact student learning |
| **Type** | Binary |
| **Survey Item** | "Do AI tools enhance students' engagement and performance?" |

| Code | Label | n | % |
|:----:|-------|:--:|:--:|
| 0 | No positive effect perceived | 44 | 23.3% |
| 1 | Positive effect perceived | 145 | 76.7% |

**Theoretical Role:** Primary mediator; represents learner-centered pedagogical utility

---

### `teacher_effect` — Teacher Work Effects

| Attribute | Value |
|-----------|-------|
| **Description** | Perceived impact on teaching workload and lesson preparation |
| **Type** | Ordinal (3 levels) |
| **Survey Item** | "Do AI tools help you reduce work burden or better organize your work schedule?" |

| Code | Label | n | % |
|:----:|-------|:--:|:--:|
| 1 | Negative effect | 23 | 12.2% |
| 2 | Neutral effect | 59 | 31.2% |
| 3 | Positive effect | 107 | 56.6% |

| Statistic | Value |
|-----------|:-----:|
| Mean | 2.48 |
| SD | 0.71 |

**Theoretical Role:** Secondary mediator; captures personal productivity gains

---

### `ai_efficiency` — Efficiency Comparisons

| Attribute | Value |
|-----------|-------|
| **Description** | Teachers' evaluation of AI efficiency relative to traditional methods |
| **Type** | Ordinal (3 levels) |
| **Survey Item** | "In your perspective, which one is more influential and efficient: traditional methods or AI tools?" |

| Code | Label | n | % |
|:----:|-------|:--:|:--:|
| -1 | AI less efficient than traditional | 29 | 15.3% |
| 0 | Equally efficient | 54 | 28.6% |
| 1 | AI more efficient than traditional | 106 | 56.1% |

| Statistic | Value |
|-----------|:-----:|
| Mean | 0.25 |
| SD | 0.74 |

**Theoretical Role:** Tertiary mediator; represents relative advantage assessment

---

## Implementation Barriers

### Individual Barrier Variables

All barriers assessed dichotomously (0 = absent, 1 = present)

| Variable | Description | n | % |
|----------|-------------|:--:|:--:|
| `cost_barrier` | Financial constraints preventing AI access | 52 | 27.5% |
| `availability_barrier` | Limited institutional access or connectivity | 43 | 22.8% |
| `skill_barrier` | Lack of technical proficiency or training | 69 | 36.5% |
| `language_barrier` | AI tools not available in Arabic | 15 | 7.9% |

**Survey Item:** "Have you encountered any barriers when using AI tools in education (cost, availability, skill, language)?"

---

### Derived Barrier Variables

#### `barrier_count` — Total Barriers

| Attribute | Value |
|-----------|-------|
| **Description** | Sum of distinct barriers reported |
| **Type** | Count (range: 0–4) |
| **Derivation** | `cost_barrier + availability_barrier + skill_barrier + language_barrier` |

| Count | n | % |
|:-----:|:--:|:--:|
| 0 | 41 | 21.7% |
| 1 | 78 | 41.3% |
| 2 | 50 | 26.5% |
| 3 | 18 | 9.5% |
| 4 | 2 | 1.1% |

---

#### `barrier_use` — Any Barrier Present

| Attribute | Value |
|-----------|-------|
| **Description** | Binary indicator of barrier presence |
| **Type** | Binary |
| **Derivation** | 1 if `barrier_count > 0`, else 0 |

| Code | Label | n | % |
|:----:|-------|:--:|:--:|
| 0 | No barriers | 41 | 21.7% |
| 1 | One or more barriers | 148 | 78.3% |

---

## Demographic/Control Variables

### `gender` — Gender

| Code | Label | n | % |
|:----:|-------|:--:|:--:|
| 0 | Female | 91 | 48.1% |
| 1 | Male | 98 | 51.9% |

---

### `subject_area` — Teaching Subject

| Code | Label | n | % |
|:----:|-------|:--:|:--:|
| 0 | Non-scientific subjects | 125 | 66.1% |
| 1 | Scientific subjects | 64 | 33.9% |

**Classification:**
- Scientific: Math, Physics, Chemistry, Biology, Computer Science
- Non-scientific: Languages, Social Studies, Arts, Physical Education, etc.

---

### `sector` — Educational Sector

| Code | Label | n | % |
|:----:|-------|:--:|:--:|
| 0 | Private school | 35 | 18.5% |
| 1 | Public/Government school | 154 | 81.5% |

---

### `experience` — Years of Teaching Experience

| Attribute | Value |
|-----------|-------|
| **Type** | Continuous |
| **Range** | 1–28 years |
| **Mean** | 11.44 |
| **SD** | 6.05 |

---

### `sqrt_experience` — Transformed Experience

| Attribute | Value |
|-----------|-------|
| **Description** | Square-root transformation of years |
| **Purpose** | Address positive skewness and reduce outlier influence |
| **Derivation** | `√experience` |
| **Mean** | 3.24 |
| **SD** | 0.94 |

**Note:** Used in all regression models instead of raw experience

---

## Additional Variables (Available in Full Dataset)

### `ai_frequency` — Frequency of AI Use

| Code | Label |
|:----:|-------|
| 1 | Never |
| 2 | I don't use |
| 3 | Rarely |
| 4 | Sometimes |
| 5 | Often |
| 6 | Always |

**Note:** Used in bivariate analysis (χ² = 40.72, V = .464); collapsed into `ai_use` for regression

---

### `experience_category` — Experience Groups

| Code | Label | Range |
|:----:|-------|-------|
| 1 | Early career | 1–5 years |
| 2 | Developing | 6–10 years |
| 3 | Experienced | 11–15 years |
| 4 | Veteran | 16+ years |

**Note:** Used in descriptive analyses only

---

## Variable Relationships Summary

```
                     PREDICTOR                    MEDIATORS                    OUTCOME
                    ┌─────────┐              ┌────────────────┐            ┌────────────┐
                    │ ai_use  │──────────────│ student_effect │────────────│            │
                    └─────────┘              ├────────────────┤            │            │
                                             │ teacher_effect │────────────│   will_    │
                    ┌─────────┐              ├────────────────┤            │ recommend  │
                    │barriers │──────────────│ ai_efficiency  │────────────│            │
                    └─────────┘              └────────────────┘            └────────────┘
                         │                                                       │
                         │              COVARIATES                               │
                         │    ┌──────────────────────────┐                       │
                         └────│ gender, subject_area,    │───────────────────────┘
                              │ sector, sqrt_experience  │
                              └──────────────────────────┘
```

---

## Missing Data

**Status:** Complete data for all primary analysis variables (N = 189)

No missing values were present for:
- Outcome variable (`will_recommend`)
- Predictor (`ai_use`)
- All mediators
- All barrier variables
- All demographic controls

---

## Data Availability

The raw dataset is available from the author upon reasonable request, subject to ethical considerations and participant privacy protections.

**Contact:** Anfal Rababah (Anfal0Rababah@email.com)
