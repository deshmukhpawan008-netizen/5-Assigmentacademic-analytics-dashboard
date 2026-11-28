# Technical Documentation

## Academic Performance Analytics Dashboard

### Version: 1.0
### Date: November 2026

---

## 1. System Architecture

### 1.1 Overview
The Academic Performance Analytics Dashboard follows a modular architecture with clear separation of concerns:

```
┌─────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │   Streamlit  │  │   Jupyter    │  │   Static HTML    │  │
│  │   Dashboard  │  │   Notebooks  │  │   Reports        │  │
│  └──────────────┘  └──────────────┘  └──────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                     BUSINESS LOGIC LAYER                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │  NumPy       │  │  Pandas      │  │  Visualization   │  │
│  │  Analysis    │  │  Analysis    │  │  Engine          │  │
│  └──────────────┘  └──────────────┘  └──────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      DATA LAYER                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │  Data        │  │  Data        │  │  Data Storage    │  │
│  │  Generation  │  │  Cleaning    │  │  (CSV/Excel)     │  │
│  └──────────────┘  └──────────────┘  └──────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### 1.2 Module Descriptions

| Module | Purpose | Key Classes/Functions |
|--------|---------|----------------------|
| `generate_data.py` | Synthetic data generation | `generate_student_records()`, `generate_summary_tables()` |
| `data_cleaning.py` | Data validation & cleaning | `DataCleaner` class, `clean_student_data()` |
| `numpy_analysis.py` | Statistical computations | `NumPyAnalyzer` class |
| `pandas_analysis.py` | Data manipulation & aggregation | `PandasAnalyzer` class |
| `visualizations.py` | Chart generation | `Visualizer` class |
| `dashboard/app.py` | Interactive web dashboard | Streamlit application |

---

## 2. Data Model

### 2.1 Entity Relationship Diagram

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│   Student   │───────│  Enrollment │───────│  Subject    │
├─────────────┤       ├─────────────┤       ├─────────────┤
│ student_id  │       │ student_id  │       │ subject_id  │
│ name        │       │ subject_id  │       │ name        │
│ department  │       │ semester    │       │ credits     │
│ section     │       │ marks       │       │ difficulty  │
│ admission_yr│       │ grade       │       └─────────────┘
└─────────────┘       │ grade_point │              │
                      │ attendance  │              ▼
                      └─────────────┘       ┌─────────────┐
                                            │  Semester   │
                                            ├─────────────┤
                                            │ semester_id │
                                            │ label       │
                                            │ academic_yr │
                                            └─────────────┘
```

### 2.2 Data Schema

#### Student Records Table (Fact Table)
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| student_id | VARCHAR(10) | PK, NOT NULL | Unique identifier (STU0001-STU0200) |
| student_name | VARCHAR(50) | NOT NULL | Full name |
| department | VARCHAR(20) | NOT NULL, FK | Science/Engineering/Arts/Commerce |
| section | CHAR(1) | NOT NULL | A/B/C/D |
| admission_year | INT | NOT NULL | 2022-2024 |
| semester | INT | NOT NULL | 1-4 |
| semester_label | VARCHAR(10) | NOT NULL | Sem 1, Sem 2, etc. |
| academic_year | VARCHAR(10) | NOT NULL | 2023-24 format |
| subject | VARCHAR(30) | NOT NULL, FK | Subject name |
| credits | INT | NOT NULL | 3-4 credits |
| marks | INT | NOT NULL, CHECK(0-100) | Numerical score |
| grade | CHAR(2) | NOT NULL | A+, A, B+, B, C+, C, D, F |
| grade_point | INT | NOT NULL | 10, 9, 8, 7, 6, 5, 4, 0 |
| total_classes | INT | NOT NULL | 80-120 |
| attended_classes | INT | NOT NULL | ≤ total_classes |
| attendance_percentage | FLOAT | NOT NULL, CHECK(0-100) | Calculated field |

#### Grade Scale Reference
| Grade | Marks Range | Grade Points | Description |
|-------|-------------|--------------|-------------|
| A+ | 90-100 | 10 | Outstanding |
| A | 80-89 | 9 | Excellent |
| B+ | 70-79 | 8 | Very Good |
| B | 60-69 | 7 | Good |
| C+ | 50-59 | 6 | Above Average |
| C | 40-49 | 5 | Average |
| D | 30-39 | 4 | Below Average |
| F | 0-29 | 0 | Fail |

---

## 3. Algorithms & Methodologies

### 3.1 Data Generation Algorithm

```python
def generate_student_records():
    """
    Generates realistic student data with correlated attributes.
    
    Algorithm:
    1. Generate N student IDs and names
    2. Assign department (weighted probabilities)
    3. For each semester up to current:
       a. Generate attendance (normal distribution, μ=85, σ=10)
       b. For each subject:
          i. Calculate base performance (student ability + subject difficulty)
          ii. Generate marks (normal distribution around base)
          iii. Assign grade based on marks
          iv. Calculate grade points
    4. Return compiled DataFrame
    """
```

**Key Features:**
- Student ability follows normal distribution
- Subject difficulty offsets applied
- Attendance correlated across subjects per semester
- Grade consistency enforced

