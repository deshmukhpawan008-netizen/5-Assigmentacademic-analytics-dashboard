# Data Dictionary

## Academic Performance Analytics Dashboard

### Version: 1.0

---

## 1. Raw Student Records (`student_records_raw.csv` / `student_records_cleaned.csv`)

### 1.1 Field Definitions

| Field Name | Data Type | Constraints | Description | Example |
|------------|-----------|-------------|-------------|---------|
| `student_id` | VARCHAR(10) | PK, NOT NULL, UNIQUE per student | Unique student identifier | STU0042 |
| `student_name` | VARCHAR(50) | NOT NULL | Student's full name | Aarav Sharma |
| `department` | VARCHAR(20) | NOT NULL, ENUM | Academic department | Science |
| `section` | CHAR(1) | NOT NULL, ENUM | Class section | A |
| `admission_year` | INT | NOT NULL, 2022-2024 | Year of admission | 2023 |
| `semester` | INT | NOT NULL, 1-4 | Semester number | 2 |
| `semester_label` | VARCHAR(10) | NOT NULL | Semester display label | Sem 2 |
| `academic_year` | VARCHAR(10) | NOT NULL | Academic year | 2023-24 |
| `subject` | VARCHAR(30) | NOT NULL | Subject name | Mathematics |
| `credits` | INT | NOT NULL, 3-4 | Credit hours | 4 |
| `marks` | INT | NOT NULL, 0-100 | Numerical score obtained | 87 |
| `grade` | CHAR(2) | NOT NULL, ENUM | Letter grade | A |
| `grade_point` | INT | NOT NULL, 0-10 | Grade point equivalent | 9 |
| `total_classes` | INT | NOT NULL, 80-120 | Total classes scheduled | 100 |
| `attended_classes` | INT | NOT NULL, 0-total_classes | Classes attended | 92 |
| `attendance_percentage` | FLOAT | NOT NULL, 0-100 | Attendance % (derived) | 92.0 |

### 1.2 Enumerated Values

**Department**: Science, Engineering, Arts, Commerce  
**Section**: A, B, C, D  
**Subject**: Mathematics, Physics, Chemistry, Biology, Computer Science, English, History, Economics  
**Grade**: A+, A, B+, B, C+, C, D, F  
**Semester Label**: Sem 1, Sem 2, Sem 3, Sem 4  
**Academic Year**: 2022-23, 2023-24, 2024-25, 2025-26

### 1.3 Grade Scale Mapping

| Grade | Marks Range | Grade Points | Performance Level |
|-------|-------------|--------------|-------------------|
| A+ | 90-100 | 10 | Outstanding |
| A | 80-89 | 9 | Excellent |
| B+ | 70-79 | 8 | Very Good |
| B | 60-69 | 7 | Good |
| C+ | 50-59 | 6 | Above Average |
| C | 40-49 | 5 | Average (Pass) |
| D | 30-39 | 4 | Below Average |
| F | 0-29 | 0 | Fail |

### 1.4 Subject Credits

| Subject | Credits |
|---------|---------|
| Mathematics | 4 |
| Physics | 4 |
| Chemistry | 4 |
| Biology | 3 |
| Computer Science | 4 |
| English | 3 |
| History | 3 |
| Economics | 3 |

---

## 2. Derived Fields (Added During Cleaning)

### 2.1 Performance Categories

| Field | Type | Values | Logic |
|-------|------|--------|-------|
| `passed` | BOOLEAN | True/False | `marks >= 40` |
| `performance_category` | VARCHAR(20) | 7 categories | Based on marks ranges |
| `attendance_category` | VARCHAR(20) | 5 categories | Based on attendance % |

**Performance Categories**:
| Category | Marks Range |
|----------|-------------|
| Excellent | 90-100 |
| Very Good | 80-89 |
| Good | 70-79 |
| Average | 60-69 |
| Below Average | 50-59 |
| Needs Improvement | 40-49 |
| Critical | 0-39 |

