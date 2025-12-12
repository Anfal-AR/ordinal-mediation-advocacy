# Survey Instrument

## Teachers' Perspectives on AI Tools: Survey

**Original Language:** Arabic  
**Administration:** Face-to-face paper survey  
**Collection Period:** April–August 2024  
**Sample:** N = 189 K-12 educators in Jordan

---

## Survey Development

### Translation Protocol
- Survey developed in Arabic
- Translated to English by researcher with advanced proficiency
- Back-translation reviewed by subject-matter expert
- Following established procedures (Brislin, 1970)

### Administration
- Face-to-face paper survey
- Voluntary and anonymous participation
- No personally identifying information collected
- Question clarification available during administration

---

## Survey Items

### Item 1: Gender

**Arabic:**
> الجنس

**English:**
> Gender

**Response Type:** Short answer text  
**Variable:** `gender`  
**Coding:** 0 = Female, 1 = Male

---

### Item 2: Educational Qualification

**Arabic:**
> ما الشهادة العلمية التي حصلت عليها؟

**English:**
> What is your graduation degree?

**Response Type:** Short answer text  
**Variable:** `qualification` (descriptive only)

---

### Item 3: Teaching Experience

**Arabic:**
> كم عدد سنوات خبرتك في التدريس؟

**English:**
> How many years of teaching experience do you have?

**Response Type:** Short answer text (numeric)  
**Variable:** `experience`  
**Transformation:** Square-root applied → `sqrt_experience`

---

### Item 4: Educational Sector

**Arabic:**
> قطاع التعليم: حكومي/خاص

**English:**
> Educational stage/sector: Government/Private

**Response Type:** Short answer text  
**Variable:** `sector`  
**Coding:** 0 = Private, 1 = Public/Government

---

### Item 5: Teaching Subject

**Arabic:**
> المادة التي تدرّسها

**English:**
> Teaching subject

**Response Type:** Short answer text  
**Variable:** `subject_area`  
**Coding:** 0 = Non-scientific, 1 = Scientific

**Classification Scheme:**
| Scientific | Non-Scientific |
|------------|----------------|
| Mathematics | Arabic Language |
| Physics | English Language |
| Chemistry | Social Studies |
| Biology | Islamic Studies |
| Computer Science | Arts |
| | Physical Education |
| | Other humanities |

---

### Item 6: AI Tool Usage ⭐ PRIMARY PREDICTOR

**Arabic:**
> هل تستخدم احد ادوات الذكاء الاصطناعي في عملك (دوماً، أحياناً، نادراً، لا أستخدم)

