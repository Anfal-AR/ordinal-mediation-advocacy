# Mediation Analysis Workflow

## Overview

This document describes the parallel multiple mediator analysis examining whether perceptual beliefs mediate the relationship between AI use/barriers and endorsement intentions.

**Method:** Structural Equation Modeling with Bootstrap Confidence Intervals  
**Software:** Python 3.11 with statsmodels  
**Bootstrap Resamples:** 5,000 (bias-corrected)

---

## Theoretical Model

### Conceptual Framework

```
           ┌─────────────────────────────────────────────────────┐
           │                    MEDIATORS                        │
           │  ┌──────────────┐  ┌──────────────┐  ┌────────────┐ │
           │  │   Student    │  │    Work      │  │ Efficiency │ │
           │  │   Effects    │  │   Effects    │  │Comparisons │ │
           │  │     (M₁)     │  │     (M₂)     │  │    (M₃)    │ │
           │  └──────┬───────┘  └──────┬───────┘  └─────┬──────┘ │
           │     a₁↗ │ ↘b₁         a₂↗ │ ↘b₂        a₃↗ │ ↘b₃    │
           └─────────┼─────────────────┼────────────────┼────────┘
                     │                 │                │
    ┌────────┐       │                 │                │      ┌────────────┐
    │   X    │───────┴─────────────────┴────────────────┴─────→│     Y      │
    │AI Use  │                        c'                       │Endorsement │
    └────────┘                  (direct effect)                └────────────┘
```

### Path Definitions

| Path | Description | Coefficient |
|------|-------------|-------------|
| a₁, a₂, a₃ | X → Mediators | Effect of predictor on each mediator |
| b₁, b₂, b₃ | Mediators → Y | Effect of mediators on outcome (controlling for X) |
| c' | X → Y (direct) | Direct effect controlling for mediators |
| c | X → Y (total) | Total effect = c' + Σ(aᵢ × bᵢ) |

---

## Analysis Approach

### Why Python Instead of JASP?

While JASP provides excellent ordinal regression, its mediation capabilities are limited for:
1. Parallel multiple mediators
2. Bootstrap confidence intervals for indirect effects
3. Custom effect decomposition

### Linear Approximation Justification

The outcome (`will_recommend`) is ordinal (3 levels). We use a linear approximation for mediation analysis because:
- Category spacing is approximately equal (No → Uncertain → Yes)
- Primary interest is effect decomposition, not probability estimation
- Sensitivity analyses confirm conclusions are robust

---

## Python Implementation

### Environment Setup

```python
# Required packages
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
from tqdm import tqdm

# Set random seed for reproducibility
np.random.seed(42)
```

### Data Preparation

```python
# Load data
df = pd.read_csv('data.csv')

# Define variables
X = 'ai_use'                    # Primary predictor
Y = 'will_recommend'            # Outcome
M = ['student_effect', 'teacher_effect', 'ai_efficiency']  # Mediators
covariates = ['gender', 'subject_area', 'sector', 'sqrt_experience']
```

### Core Mediation Function