**Attendance Categories**:
| Category | Attendance % |
|----------|--------------|
| Excellent | 90-100 |
| Good | 80-89 |
| Average | 70-79 |
| Below Average | 60-69 |
| Poor | 0-59 |

---

## 3. Summary Tables

### 3.1 Student Summary (`student_summary.csv`)

| Field | Type | Description |
|-------|------|-------------|
| `student_id` | VARCHAR(10) | Unique student ID |
| `student_name` | VARCHAR(50) | Student name |
| `department` | VARCHAR(20) | Department |
| `section` | CHAR(1) | Section |
| `total_subjects` | INT | Total subject records |
| `avg_marks` | FLOAT | Mean marks across all subjects |
| `total_credits` | INT | Sum of credits |
| `weighted_gpa` | FLOAT | Credit-weighted GPA |
| `avg_attendance` | FLOAT | Mean attendance % |
| `semesters_completed` | INT | Max semester completed |

### 3.2 Subject Summary (`subject_summary.csv`)

| Field | Type | Description |
|-------|------|-------------|
| `subject` | VARCHAR(30) | Subject name |
| `avg_marks` | FLOAT | Mean marks |
| `median_marks` | FLOAT | Median marks |
| `std_marks` | FLOAT | Standard deviation |
| `min_marks` | INT | Minimum marks |
| `max_marks` | INT | Maximum marks |
| `pass_rate` | FLOAT | Pass percentage |
| `grade_distribution` | JSON | Grade counts |

### 3.3 Semester Summary (`semester_summary.csv`)

| Field | Type | Description |
|-------|------|-------------|
| `academic_year` | VARCHAR(10) | Academic year |
| `semester` | INT | Semester number |
| `semester_label` | VARCHAR(10) | Semester label |
| `students` | INT | Unique students |
| `avg_marks` | FLOAT | Mean marks |
| `avg_attendance` | FLOAT | Mean attendance % |
| `total_subjects` | INT | Subject records |

### 3.4 Department Summary (`department_summary.csv`)

| Field | Type | Description |
|-------|------|-------------|
| `department` | VARCHAR(20) | Department name |
| `students` | INT | Unique students |
| `avg_marks` | FLOAT | Mean marks |
| `avg_attendance` | FLOAT | Mean attendance % |

---

## 4. Analysis Output Tables

### 4.1 NumPy Analysis Outputs

| File | Description |
|------|-------------|
| `numpy_subject_stats.csv` | Subject-wise descriptive statistics |
| `numpy_semester_stats.csv` | Semester-wise statistics |
| `numpy_dept_stats.csv` | Department-wise statistics |
| `numpy_student_performance.csv` | Per-student performance metrics |
| `numpy_grade_distribution.csv` | Overall grade distribution |

### 4.2 Pandas Analysis Outputs

| File | Description |
|------|-------------|
| `student_performance.csv` | Aggregated student metrics |
| `subject_performance.csv` | Aggregated subject metrics |
| `semester_performance.csv` | Aggregated semester metrics |
| `department_performance.csv` | Aggregated department metrics |
| `grade_analysis_overall.csv` | Overall grade distribution |
| `grade_analysis_by_subject_pct.csv` | Grade % by subject |
| `grade_analysis_by_semester_pct.csv` | Grade % by semester |
| `grade_analysis_by_department_pct.csv` | Grade % by department |

### 4.3 Risk Analysis Output

| Field | Type | Description |
|-------|------|-------------|
| `student_id` | VARCHAR(10) | Student ID |
| `student_name` | VARCHAR(50) | Student name |
| `department` | VARCHAR(20) | Department |
| `section` | CHAR(1) | Section |
| `avg_marks` | FLOAT | Average marks |
| `avg_attendance` | FLOAT | Average attendance |
| `pass_rate` | FLOAT | Pass rate % |
| `risk_category` | VARCHAR(30) | Risk classification |
| `risk_score` | FLOAT | Composite risk score (0-100) |