**English:**
> Are you using AI tools? How often (always, often, sometimes, rarely, never, I don't use)

**Response Type:** Short answer text  
**Original Variable:** `ai_frequency` (6 levels)  
**Derived Variable:** `ai_use` (binary)

**Original Coding:**
| Code | Arabic | English |
|:----:|--------|---------|
| 1 | لا أستخدم | I don't use |
| 2 | أبداً | Never |
| 3 | نادراً | Rarely |
| 4 | أحياناً | Sometimes |
| 5 | غالباً | Often |
| 6 | دوماً | Always |

**Binary Recoding:**
- Codes 1–2 → `ai_use` = 0 (Non-user)
- Codes 3–6 → `ai_use` = 1 (Current user)

---

### Item 7: Work Effects ⭐ MEDIATOR

**Arabic:**
> هل تساعد أدوات الذكاء الاصطناعي في تقليل أو رفع عبء العمل أو تنظيم جدولك؟

**English:**
> Do AI tools help you reduce work burden or better organize your work schedule?

**Response Type:** Short answer text  
**Variable:** `teacher_effect`

**Coding:**
| Code | Interpretation |
|:----:|----------------|
| 1 | Negative effect (increases burden) |
| 2 | Neutral effect (no change) |
| 3 | Positive effect (reduces burden) |

---

### Item 8: Implementation Barriers ⭐ MODERATOR VARIABLES

**Arabic:**
> هل واجهت عقبات عند استخدام أدوات الذكاء الاصطناعي في التعليم (التوفر، الملاءمة، التكلفة، اللغة)؟

**English:**
> Have you encountered any barriers when using AI tools in education (cost, availability, skill, language)?

**Response Type:** Short answer text (multiple selection)

**Derived Variables:**

| Variable | Arabic Term | English Term |
|----------|-------------|--------------|
| `cost_barrier` | التكلفة | Cost |
| `availability_barrier` | التوفر | Availability |
| `skill_barrier` | الملاءمة | Skill/Suitability |
| `language_barrier` | اللغة | Language |

**Coding:** Each barrier: 0 = Not reported, 1 = Reported

**Composite Variables:**
- `barrier_count` = Sum of all barriers (0–4)
- `barrier_use` = 1 if any barrier reported, else 0

---

### Item 9: Efficiency Comparisons ⭐ MEDIATOR

**Arabic:**
> في رايك, ايهما اكثر كفاءة وتاثير الطرق التقليدية ام ادوات الذكاء الاصطناعي

**English:**
> In your perspective, which one is more influential and efficient: traditional methods or AI tools?

**Response Type:** Short answer text  
**Variable:** `ai_efficiency`

**Coding:**
| Code | Response |
|:----:|----------|
| -1 | Traditional methods more efficient |
| 0 | Equally efficient |
| 1 | AI tools more efficient |

---

### Item 10: Student Effects ⭐ MEDIATOR (PRIMARY)

**Arabic:**
> هل ساهمت ادوات الذكاء الاصطناعي في تحسين مشاركة وادء الطالب

**English:**
> Do AI tools enhance students' engagement and performance?

**Response Type:** Short answer text  
**Variable:** `student_effect`

**Coding:**
| Code | Response |
|:----:|----------|
| 0 | No (does not enhance) |
| 1 | Yes (enhances) |

---

### Item 11: Endorsement Intentions ⭐ OUTCOME VARIABLE

**Arabic:**
> هل توصي باستخدام أدوات الذكاء الاصطناعي للزملاء الآخرين كأداة مفيدة؟

**English:**
> Will you recommend using AI tools to your colleagues as a useful tool?

**Response Type:** Short answer text  
**Variable:** `will_recommend`

**Coding:**
| Code | Arabic | English |
|:----:|--------|---------|
| 1 | لا | No, I would not recommend |
| 2 | لا أعرف | I do not know (uncertain) |
| 3 | نعم | Yes, I would recommend |

---

## Variable Map Summary

| Item | Variable(s) | Role in Analysis |
|:----:|-------------|------------------|
| 1 | `gender` | Control |
| 2 | `qualification` | Descriptive only |
| 3 | `experience`, `sqrt_experience` | Control |
| 4 | `sector` | Control |
| 5 | `subject_area` | Control |
| 6 | `ai_use`, `ai_frequency` | Primary Predictor |
| 7 | `teacher_effect` | Mediator |
| 8 | `cost_barrier`, `availability_barrier`, `skill_barrier`, `language_barrier`, `barrier_count`, `barrier_use` | Moderators |
| 9 | `ai_efficiency` | Mediator |
| 10 | `student_effect` | Mediator (Primary) |
| 11 | `will_recommend` | Outcome |

---

## Ethical Considerations

- **Informed Consent:** Obtained prior to survey completion
- **Anonymity:** No personally identifying information collected
- **Voluntary Participation:** Participants could decline without consequence
- **Data Storage:** Secure storage with researcher access only

---

## References

Brislin, R. W. (1970). Back-translation for cross-cultural research. *Journal of Cross-Cultural Psychology*, 1(3), 185–216.

Cochran, W. G. (1977). *Sampling techniques* (3rd ed.). John Wiley & Sons.
