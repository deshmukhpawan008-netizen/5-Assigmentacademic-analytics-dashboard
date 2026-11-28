# API Reference

## Academic Performance Analytics Dashboard

### Version: 1.0

---

## 1. Module: generate_data

### 1.1 `generate_student_records()`
Generate synthetic student academic records.

```python
def generate_student_records() -> pd.DataFrame:
    """
    Generate complete synthetic student dataset.
    
    Returns:
        pd.DataFrame: DataFrame with columns:
            - student_id, student_name, department, section
            - admission_year, semester, semester_label, academic_year
            - subject, credits, marks, grade, grade_point
            - total_classes, attended_classes, attendance_percentage
    
    Example:
        >>> df = generate_student_records()
        >>> print(df.shape)
        (6400, 17)
    """
```

### 1.2 `generate_summary_tables(df)`
Generate aggregated summary tables from raw data.

```python
def generate_summary_tables(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Generate summary tables for dashboard loading.
    
    Args:
        df: Raw student records DataFrame
        
    Returns:
        Tuple of (student_summary, subject_summary, semester_summary, dept_summary)
    """
```

---

## 2. Module: data_cleaning

### 2.1 `DataCleaner` Class
Comprehensive data cleaning pipeline.

```python
class DataCleaner:
    def __init__(self, df: pd.DataFrame):
        """Initialize with DataFrame to clean."""
        self.df = df.copy()
        self.cleaning_log = []
    
    def inspect_data(self) -> Dict[str, Any]:
        """Perform initial data inspection."""
    
    def handle_missing_values(self, strategy: str = 'median') -> 'DataCleaner':
        """Handle missing values in numeric and categorical columns."""
    
    def remove_duplicates(self) -> 'DataCleaner':
        """Remove duplicate rows."""
    
    def validate_marks(self) -> 'DataCleaner':
        """Validate and correct marks values (0-100)."""
    
    def validate_attendance(self) -> 'DataCleaner':
        """Validate and correct attendance percentages (0-100)."""
    
    def validate_grades(self) -> 'DataCleaner':
        """Validate and correct grades based on marks."""
    
    def validate_grade_points(self) -> 'DataCleaner':
        """Validate and correct grade points."""
    
    def handle_outliers(self, method: str = 'iqr', columns: list = None) -> 'DataCleaner':
        """Handle outliers using IQR or Z-score method."""
    
    def fix_data_types(self) -> 'DataCleaner':
        """Ensure correct data types."""
    
    def add_derived_columns(self) -> 'DataCleaner':
        """Add derived columns: passed, performance_category, attendance_category."""
    
    def get_cleaned_data(self) -> pd.DataFrame:
        """Return cleaned DataFrame."""
    
    def get_cleaning_report(self) -> pd.DataFrame:
        """Return cleaning log as DataFrame."""
    
    def run_full_pipeline(self) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """Run complete cleaning pipeline."""
```

### 2.2 `clean_student_data()` Function
Convenience function for one-step cleaning.

```python
def clean_student_data(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Clean student data using full pipeline.
    
    Args:
        df: Raw student DataFrame
        
    Returns:
        Tuple of (cleaned_df, cleaning_report)
    """
```

---

## 3. Module: numpy_analysis

### 3.1 `NumPyAnalyzer` Class
NumPy-based statistical analysis.