### 3.2 Data Cleaning Pipeline

```python
class DataCleaner:
    """
    Multi-stage cleaning pipeline:
    
    1. INSPECTION: Profile data (types, missing, duplicates, stats)
    2. MISSING VALUES: Median imputation (numeric), Mode (categorical)
    3. DEDUPLICATION: Remove exact duplicate rows
    4. VALIDATION: 
       - Marks ∈ [0, 100]
       - Attendance ∈ [0, 100]
       - Grade ↔ Marks consistency
       - Grade Point ↔ Grade consistency
    5. OUTLIER HANDLING: IQR-based capping (1.5×IQR)
    6. TYPE CORRECTION: Enforce schema types
    7. FEATURE ENGINEERING: Derived columns
       - passed (boolean)
       - performance_category (7 levels)
       - attendance_category (5 levels)
    """
```

### 3.3 NumPy Statistical Methods

#### Descriptive Statistics
- **Mean**: `μ = Σxᵢ / n`
- **Median**: Middle value of sorted array
- **Standard Deviation**: `σ = √(Σ(xᵢ - μ)² / (n-1))`
- **Skewness**: `g₁ = n/((n-1)(n-2)) × Σ((xᵢ-μ)/σ)³`
- **Kurtosis**: Excess kurtosis calculation

#### Outlier Detection (IQR Method)
```
Q1 = 25th percentile
Q3 = 75th percentile
IQR = Q3 - Q1
Lower Bound = Q1 - 1.5 × IQR
Upper Bound = Q3 + 1.5 × IQR
Outliers: x < Lower Bound OR x > Upper Bound
```

#### Normalization
- **Z-Score**: `z = (x - μ) / σ`
- **Min-Max**: `x' = (x - min) / (max - min)`

#### Correlation (Pearson)
```
r = Σ((xᵢ - x̄)(yᵢ - ȳ)) / √(Σ(xᵢ - x̄)² × Σ(yᵢ - ȳ)²)
```

### 3.4 Pandas Aggregation Strategies

| Analysis | GroupBy Keys | Aggregations |
|----------|--------------|--------------|
| Subject Performance | subject | mean, median, std, min, max, pass_rate |
| Student Performance | student_id, name, dept | mean, weighted_gpa, attendance, pass_rate |
| Semester Trends | academic_year, semester | mean, trends (diff) |
| Department Comparison | department | mean, pass_rate, student_count |

### 3.5 Risk Assessment Algorithm

```python
def calculate_risk_score(student):
    """
    Composite risk score (0-100, higher = more risk)
    
    Risk Score = 0.6 × (100 - avg_marks) + 0.4 × (100 - avg_attendance)
    
    Categories:
    - High Risk: marks < 50 AND attendance < 75%
    - Academic Risk: marks < 50 AND attendance ≥ 75%
    - Attendance Risk: marks ≥ 50 AND attendance < 75%
    - On Track: marks ≥ 50 AND attendance ≥ 75%
    """
```

---

## 4. Visualization Specifications

### 4.1 Chart Types & Usage

| Chart | Library | Purpose | Key Features |
|-------|---------|---------|--------------|
| Bar Chart | Matplotlib/Plotly | Categorical comparisons | Value labels, color coding |
| Pie Chart | Matplotlib/Plotly | Proportional distributions | Percentage labels, legends |
| Box Plot | Seaborn | Distribution analysis | Quartiles, outliers, mean markers |
| Histogram | Matplotlib/Plotly | Frequency distribution | Threshold lines, stats annotation |
| Scatter Plot | Matplotlib/Plotly | Correlation analysis | Regression line, color encoding |
| Line Chart | Matplotlib/Plotly | Time series trends | Multi-series, dual axis |
| Heatmap | Seaborn | Matrix visualization | Annotations, diverging colormap |
| Violin Plot | Seaborn | Distribution comparison | Density + box plot hybrid |
| Radar Chart | Plotly | Multi-dimensional profiles | Normalized axes, fill areas |

### 4.2 Color Schemes

**Grade Colors (Diverging Green-Red):**
- A+: #1a9641 (Dark Green)
- A: #4daf4a (Green)
- B+: #98df8a (Light Green)
- B: #a6d96a (Yellow-Green)
- C+: #fee08b (Light Yellow)
- C: #fdae61 (Orange)
- D: #f46d43 (Red-Orange)
- F: #d73027 (Dark Red)

**Department Colors (Qualitative):**
- Science: #1f77b4 (Blue)
- Engineering: #ff7f0e (Orange)
- Arts: #2ca02c (Green)
- Commerce: #d62728 (Red)

---

## 5. Dashboard Architecture

### 5.1 Streamlit App Structure

```python
def main():
    # 1. Page Configuration
    st.set_page_config(...)
    
    # 2. Custom CSS Styling
    st.markdown(custom_css, unsafe_allow_html=True)
    
    # 3. Data Loading (Cached)
    df = load_data()
    
    # 4. Sidebar Filters
    filters = render_sidebar(df)
    
    # 5. Apply Filters
    filtered_df = apply_filters(df, filters)
    
    # 6. Metric Cards
    render_metric_cards(stats)
    
    # 7. Tabbed Interface
    tabs = st.tabs([...])
    with tabs[0]: render_overview_tab(filtered_df)
    with tabs[1]: render_student_analysis_tab(filtered_df)
    # ... etc
```

