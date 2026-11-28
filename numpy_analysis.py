"""
NumPy Analysis Module
Performs numerical computations using NumPy for academic performance analytics.
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Any


class NumPyAnalyzer:
    """NumPy-based statistical analysis for student academic data."""
    
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.results = {}
    
    def _get_numeric_array(self, column: str) -> np.ndarray:
        """Get numeric column as NumPy array."""
        return self.df[column].to_numpy(dtype=float)
    
    def _get_grouped_arrays(self, group_col: str, value_col: str) -> Dict[Any, np.ndarray]:
        """Get arrays grouped by a categorical column."""
        groups = {}
        for name, group in self.df.groupby(group_col):
            groups[name] = group[value_col].to_numpy(dtype=float)
        return groups
    
    def basic_statistics(self, column: str = 'marks') -> Dict[str, float]:
        """Compute basic descriptive statistics using NumPy."""
        arr = self._get_numeric_array(column)
        
        stats = {
            'count': len(arr),
            'mean': float(np.mean(arr)),
            'median': float(np.median(arr)),
            'std': float(np.std(arr, ddof=1)),
            'var': float(np.var(arr, ddof=1)),
            'min': float(np.min(arr)),
            'max': float(np.max(arr)),
            'range': float(np.max(arr) - np.min(arr)),
            'q1': float(np.percentile(arr, 25)),
            'q3': float(np.percentile(arr, 75)),
            'iqr': float(np.percentile(arr, 75) - np.percentile(arr, 25)),
            'skewness': float(self._skewness(arr)),
            'kurtosis': float(self._kurtosis(arr)),
            'cv': float(np.std(arr, ddof=1) / np.mean(arr) * 100) if np.mean(arr) != 0 else 0
        }
        
        self.results[f'basic_stats_{column}'] = stats
        return stats
    
    def _skewness(self, arr: np.ndarray) -> float:
        """Calculate sample skewness."""
        n = len(arr)
        if n < 3:
            return 0.0
        mean = np.mean(arr)
        std = np.std(arr, ddof=1)
        if std == 0:
            return 0.0
        return (n / ((n - 1) * (n - 2))) * np.sum(((arr - mean) / std) ** 3)
    
    def _kurtosis(self, arr: np.ndarray) -> float:
        """Calculate sample kurtosis (excess)."""
        n = len(arr)
        if n < 4:
            return 0.0
        mean = np.mean(arr)
        std = np.std(arr, ddof=1)
        if std == 0:
            return 0.0
        term1 = (n * (n + 1) / ((n - 1) * (n - 2) * (n - 3))) * np.sum(((arr - mean) / std) ** 4)
        term2 = 3 * (n - 1) ** 2 / ((n - 2) * (n - 3))
        return term1 - term2
    
    def subject_wise_statistics(self) -> pd.DataFrame:
        """Compute statistics for each subject."""
        subjects = self.df['subject'].unique()
        stats_list = []
        
        for subject in sorted(subjects):
            subject_data = self.df[self.df['subject'] == subject]['marks'].to_numpy()
            stats = {
                'subject': subject,
                'count': len(subject_data),
                'mean': np.mean(subject_data),
                'median': np.median(subject_data),
                'std': np.std(subject_data, ddof=1),
                'min': np.min(subject_data),
                'max': np.max(subject_data),
                'q1': np.percentile(subject_data, 25),
                'q3': np.percentile(subject_data, 75),
                'pass_rate': (subject_data >= 40).mean() * 100
            }
            stats_list.append(stats)
        
        result_df = pd.DataFrame(stats_list)
        # Round numeric columns
        numeric_cols = result_df.select_dtypes(include=[np.number]).columns
        result_df[numeric_cols] = result_df[numeric_cols].round(2)
        
        self.results['subject_wise_stats'] = result_df
        return result_df
    
    def semester_wise_statistics(self) -> pd.DataFrame:
        """Compute statistics for each semester."""
        semesters = sorted(self.df['semester'].unique())
        stats_list = []
        
        for sem in semesters:
            sem_data = self.df[self.df['semester'] == sem]['marks'].to_numpy()
            attendance_data = self.df[self.df['semester'] == sem]['attendance_percentage'].to_numpy()
            stats = {
                'semester': sem,
                'students': self.df[self.df['semester'] == sem]['student_id'].nunique(),
                'mean_marks': np.mean(sem_data),
                'median_marks': np.median(sem_data),
                'std_marks': np.std(sem_data, ddof=1),
                'min_marks': np.min(sem_data),
                'max_marks': np.max(sem_data),
                'mean_attendance': np.mean(attendance_data),
                'std_attendance': np.std(attendance_data, ddof=1)
            }
            stats_list.append(stats)
        
        result_df = pd.DataFrame(stats_list)
        numeric_cols = result_df.select_dtypes(include=[np.number]).columns
        result_df[numeric_cols] = result_df[numeric_cols].round(2)
        
        self.results['semester_wise_stats'] = result_df
        return result_df
    
    def department_wise_statistics(self) -> pd.DataFrame:
        """Compute statistics for each department."""
        depts = sorted(self.df['department'].unique())
        stats_list = []
        
        for dept in depts:
            dept_data = self.df[self.df['department'] == dept]['marks'].to_numpy()
            attendance_data = self.df[self.df['department'] == dept]['attendance_percentage'].to_numpy()
            stats = {
                'department': dept,
                'students': self.df[self.df['department'] == dept]['student_id'].nunique(),
                'mean_marks': np.mean(dept_data),
                'median_marks': np.median(dept_data),
                'std_marks': np.std(dept_data, ddof=1),
                'mean_attendance': np.mean(attendance_data),
                'pass_rate': (dept_data >= 40).mean() * 100
            }
            stats_list.append(stats)
        
        result_df = pd.DataFrame(stats_list)
        numeric_cols = result_df.select_dtypes(include=[np.number]).columns
        result_df[numeric_cols] = result_df[numeric_cols].round(2)
        
        self.results['department_wise_stats'] = result_df
        return result_df
    
    def student_performance_stats(self) -> pd.DataFrame:
        """Compute per-student performance statistics."""
        student_stats = self.df.groupby(['student_id', 'student_name', 'department']).agg(
            total_subjects=('marks', 'count'),
            mean_marks=('marks', 'mean'),
            median_marks=('marks', 'median'),
            std_marks=('marks', 'std'),
            min_marks=('marks', 'min'),
            max_marks=('marks', 'max'),
            weighted_gpa=('grade_point', lambda x: np.average(x, weights=self.df.loc[x.index, 'credits'])),
            avg_attendance=('attendance_percentage', 'mean'),
            pass_rate=('grade', lambda x: (x != 'F').mean() * 100)
        ).reset_index()
        
        student_stats.columns = ['student_id', 'student_name', 'department',
                                 'total_subjects', 'mean_marks', 'median_marks',
                                 'std_marks', 'min_marks', 'max_marks',
                                 'weighted_gpa', 'avg_attendance', 'pass_rate']
        
        numeric_cols = student_stats.select_dtypes(include=[np.number]).columns
        student_stats[numeric_cols] = student_stats[numeric_cols].round(2)
        
        self.results['student_performance'] = student_stats
        return student_stats
    
    def top_performers(self, n: int = 10, by: str = 'mean_marks') -> pd.DataFrame:
        """Get top N performers."""
        if 'student_performance' not in self.results:
            self.student_performance_stats()
        
        df = self.results['student_performance'].copy()
        df = df.sort_values(by=by, ascending=False).head(n)
        self.results[f'top_{n}_by_{by}'] = df
        return df
    
    def bottom_performers(self, n: int = 10, by: str = 'mean_marks') -> pd.DataFrame:
        """Get bottom N performers (students needing support)."""
        if 'student_performance' not in self.results:
            self.student_performance_stats()
        
        df = self.results['student_performance'].copy()
        df = df.sort_values(by=by, ascending=True).head(n)
        self.results[f'bottom_{n}_by_{by}'] = df
        return df
    
    def grade_distribution(self) -> pd.DataFrame:
        """Compute grade distribution using NumPy."""
        grades = self.df['grade'].values
        unique, counts = np.unique(grades, return_counts=True)
        total = len(grades)
        
        # Ensure all grades are represented
        all_grades = ['A+', 'A', 'B+', 'B', 'C+', 'C', 'D', 'F']
        dist_data = []
        
        for g in all_grades:
            count = counts[np.where(unique == g)[0]][0] if g in unique else 0
            dist_data.append({
                'grade': g,
                'count': int(count),
                'percentage': round(count / total * 100, 2)
            })
        
        result_df = pd.DataFrame(dist_data)
        self.results['grade_distribution'] = result_df
        return result_df
    
    def attendance_statistics(self) -> Dict[str, float]:
        """Compute attendance statistics using NumPy."""
        arr = self._get_numeric_array('attendance_percentage')
        
        stats = {
            'mean': float(np.mean(arr)),
            'median': float(np.median(arr)),
            'std': float(np.std(arr, ddof=1)),
            'min': float(np.min(arr)),
            'max': float(np.max(arr)),
            'q1': float(np.percentile(arr, 25)),
            'q3': float(np.percentile(arr, 75)),
            'below_75_pct': float((arr < 75).mean() * 100),
            'below_60_pct': float((arr < 60).mean() * 100),
            'above_90_pct': float((arr > 90).mean() * 100)
        }
        
        self.results['attendance_stats'] = stats
        return stats
    
    def correlation_analysis(self) -> pd.DataFrame:
        """Compute correlation matrix for numeric variables using NumPy."""
        numeric_cols = ['marks', 'attendance_percentage', 'credits', 'grade_point', 
                        'total_classes', 'attended_classes']
        
        # Filter columns that exist
        available_cols = [c for c in numeric_cols if c in self.df.columns]
        data = self.df[available_cols].to_numpy()
        
        # Center the data
        centered = data - data.mean(axis=0)
        # Compute correlation matrix
        std = data.std(axis=0, ddof=1)
        corr_matrix = (centered.T @ centered) / (len(data) - 1) / np.outer(std, std)
        
        corr_df = pd.DataFrame(corr_matrix, index=available_cols, columns=available_cols)
        corr_df = corr_df.round(4)
        
        self.results['correlation_matrix'] = corr_df
        return corr_df
    
    def percentile_analysis(self, column: str = 'marks', 
                           percentiles: List[int] = None) -> Dict[int, float]:
        """Compute specified percentiles."""
        if percentiles is None:
            percentiles = [5, 10, 25, 50, 75, 90, 95, 99]
        
        arr = self._get_numeric_array(column)
        result = {p: float(np.percentile(arr, p)) for p in percentiles}
        
        self.results[f'percentiles_{column}'] = result
        return result
    
    def outlier_detection_iqr(self, column: str = 'marks') -> Dict[str, Any]:
        """Detect outliers using IQR method."""
        arr = self._get_numeric_array(column)
        Q1 = np.percentile(arr, 25)
        Q3 = np.percentile(arr, 75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        
        outliers = arr[(arr < lower) | (arr > upper)]
        outlier_indices = np.where((arr < lower) | (arr > upper))[0]
        
        result = {
            'Q1': float(Q1), 'Q3': float(Q3), 'IQR': float(IQR),
            'lower_bound': float(lower), 'upper_bound': float(upper),
            'outlier_count': len(outliers),
            'outlier_percentage': float(len(outliers) / len(arr) * 100),
            'outlier_values': outliers.tolist(),
            'outlier_indices': outlier_indices.tolist()
        }
        
        self.results[f'outliers_{column}'] = result
        return result
    
    def z_score_normalization(self, column: str = 'marks') -> np.ndarray:
        """Compute Z-scores for a column."""
        arr = self._get_numeric_array(column)
        mean = np.mean(arr)
        std = np.std(arr, ddof=1)
        if std == 0:
            return np.zeros_like(arr)
        z_scores = (arr - mean) / std
        self.results[f'z_scores_{column}'] = z_scores
        return z_scores
    
    def min_max_normalization(self, column: str = 'marks') -> np.ndarray:
        """Compute Min-Max normalization for a column."""
        arr = self._get_numeric_array(column)
        min_val = np.min(arr)
        max_val = np.max(arr)
        if max_val == min_val:
            return np.zeros_like(arr)
        normalized = (arr - min_val) / (max_val - min_val)
        self.results[f'minmax_{column}'] = normalized
        return normalized
    
    def run_full_analysis(self) -> Dict[str, Any]:
        """Run complete NumPy analysis pipeline."""
        print("Running NumPy analysis pipeline...")
        
        self.basic_statistics('marks')
        self.basic_statistics('attendance_percentage')
        self.subject_wise_statistics()
        self.semester_wise_statistics()
        self.department_wise_statistics()
        self.student_performance_stats()
        self.top_performers(10)
        self.bottom_performers(10)
        self.grade_distribution()
        self.attendance_statistics()
        self.correlation_analysis()
        self.percentile_analysis('marks')
        self.outlier_detection_iqr('marks')
        self.z_score_normalization('marks')
        self.min_max_normalization('marks')
        
        print("NumPy analysis completed")
        return self.results
    
    def get_results_summary(self) -> pd.DataFrame:
        """Get summary of all analysis results."""
        summary = []
        for key, value in self.results.items():
            if isinstance(value, pd.DataFrame):
                summary.append({'analysis': key, 'type': 'DataFrame', 
                               'rows': len(value), 'columns': len(value.columns)})
            elif isinstance(value, dict):
                summary.append({'analysis': key, 'type': 'dict', 'keys': len(value)})
            elif isinstance(value, np.ndarray):
                summary.append({'analysis': key, 'type': 'ndarray', 'shape': value.shape})
            else:
                summary.append({'analysis': key, 'type': type(value).__name__})
        return pd.DataFrame(summary)


def analyze_with_numpy(df: pd.DataFrame) -> Dict[str, Any]:
    """Convenience function to run NumPy analysis."""
    analyzer = NumPyAnalyzer(df)
    return analyzer.run_full_analysis()


if __name__ == '__main__':
    from generate_data import generate_student_records
    df = generate_student_records()
    results = analyze_with_numpy(df)
    print("\nAnalysis Summary:")
    analyzer = NumPyAnalyzer(df)
    analyzer.run_full_analysis()
    print(analyzer.get_results_summary())