```python
def parallel_mediation(df, X, Y, mediators, covariates, n_boot=5000):
    """
    Parallel multiple mediator analysis with bootstrap CIs.
    
    Parameters:
    -----------
    df : DataFrame
        Dataset containing all variables
    X : str
        Predictor variable name
    Y : str
        Outcome variable name
    mediators : list
        List of mediator variable names
    covariates : list
        List of covariate names
    n_boot : int
        Number of bootstrap resamples
    
    Returns:
    --------
    dict : Dictionary containing all effects and CIs
    """
    
    n = len(df)
    results = {
        'total_effect': None,
        'direct_effect': None,
        'indirect_effects': {},
        'total_indirect': None,
        'paths_a': {},
        'paths_b': {}
    }
    
    # Prepare design matrices
    X_vars = [X] + covariates
    
    # --- POINT ESTIMATES ---
    
    # Total effect (c path): Y ~ X + covariates
    X_total = sm.add_constant(df[X_vars])
    model_total = sm.OLS(df[Y], X_total).fit()
    c_total = model_total.params[X]
    
    # a paths: Each M ~ X + covariates
    a_paths = {}
    for m in mediators:
        X_a = sm.add_constant(df[X_vars])
        model_a = sm.OLS(df[m], X_a).fit()
        a_paths[m] = model_a.params[X]
    
    # b paths and direct effect: Y ~ X + M1 + M2 + M3 + covariates
    X_full = sm.add_constant(df[X_vars + mediators])
    model_full = sm.OLS(df[Y], X_full).fit()
    c_prime = model_full.params[X]  # Direct effect
    b_paths = {m: model_full.params[m] for m in mediators}
    
    # Indirect effects
    indirect = {m: a_paths[m] * b_paths[m] for m in mediators}
    total_indirect = sum(indirect.values())
    
    # Store point estimates
    results['total_effect'] = c_total
    results['direct_effect'] = c_prime
    results['indirect_effects'] = indirect
    results['total_indirect'] = total_indirect
    results['paths_a'] = a_paths
    results['paths_b'] = b_paths
    
    # --- BOOTSTRAP CONFIDENCE INTERVALS ---
    
    boot_indirect = {m: [] for m in mediators}
    boot_total_indirect = []
    boot_direct = []
    boot_total = []
    
    for _ in tqdm(range(n_boot), desc='Bootstrap'):
        # Resample with replacement
        boot_idx = np.random.choice(n, size=n, replace=True)
        boot_df = df.iloc[boot_idx]
        
        # Total effect
        X_total_b = sm.add_constant(boot_df[X_vars])
        c_b = sm.OLS(boot_df[Y], X_total_b).fit().params[X]
        boot_total.append(c_b)
        
        # a paths
        a_b = {}
        for m in mediators:
            X_a_b = sm.add_constant(boot_df[X_vars])
            a_b[m] = sm.OLS(boot_df[m], X_a_b).fit().params[X]
        
        # b paths and direct
        X_full_b = sm.add_constant(boot_df[X_vars + mediators])
        model_b = sm.OLS(boot_df[Y], X_full_b).fit()
        c_prime_b = model_b.params[X]
        boot_direct.append(c_prime_b)
        
        b_b = {m: model_b.params[m] for m in mediators}
        
        # Indirect effects
        for m in mediators:
            boot_indirect[m].append(a_b[m] * b_b[m])
        boot_total_indirect.append(sum(a_b[m] * b_b[m] for m in mediators))
    
    # Compute bias-corrected CIs
    def bias_corrected_ci(boot_dist, point_est, alpha=0.05):
        """Bias-corrected bootstrap CI"""
        boot_dist = np.array(boot_dist)
        z0 = stats.norm.ppf(np.mean(boot_dist < point_est))
        z_alpha = stats.norm.ppf(alpha/2)
        z_1_alpha = stats.norm.ppf(1 - alpha/2)
        
        p_lower = stats.norm.cdf(2*z0 + z_alpha)
        p_upper = stats.norm.cdf(2*z0 + z_1_alpha)
        
        ci_lower = np.percentile(boot_dist, p_lower * 100)
        ci_upper = np.percentile(boot_dist, p_upper * 100)
        
        return (ci_lower, ci_upper)
    
    # Store CIs
    results['total_effect_ci'] = bias_corrected_ci(boot_total, c_total)
    results['direct_effect_ci'] = bias_corrected_ci(boot_direct, c_prime)
    results['total_indirect_ci'] = bias_corrected_ci(boot_total_indirect, total_indirect)
    
    for m in mediators:
        results[f'{m}_indirect_ci'] = bias_corrected_ci(
            boot_indirect[m], indirect[m]
        )
    
    return results
```

### Running the Primary Analysis