**Risk Categories**:
- 🟢 On Track
- 🟡 Attendance Risk
- 🟠 Academic Risk
- 🔴 High Risk

---

## 5. Visualization Outputs

### 5.1 Figure Files (`reports/figures/*.png`)

| File | Description |
|------|-------------|
| `grade_distribution_bar.png` | Grade distribution bar chart |
| `grade_distribution_pie.png` | Grade distribution pie chart |
| `subject_performance_bar.png` | Avg marks by subject (horizontal bar) |
| `subject_performance_box.png` | Marks distribution by subject (box plot) |
| `attendance_histogram.png` | Attendance distribution histogram |
| `attendance_vs_marks_scatter.png` | Attendance vs marks correlation |
| `semester_trends.png` | 2×2 semester trend charts |
| `department_comparison.png` | 1×3 department comparison |
| `correlation_heatmap.png` | Correlation matrix heatmap |
| `grade_heatmap_by_subject.png` | Grade % by subject heatmap |
| `top_10_students.png` | Top 10 students bar chart |
| `at_risk_students_10.png` | Bottom 10 students risk chart |
| `marks_distribution_by_grade.png` | Violin plot by grade |
| `subject_attendance_heatmap.png` | Attendance by subject & semester |
| `dashboard_summary.png` | Comprehensive dashboard summary |
| `radar_STU####.png` | Individual student radar charts |

---

## 6. Data Quality Rules

### 6.1 Validation Rules

| Rule | Field | Condition | Action |
|------|-------|-----------|--------|
| R1 | marks | 0 ≤ marks ≤ 100 | Clip to bounds |
| R2 | attendance_percentage | 0 ≤ attendance ≤ 100 | Clip to bounds |
| R3 | grade | Consistent with marks | Auto-correct |
| R4 | grade_point | Consistent with grade | Auto-correct |
| R5 | attended_classes | 0 ≤ attended ≤ total_classes | Validate |
| R6 | student_id | Unique per student | Enforce |
| R7 | No missing values | All fields | Impute/Remove |
| R8 | No duplicates | Entire row | Remove |

### 6.2 Outlier Detection

| Field | Method | Threshold |
|-------|--------|-----------|
| marks | IQR (1.5×) | Q1-1.5IQR to Q3+1.5IQR |
| attendance_percentage | IQR (1.5×) | Q1-1.5IQR to Q3+1.5IQR |

---

## 7. Data Lineage

```
Raw Data Generation
       │
       ▼
Data Cleaning Pipeline
       │
       ├──▶ student_records_cleaned.csv
       │
       ├──▶ NumPy Analysis ──▶ numpy_*.csv
       │
       ├──▶ Pandas Analysis ──▶ *_performance.csv, grade_analysis_*.csv
       │
       └──▶ Visualizations ──▶ reports/figures/*.png
```

---

## 8. Sample Queries

### 8.1 Top 5 Students Overall
```sql
SELECT student_id, student_name, AVG(marks) as avg_marks
FROM student_records_cleaned
GROUP BY student_id, student_name
ORDER BY avg_marks DESC
LIMIT 5;
```

### 8.2 Subject with Lowest Pass Rate
```sql
SELECT subject, AVG(CASE WHEN marks >= 40 THEN 1 ELSE 0 END) * 100 as pass_rate
FROM student_records_cleaned
GROUP BY subject
ORDER BY pass_rate ASC
LIMIT 1;
```

### 8.3 Students Below 75% Attendance
```sql
SELECT DISTINCT student_id, student_name, AVG(attendance_percentage) as avg_att
FROM student_records_cleaned
GROUP BY student_id, student_name
HAVING avg_att < 75
ORDER BY avg_att ASC;
```

### 8.4 Department-wise Average GPA
```sql
SELECT department, AVG(grade_point) as avg_gpa
FROM student_records_cleaned
GROUP BY department
ORDER BY avg_gpa DESC;
```

---

*Data Dictionary v1.0 - Academic Performance Analytics Dashboard*