```python
class NumPyAnalyzer:
    def __init__(self, df: pd.DataFrame):
        """Initialize with student DataFrame."""
    
    def basic_statistics(self, column: str = 'marks') -> Dict[str, float]:
        """
        Compute descriptive statistics using NumPy.
        
        Returns dict with: count, mean, median, std, var, min, max, 
        range, q1, q3, iqr, skewness, kurtosis, cv
        """
    
    def subject_wise_statistics(self) -> pd.DataFrame:
        """Statistics per subject."""
    
    def semester_wise_statistics(self) -> pd.DataFrame:
        """Statistics per semester."""
    
    def department_wise_statistics(self) -> pd.DataFrame:
        """Statistics per department."""
    
    def student_performance_stats(self) -> pd.DataFrame:
        """Per-student performance with weighted GPA."""
    
    def top_performers(self, n: int = 10, by: str = 'mean_marks') -> pd.DataFrame:
        """Top N performers."""
    
    def bottom_performers(self, n: int = 10, by: str = 'mean_marks') -> pd.DataFrame:
        """Bottom N performers (need support)."""
    
    def grade_distribution(self) -> pd.DataFrame:
        """Grade distribution counts and percentages."""
    
    def attendance_statistics(self) -> Dict[str, float]:
        """Attendance descriptive statistics."""
    
    def correlation_analysis(self) -> pd.DataFrame:
        """Correlation matrix for numeric columns."""
    
    def percentile_analysis(self, column: str = 'marks', 
                           percentiles: List[int] = None) -> Dict[int, float]:
        """Compute specified percentiles."""
    
    def outlier_detection_iqr(self, column: str = 'marks') -> Dict[str, Any]:
        """Detect outliers using IQR method."""
    
    def z_score_normalization(self, column: str = 'marks') -> np.ndarray:
        """Compute Z-scores."""
    
    def min_max_normalization(self, column: str = 'marks') -> np.ndarray:
        """Compute Min-Max normalization."""
    
    def run_full_analysis(self) -> Dict[str, Any]:
        """Run complete analysis pipeline."""
    
    def get_results_summary(self) -> pd.DataFrame:
        """Summary of all analysis results."""
```

### 3.2 `analyze_with_numpy()` Function
Convenience function.

```python
def analyze_with_numpy(df: pd.DataFrame) -> Dict[str, Any]:
    """Run full NumPy analysis and return results."""
```

---

## 4. Module: pandas_analysis

### 4.1 `PandasAnalyzer` Class
Pandas-based data manipulation and analysis.

```python
class PandasAnalyzer:
    def __init__(self, df: pd.DataFrame):
        """Initialize with student DataFrame."""
    
    def data_inspection(self) -> Dict[str, Any]:
        """Comprehensive data inspection."""
    
    def filter_students(self, 
                       department: Optional[str] = None,
                       semester: Optional[int] = None,
                       min_marks: Optional[float] = None,
                       max_marks: Optional[float] = None,
                       grade: Optional[str] = None,
                       attendance_threshold: Optional[float] = None) -> pd.DataFrame:
        """Filter students by multiple criteria."""
    
    def sort_students(self, 
                     by: str = 'marks',
                     ascending: bool = False,
                     department: Optional[str] = None) -> pd.DataFrame:
        """Sort students by column."""
    
    def group_by_subject(self) -> pd.DataFrame:
        """Aggregate statistics by subject."""
    
    def group_by_student(self) -> pd.DataFrame:
        """Aggregate statistics by student."""
    
    def group_by_semester(self) -> pd.DataFrame:
        """Aggregate statistics by semester."""
    
    def group_by_department(self) -> pd.DataFrame:
        """Aggregate statistics by department."""
    
    def grade_analysis(self) -> Dict[str, pd.DataFrame]:
        """Comprehensive grade analysis."""
    
    def attendance_analysis(self) -> Dict[str, Any]:
        """Comprehensive attendance analysis."""
    
    def subject_performance_analysis(self) -> Dict[str, pd.DataFrame]:
        """Subject performance with rankings."""
    
    def student_risk_analysis(self, 
                             marks_threshold: float = 50,
                             attendance_threshold: float = 75) -> pd.DataFrame:
        """Identify at-risk students."""
    
    def correlation_matrix(self, method: str = 'pearson') -> pd.DataFrame:
        """Correlation matrix for numeric columns."""
    
    def pivot_analysis(self) -> Dict[str, pd.DataFrame]:
        """Pivot tables for multi-dimensional analysis."""
    
    def time_series_analysis(self) -> pd.DataFrame:
        """Semester trend analysis."""
    
    def export_analysis_report(self, output_dir: str = '../reports') -> Dict[str, str]:
        """Export all results to CSV files."""
    
    def run_full_analysis(self) -> Dict[str, Any]:
        """Run complete analysis pipeline."""
```

### 4.2 `analyze_with_pandas()` Function
Convenience function.

```python
def analyze_with_pandas(df: pd.DataFrame) -> Dict[str, Any]:
    """Run full Pandas analysis and return results."""
```