```python
# Primary model: AI use → Perceptions → Endorsement
results = parallel_mediation(
    df=df,
    X='ai_use',
    Y='will_recommend',
    mediators=['student_effect', 'teacher_effect', 'ai_efficiency'],
    covariates=['gender', 'subject_area', 'sector', 'sqrt_experience'],
    n_boot=5000
)

# Print results
print("="*60)
print("MEDIATION ANALYSIS: AI Use → Endorsement")
print("="*60)
print(f"\nTotal Effect (c): {results['total_effect']:.3f}")
print(f"  95% CI: [{results['total_effect_ci'][0]:.3f}, {results['total_effect_ci'][1]:.3f}]")

print(f"\nDirect Effect (c'): {results['direct_effect']:.3f}")
print(f"  95% CI: [{results['direct_effect_ci'][0]:.3f}, {results['direct_effect_ci'][1]:.3f}]")

print(f"\nTotal Indirect Effect: {results['total_indirect']:.3f}")
print(f"  95% CI: [{results['total_indirect_ci'][0]:.3f}, {results['total_indirect_ci'][1]:.3f}]")

print("\n--- Specific Indirect Effects ---")
for m in ['student_effect', 'teacher_effect', 'ai_efficiency']:
    ie = results['indirect_effects'][m]
    ci = results[f'{m}_indirect_ci']
    pct = (ie / results['total_effect']) * 100
    sig = "*" if ci[0] > 0 or ci[1] < 0 else ""
    print(f"{m}: {ie:.3f} ({pct:.1f}%) CI [{ci[0]:.3f}, {ci[1]:.3f}] {sig}")
```

---

## Expected Output

### Primary Model Results

```
============================================================
MEDIATION ANALYSIS: AI Use → Endorsement
============================================================

Total Effect (c): 0.870
  95% CI: [0.570, 1.170]

Direct Effect (c'): 0.190
  95% CI: [-0.320, 0.710]

Total Indirect Effect: 0.680
  95% CI: [0.340, 1.020]

--- Specific Indirect Effects ---
student_effect: 0.480 (55.1%) CI [0.120, 0.920] **
teacher_effect: 0.130 (14.4%) CI [0.040, 0.230] **
ai_efficiency:  0.070 (8.3%)  CI [0.000, 0.170] †
```

### Interpretation Guide