### 5.2 State Management

- **Data Caching**: `@st.cache_data` for data loading
- **Filter State**: Sidebar widgets maintain filter state
- **Session State**: Used for cross-tab interactions

### 5.3 Plotly Integration

All interactive charts use Plotly for:
- Hover tooltips
- Zoom/pan capabilities
- Legend interaction
- Responsive resizing
- Export functionality

---

## 6. Performance Considerations

### 6.1 Data Loading Optimization
- CSV parsing with explicit dtypes
- `@st.cache_data` prevents reload on interaction
- Columnar operations preferred over row iteration

### 6.2 Computation Efficiency
- Vectorized NumPy operations
- Pandas GroupBy with optimized aggregations
- Pre-computed summary tables for dashboard

### 6.3 Memory Management
- `float32` for large numeric arrays where precision allows
- Categorical dtype for repeated strings
- Chunked processing for large exports

---

## 7. Testing Strategy

### 7.1 Unit Tests

```python
# tests/test_data_cleaning.py
def test_missing_value_handling():
    df = pd.DataFrame({'marks': [80, None, 90]})
    cleaner = DataCleaner(df)
    cleaned = cleaner.handle_missing_values().get_cleaned_data()
    assert cleaned['marks'].isnull().sum() == 0

def test_grade_consistency():
    df = pd.DataFrame({'marks': [95], 'grade': ['B']})  # Inconsistent
    cleaner = DataCleaner(df)
    cleaned = cleaner.validate_grades().get_cleaned_data()
    assert cleaned['grade'].iloc[0] == 'A+'
```

### 7.2 Integration Tests
- End-to-end data pipeline
- Dashboard rendering with sample data
- Export functionality verification

### 7.3 Test Coverage Targets
- Data cleaning: 90%+
- Analysis modules: 85%+
- Dashboard components: 80%+

---

## 8. Deployment Guide

### 8.1 Local Development
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Generate data
python src/generate_data.py

# Run tests
pytest tests/

# Start dashboard
streamlit run dashboard/app.py
```

### 8.2 Production Deployment (Streamlit Cloud)
1. Push to GitHub repository
2. Connect to Streamlit Cloud
3. Set main file: `dashboard/app.py`
4. Add requirements.txt
5. Deploy

### 8.3 Docker Deployment
```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
RUN python src/generate_data.py

EXPOSE 8501
CMD ["streamlit", "run", "dashboard/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

---

## 9. Configuration

### 9.1 Environment Variables
| Variable | Default | Description |
|----------|---------|-------------|
| `DATA_DIR` | `./data` | Data directory path |
| `REPORTS_DIR` | `./reports` | Reports output directory |
| `LOG_LEVEL` | `INFO` | Logging level |

### 9.2 Customizable Parameters (generate_data.py)
| Parameter | Default | Description |
|-----------|---------|-------------|
| `N_STUDENTS` | 200 | Number of students |
| `N_SUBJECTS` | 8 | Number of subjects |
| `N_SEMESTERS` | 4 | Number of semesters |

---

## 10. Troubleshooting

### 10.1 Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| `ModuleNotFoundError` | Dependencies not installed | Run `pip install -r requirements.txt` |
| Empty dashboard | Data not generated | Run `python src/generate_data.py` |
| Slow dashboard | Large dataset | Reduce `N_STUDENTS` or enable caching |
| Plotly charts not rendering | Browser cache | Hard refresh (Ctrl+Shift+R) |

### 10.2 Debug Mode
```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Streamlit debug
streamlit run dashboard/app.py --logger.level=debug
```

---

## 11. API Reference

### 11.1 DataCleaner Class
```python
cleaner = DataCleaner(df)
cleaned_df, report = cleaner.run_full_pipeline()
# Or step by step:
cleaner.handle_missing_values()
cleaner.validate_marks()
# ...
```

### 11.2 NumPyAnalyzer Class
```python
analyzer = NumPyAnalyzer(df)
stats = analyzer.basic_statistics('marks')
subject_stats = analyzer.subject_wise_statistics()
top_10 = analyzer.top_performers(10)
results = analyzer.run_full_analysis()
```

### 11.3 PandasAnalyzer Class
```python
analyzer = PandasAnalyzer(df)
inspection = analyzer.data_inspection()
subject_agg = analyzer.group_by_subject()
risk = analyzer.student_risk_analysis()
exported = analyzer.export_analysis_report()
```

### 11.4 Visualizer Class
```python
viz = Visualizer(df, output_dir='./figures')
fig = viz.grade_distribution_bar()
fig = viz.create_dashboard_summary()
figures = viz.generate_all_visualizations()
```

---

## 12. Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | Nov 2026 | Initial release with all core features |

---

*Technical Documentation v1.0 - Academic Performance Analytics Dashboard*