---

## 5. Module: visualizations

### 5.1 `Visualizer` Class
Matplotlib/Seaborn visualization generator.

```python
class Visualizer:
    def __init__(self, df: pd.DataFrame, output_dir: str = '../reports/figures'):
        """Initialize with DataFrame and output directory."""
    
    def save_figure(self, name: str, dpi: int = 300, bbox_inches: str = 'tight'):
        """Save current figure to file."""
    
    # Grade Visualizations
    def grade_distribution_bar(self) -> plt.Figure:
        """Bar chart of grade distribution."""
    
    def grade_distribution_pie(self) -> plt.Figure:
        """Pie chart of grade distribution."""
    
    # Subject Visualizations
    def subject_performance_bar(self) -> plt.Figure:
        """Average marks by subject (horizontal bar)."""
    
    def subject_performance_box(self) -> plt.Figure:
        """Marks distribution by subject (box plot)."""
    
    # Attendance Visualizations
    def attendance_histogram(self) -> plt.Figure:
        """Attendance distribution histogram."""
    
    def attendance_vs_marks_scatter(self) -> plt.Figure:
        """Attendance vs marks scatter with regression."""
    
    # Trend Visualizations
    def semester_trend_line(self) -> plt.Figure:
        """Semester-wise trends (2x2 subplots)."""
    
    def department_comparison(self) -> plt.Figure:
        """Department comparison (1x3 subplots)."""
    
    # Correlation Visualizations
    def correlation_heatmap(self) -> plt.Figure:
        """Correlation matrix heatmap."""
    
    def grade_heatmap_by_subject(self) -> plt.Figure:
        """Grade distribution by subject heatmap."""
    
    # Student Visualizations
    def top_students_chart(self, n: int = 10) -> plt.Figure:
        """Top N students horizontal bar chart."""
    
    def at_risk_students_chart(self, n: int = 10) -> plt.Figure:
        """At-risk students chart."""
    
    def marks_distribution_by_grade(self) -> plt.Figure:
        """Violin plot of marks by grade."""
    
    def subject_attendance_heatmap(self) -> plt.Figure:
        """Attendance by subject and semester heatmap."""
    
    # Individual Visualizations
    def performance_radar(self, student_id: str) -> plt.Figure:
        """Radar chart for individual student."""
    
    # Composite
    def create_dashboard_summary(self) -> plt.Figure:
        """Comprehensive dashboard summary figure."""
    
    def generate_all_visualizations(self) -> Dict[str, str]:
        """Generate all standard visualizations."""
```

### 5.2 `create_visualizations()` Function
Convenience function.

```python
def create_visualizations(df: pd.DataFrame, output_dir: str = '../reports/figures') -> Dict[str, str]:
    """Create all visualizations and return file paths."""
```

---

## 6. Dashboard Module: dashboard.app

### 6.1 Main Functions

```python
def load_data() -> pd.DataFrame:
    """Load and cache student data."""

def get_summary_stats(df: pd.DataFrame) -> Dict[str, Any]:
    """Calculate summary statistics for metric cards."""

def render_metric_cards(stats: Dict[str, Any]):
    """Render top metric cards."""

def render_overview_tab(df: pd.DataFrame):
    """Render Overview tab content."""

def render_student_analysis_tab(df: pd.DataFrame):
    """Render Student Analysis tab content."""

def render_subject_analysis_tab(df: pd.DataFrame):
    """Render Subject Analysis tab content."""

def render_department_analysis_tab(df: pd.DataFrame):
    """Render Department Analysis tab content."""

def render_attendance_analysis_tab(df: pd.DataFrame):
    """Render Attendance Analysis tab content."""

def render_risk_analysis_tab(df: pd.DataFrame):
    """Render Risk Analysis tab content."""

def render_reports_tab(df: pd.DataFrame):
    """Render Reports tab content."""

def main():
    """Main dashboard entry point."""
```

---

## 7. Usage Examples