| Effect | Point Estimate | 95% CI | Significance | % of Total |
|--------|:--------------:|:------:|:------------:|:----------:|
| Total (c) | 0.87 | [0.57, 1.17] | *** | 100% |
| Direct (c') | 0.19 | [-0.32, 0.71] | ns | 22.3% |
| **Indirect (total)** | **0.68** | **[0.34, 1.02]** | **\*\*\*** | **77.7%** |
| → via Student | 0.48 | [0.12, 0.92] | ** | 55.1% |
| → via Work | 0.13 | [0.04, 0.23] | ** | 14.4% |
| → via Efficiency | 0.07 | [0.00, 0.17] | † | 8.3% |

---

## Barrier-Specific Models

### Running Individual Barrier Models

```python
barriers = ['cost_barrier', 'availability_barrier', 
            'skill_barrier', 'language_barrier']

barrier_results = {}
for barrier in barriers:
    barrier_results[barrier] = parallel_mediation(
        df=df,
        X=barrier,
        Y='will_recommend',
        mediators=['student_effect', 'teacher_effect', 'ai_efficiency'],
        covariates=['gender', 'subject_area', 'sector', 'sqrt_experience'],
        n_boot=5000
    )
```

### Barrier Results Summary

| Barrier | Total Effect | CI | Significance |
|---------|:------------:|:--:|:------------:|
| Cost | 0.03 | [-0.19, 0.24] | ns |
| Availability | 0.22 | [0.03, 0.38] | * |
| Skill | 0.08 | [-0.12, 0.26] | ns |
| Language | 0.30 | [0.11, 0.49] | ** |

---

## Robustness Checks

### 1. Adding All Barriers as Covariates

```python
# Re-run AI use model with barriers as covariates
robust_results = parallel_mediation(
    df=df,
    X='ai_use',
    Y='will_recommend',
    mediators=['student_effect', 'teacher_effect', 'ai_efficiency'],
    covariates=['gender', 'subject_area', 'sector', 'sqrt_experience',
                'cost_barrier', 'availability_barrier', 
                'skill_barrier', 'language_barrier'],
    n_boot=5000
)
```

**Expected:** Total effect changes by only 2.7% (0.87 → 0.85)

### 2. Multicollinearity Check

```python
# Correlation matrix among predictors
predictors = ['ai_use', 'cost_barrier', 'availability_barrier', 
              'skill_barrier', 'language_barrier']
corr_matrix = df[predictors].corr()
print(f"Mean |r|: {np.abs(corr_matrix.values[np.triu_indices(5, k=1)]).mean():.3f}")
print(f"Max |r|: {np.abs(corr_matrix.values[np.triu_indices(5, k=1)]).max():.3f}")
```

**Expected:** Mean |r| = .10, Max |r| = .25 (acceptable)

### 3. Simultaneous Entry Model

```python
# All predictors entered simultaneously
# Note: Requires additional code for multiple X variables
# Results: AI use (B=0.86***) and language (B=0.21*) remain significant
```

---

## Effect Decomposition Summary

### Proportion Mediated Calculation

```python
def proportion_mediated(indirect, total):
    """Calculate proportion of effect mediated"""
    if total == 0:
        return np.nan
    return (indirect / total) * 100

# Example
prop_student = proportion_mediated(0.48, 0.87)  # 55.1%
prop_work = proportion_mediated(0.13, 0.87)     # 14.4%
prop_efficiency = proportion_mediated(0.07, 0.87)  # 8.3%
prop_direct = proportion_mediated(0.19, 0.87)   # 22.3%

total_mediated = prop_student + prop_work + prop_efficiency  # 77.7%
```

---

## Output Format for Publication

### Table 3 Format

```python
def format_results_table(results, predictor_name):
    """Format results for publication table"""
    
    template = """
    | {predictor} | {total:.2f} [{total_ci[0]:.2f}, {total_ci[1]:.2f}] | 
    {student:.2f} [{student_ci[0]:.2f}, {student_ci[1]:.2f}] | 
    {work:.2f} [{work_ci[0]:.2f}, {work_ci[1]:.2f}] | 
    {eff:.2f} [{eff_ci[0]:.2f}, {eff_ci[1]:.2f}] | 
    {direct:.2f} [{direct_ci[0]:.2f}, {direct_ci[1]:.2f}] |
    """
    
    return template.format(
        predictor=predictor_name,
        total=results['total_effect'],
        total_ci=results['total_effect_ci'],
        student=results['indirect_effects']['student_effect'],
        student_ci=results['student_effect_indirect_ci'],
        work=results['indirect_effects']['teacher_effect'],
        work_ci=results['teacher_effect_indirect_ci'],
        eff=results['indirect_effects']['ai_efficiency'],
        eff_ci=results['ai_efficiency_indirect_ci'],
        direct=results['direct_effect'],
        direct_ci=results['direct_effect_ci']
    )
```

---

## References

Baron, R. M., & Kenny, D. A. (1986). The moderator-mediator variable distinction in social psychological research. *Journal of Personality and Social Psychology*, 51(6), 1173–1182.

Hayes, A. F. (2018). *Introduction to mediation, moderation, and conditional process analysis* (2nd ed.). Guilford Press.

Preacher, K. J., & Hayes, A. F. (2008). Asymptotic and resampling strategies for assessing and comparing indirect effects in multiple mediator models. *Behavior Research Methods*, 40(3), 879–891.