### 7.1 Complete Analysis Pipeline
```python
import pandas as pd
from src.generate_data import generate_student_records
from src.data_cleaning import clean_student_data
from src.numpy_analysis import analyze_with_numpy
from src.pandas_analysis import analyze_with_pandas
from src.visualizations import create_visualizations

# Generate data
df = generate_student_records()

# Clean data
cleaned_df, report = clean_student_data(df)

# Run analyses
numpy_results = analyze_with_numpy(cleaned_df)
pandas_results = analyze_with_pandas(cleaned_df)

# Generate visualizations
figures = create_visualizations(cleaned_df)

print("Analysis complete!")
```

### 7.2 Custom Analysis
```python
from src.pandas_analysis import PandasAnalyzer
from src.numpy_analysis import NumPyAnalyzer

analyzer = PandasAnalyzer(df)

# Custom filter
high_performers = analyzer.filter_students(min_marks=85, department='Science')

# Custom aggregation
custom_stats = df.groupby(['department', 'subject']).agg(
    avg_marks=('marks', 'mean'),
    pass_rate=('marks', lambda x: (x >= 40).mean() * 100)
).round(2)

# Risk analysis with custom thresholds
risk = analyzer.student_risk_analysis(marks_threshold=60, attendance_threshold=80)
```

### 7.3 Programmatic Dashboard Data Access
```python
from dashboard.app import load_data, get_summary_stats

# Get data for external use
df = load_data()
stats = get_summary_stats(df)

print(f"Total Students: {stats['total_students']}")
print(f"Average Marks: {stats['avg_marks']:.1f}")
```

---

## 8. Configuration Constants

### 8.1 Grade Scale (generate_data.py)
```python
GRADE_SCALE = {
    'A+': (90, 100), 'A': (80, 89), 'B+': (70, 79), 'B': (60, 69),
    'C+': (50, 59), 'C': (40, 49), 'D': (30, 39), 'F': (0, 29)
}

GRADE_POINTS = {
    'A+': 10, 'A': 9, 'B+': 8, 'B': 7, 'C+': 6, 'C': 5, 'D': 4, 'F': 0
}
```

### 8.2 Subject Credits
```python
SUBJECT_CREDITS = {
    'Mathematics': 4, 'Physics': 4, 'Chemistry': 4, 'Biology': 3,
    'Computer Science': 4, 'English': 3, 'History': 3, 'Economics': 3
}
```

### 8.3 Color Palettes
```python
GRADE_COLORS = {
    'A+': '#1a9641', 'A': '#4daf4a', 'B+': '#98df8a', 'B': '#a6d96a',
    'C+': '#fee08b', 'C': '#fdae61', 'D': '#f46d43', 'F': '#d73027'
}

DEPT_COLORS = {
    'Science': '#1f77b4', 'Engineering': '#ff7f0e', 
    'Arts': '#2ca02c', 'Commerce': '#d62728'
}
```

---

## 9. Error Handling

### 9.1 Common Exceptions
| Exception | Module | Cause |
|-----------|--------|-------|
| `FileNotFoundError` | All | Data file missing |
| `KeyError` | Analysis | Column not found |
| `ValueError` | Cleaning | Invalid data values |
| `MemoryError` | Generation | Dataset too large |

### 9.2 Best Practices
```python
# Always handle missing data
try:
    df = pd.read_csv('data/student_records_cleaned.csv')
except FileNotFoundError:
    # Generate if missing
    from src.generate_data import generate_student_records
    df = generate_student_records()

# Validate before analysis
if df.empty:
    raise ValueError("No data available for analysis")

# Check required columns
required = ['student_id', 'marks', 'attendance_percentage']
missing = [c for c in required if c not in df.columns]
if missing:
    raise KeyError(f"Missing required columns: {missing}")
```

---

## 10. Version Compatibility

| Component | Minimum Version | Tested Version |
|-----------|-----------------|----------------|
| Python | 3.8 | 3.10 |
| NumPy | 1.24 | 1.26 |
| Pandas | 2.0 | 2.2 |
| Matplotlib | 3.7 | 3.8 |
| Seaborn | 0.12 | 0.13 |
| Plotly | 5.15 | 5.20 |
| Streamlit | 1.25 | 1.30 |

---

*API Reference v1.0 - Academic Performance Analytics Dashboard*