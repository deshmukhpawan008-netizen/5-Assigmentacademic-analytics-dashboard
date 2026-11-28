"""
Pandas Analysis Module
Performs data manipulation, aggregation, and analysis using Pandas.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional


class PandasAnalyzer:
    """Pandas-based analysis for student academic data."""
    
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.results = {}
    
    def data_inspection(self) -> Dict[str, Any]:
        """Comprehensive data inspection."""
        inspection = {
            'shape': self.df.shape,
            'memory_usage_mb': self.df.memory_usage(deep=True).sum() / 1024**2,
            'dtypes': self.df.dtypes.to_dict(),
            'missing_values': self.df.isnull().sum().to_dict(),
            'duplicate_rows': int(self.df.duplicated().sum()),
            'column_info': {}
        }
        
        for col in self.df.columns:
            col_info = {
                'dtype': str(self.df[col].dtype),
                'non_null_count': int(self.df[col].notna().sum()),
                'null_count': int(self.df[col].isna().sum()),
                'unique_values': int(self.df[col].nunique())
            }
            
            if self.df[col].dtype in ['int64', 'float64']:
                col_info.update({
                    'mean': float(self.df[col].mean()),
                    'std': float(self.df[col].std()),
                    'min': float(self.df[col].min()),
                    'max': float(self.df[col].max()),
                    'median': float(self.df[col].median())
                })
            else:
                col_info['top_values'] = self.df[col].value_counts().head(5).to_dict()
            
            inspection['column_info'][col] = col_info
        
        self.results['data_inspection'] = inspection
        return inspection
    
    def filter_students(self, 
                       department: Optional[str] = None,
                       semester: Optional[int] = None,
                       min_marks: Optional[float] = None,
                       max_marks: Optional[float] = None,
                       grade: Optional[str] = None,
                       attendance_threshold: Optional[float] = None) -> pd.DataFrame:
        """Filter students based on multiple criteria."""
        filtered = self.df.copy()
        
        if department:
            filtered = filtered[filtered['department'] == department]
        if semester:
            filtered = filtered[filtered['semester'] == semester]
        if min_marks is not None:
            filtered = filtered[filtered['marks'] >= min_marks]
        if max_marks is not None:
            filtered = filtered[filtered['marks'] <= max_marks]
        if grade:
            filtered = filtered[filtered['grade'] == grade]
        if attendance_threshold is not None:
            filtered = filtered[filtered['attendance_percentage'] >= attendance_threshold]
        
        return filtered
    
    def sort_students(self, 
                     by: str = 'marks',
                     ascending: bool = False,
                     department: Optional[str] = None) -> pd.DataFrame:
        """Sort students by specified column."""
        df = self.df.copy()
        if department:
            df = df[df['department'] == department]
        return df.sort_values(by=by, ascending=ascending)
    
    def group_by_subject(self) -> pd.DataFrame:
        """Aggregate statistics by subject."""
        grouped = self.df.groupby('subject').agg(
            student_count=('student_id', 'nunique'),
            mean_marks=('marks', 'mean'),
            median_marks=('marks', 'median'),
            std_marks=('marks', 'std'),
            min_marks=('marks', 'min'),
            max_marks=('marks', 'max'),
            pass_count=('grade', lambda x: (x != 'F').sum()),
            fail_count=('grade', lambda x: (x == 'F').sum()),
            mean_attendance=('attendance_percentage', 'mean'),
            total_credits=('credits', 'sum')
        ).reset_index()
        
        grouped['pass_rate'] = (grouped['pass_count'] / 
                               (grouped['pass_count'] + grouped['fail_count']) * 100)
        
        numeric_cols = grouped.select_dtypes(include=[np.number]).columns
        grouped[numeric_cols] = grouped[numeric_cols].round(2)
        
        self.results['subject_aggregation'] = grouped
        return grouped
    
    def group_by_student(self) -> pd.DataFrame:
        """Aggregate statistics by student."""
        grouped = self.df.groupby(['student_id', 'student_name', 'department', 'section']).agg(
            subjects_taken=('subject', 'count'),
            mean_marks=('marks', 'mean'),
            median_marks=('marks', 'median'),
            std_marks=('marks', 'std'),
            min_marks=('marks', 'min'),
            max_marks=('marks', 'max'),
            total_credits=('credits', 'sum'),
            weighted_gpa=('grade_point', lambda x: np.average(x, weights=self.df.loc[x.index, 'credits'])),
            mean_attendance=('attendance_percentage', 'mean'),
            pass_rate=('grade', lambda x: (x != 'F').mean() * 100),
            semesters=('semester', 'nunique')
        ).reset_index()
        
        grouped.columns = ['student_id', 'student_name', 'department', 'section',
                          'subjects_taken', 'mean_marks', 'median_marks', 'std_marks',
                          'min_marks', 'max_marks', 'total_credits', 'weighted_gpa',
                          'mean_attendance', 'pass_rate', 'semesters_completed']
        
        numeric_cols = grouped.select_dtypes(include=[np.number]).columns
        grouped[numeric_cols] = grouped[numeric_cols].round(2)
        
        self.results['student_aggregation'] = grouped
        return grouped
    
    def group_by_semester(self) -> pd.DataFrame:
        """Aggregate statistics by semester."""
        grouped = self.df.groupby(['academic_year', 'semester', 'semester_label']).agg(
            unique_students=('student_id', 'nunique'),
            total_records=('marks', 'count'),
            mean_marks=('marks', 'mean'),
            median_marks=('marks', 'median'),
            std_marks=('marks', 'std'),
            mean_attendance=('attendance_percentage', 'mean'),
            pass_rate=('grade', lambda x: (x != 'F').mean() * 100)
        ).reset_index()
        
        numeric_cols = grouped.select_dtypes(include=[np.number]).columns
        grouped[numeric_cols] = grouped[numeric_cols].round(2)
        
        self.results['semester_aggregation'] = grouped
        return grouped
    
    def group_by_department(self) -> pd.DataFrame:
        """Aggregate statistics by department."""
        grouped = self.df.groupby('department').agg(
            unique_students=('student_id', 'nunique'),
            total_records=('marks', 'count'),
            mean_marks=('marks', 'mean'),
            median_marks=('marks', 'median'),
            std_marks=('marks', 'std'),
            mean_attendance=('attendance_percentage', 'mean'),
            pass_rate=('grade', lambda x: (x != 'F').mean() * 100),
            total_credits=('credits', 'sum')
        ).reset_index()
        
        numeric_cols = grouped.select_dtypes(include=[np.number]).columns
        grouped[numeric_cols] = grouped[numeric_cols].round(2)
        
        self.results['department_aggregation'] = grouped
        return grouped
    
    def grade_analysis(self) -> Dict[str, pd.DataFrame]:
        """Comprehensive grade analysis."""
        # Overall grade distribution
        grade_dist = self.df['grade'].value_counts().sort_index().reset_index()
        grade_dist.columns = ['grade', 'count']
        grade_dist['percentage'] = (grade_dist['count'] / grade_dist['count'].sum() * 100).round(2)
        
        # Grade distribution by subject
        grade_by_subject = self.df.groupby(['subject', 'grade']).size().unstack(fill_value=0)
        grade_by_subject_pct = grade_by_subject.div(grade_by_subject.sum(axis=1), axis=0) * 100
        
        # Grade distribution by semester
        grade_by_semester = self.df.groupby(['semester', 'grade']).size().unstack(fill_value=0)
        grade_by_semester_pct = grade_by_semester.div(grade_by_semester.sum(axis=1), axis=0) * 100
        
        # Grade distribution by department
        grade_by_dept = self.df.groupby(['department', 'grade']).size().unstack(fill_value=0)
        grade_by_dept_pct = grade_by_dept.div(grade_by_dept.sum(axis=1), axis=0) * 100
        
        result = {
            'overall': grade_dist,
            'by_subject_count': grade_by_subject.round(2),
            'by_subject_pct': grade_by_subject_pct.round(2),
            'by_semester_count': grade_by_semester.round(2),
            'by_semester_pct': grade_by_semester_pct.round(2),
            'by_department_count': grade_by_dept.round(2),
            'by_department_pct': grade_by_dept_pct.round(2)
        }
        
        self.results['grade_analysis'] = result
        return result
    
    def attendance_analysis(self) -> Dict[str, Any]:
        """Comprehensive attendance analysis."""
        # Overall stats
        overall = {
            'mean': self.df['attendance_percentage'].mean(),
            'median': self.df['attendance_percentage'].median(),
            'std': self.df['attendance_percentage'].std(),
            'min': self.df['attendance_percentage'].min(),
            'max': self.df['attendance_percentage'].max(),
            'below_75_pct': (self.df['attendance_percentage'] < 75).mean() * 100,
            'below_60_pct': (self.df['attendance_percentage'] < 60).mean() * 100,
            'above_90_pct': (self.df['attendance_percentage'] > 90).mean() * 100
        }
        
        # By student
        student_att = self.df.groupby(['student_id', 'student_name']).agg(
            avg_attendance=('attendance_percentage', 'mean'),
            min_attendance=('attendance_percentage', 'min'),
            max_attendance=('attendance_percentage', 'max'),
            semesters=('semester', 'nunique')
        ).reset_index()
        student_att['attendance_category'] = pd.cut(
            student_att['avg_attendance'],
            bins=[0, 60, 70, 80, 90, 100],
            labels=['Poor', 'Below Average', 'Average', 'Good', 'Excellent']
        )
        
        # By subject
        subject_att = self.df.groupby('subject').agg(
            avg_attendance=('attendance_percentage', 'mean'),
            std_attendance=('attendance_percentage', 'std'),
            min_attendance=('attendance_percentage', 'min'),
            max_attendance=('attendance_percentage', 'max')
        ).reset_index()
        
        # By semester
        semester_att = self.df.groupby(['academic_year', 'semester']).agg(
            avg_attendance=('attendance_percentage', 'mean'),
            std_attendance=('attendance_percentage', 'std')
        ).reset_index()
        
        result = {
            'overall': {k: round(v, 2) for k, v in overall.items()},
            'by_student': student_att.round(2),
            'by_subject': subject_att.round(2),
            'by_semester': semester_att.round(2)
        }
        
        self.results['attendance_analysis'] = result
        return result
    
    def subject_performance_analysis(self) -> Dict[str, pd.DataFrame]:
        """Detailed subject performance analysis."""
        # Subject rankings by average marks
        subject_ranking = self.df.groupby('subject').agg(
            avg_marks=('marks', 'mean'),
            median_marks=('marks', 'median'),
            std_marks=('marks', 'std'),
            pass_rate=('grade', lambda x: (x != 'F').mean() * 100),
            student_count=('student_id', 'nunique')
        ).sort_values('avg_marks', ascending=False).reset_index()
        
        # Subject difficulty index (lower pass rate = harder)
        subject_ranking['difficulty_index'] = 100 - subject_ranking['pass_rate']
        
        # Top/bottom students per subject
        top_per_subject = self.df.loc[self.df.groupby('subject')['marks'].idxmax()][
            ['subject', 'student_id', 'student_name', 'marks', 'grade']
        ].reset_index(drop=True)
        
        bottom_per_subject = self.df.loc[self.df.groupby('subject')['marks'].idxmin()][
            ['subject', 'student_id', 'student_name', 'marks', 'grade']
        ].reset_index(drop=True)
        
        result = {
            'subject_ranking': subject_ranking.round(2),
            'top_students_per_subject': top_per_subject,
            'bottom_students_per_subject': bottom_per_subject
        }
        
        self.results['subject_performance'] = result
        return result
    
    def student_risk_analysis(self, 
                             marks_threshold: float = 50,
                             attendance_threshold: float = 75) -> pd.DataFrame:
        """Identify students at academic risk."""
        student_agg = self.group_by_student()
        
        # Risk categories
        conditions = [
            (student_agg['mean_marks'] < marks_threshold) & (student_agg['mean_attendance'] < attendance_threshold),
            (student_agg['mean_marks'] < marks_threshold) & (student_agg['mean_attendance'] >= attendance_threshold),
            (student_agg['mean_marks'] >= marks_threshold) & (student_agg['mean_attendance'] < attendance_threshold)
        ]
        choices = ['High Risk (Low Marks + Low Attendance)', 
                   'Academic Risk (Low Marks)', 
                   'Attendance Risk (Low Attendance)']
        
        student_agg['risk_category'] = np.select(conditions, choices, default='On Track')
        
        # Risk score (0-100, higher = more risk)
        student_agg['risk_score'] = (
            (100 - student_agg['mean_marks']) * 0.6 + 
            (100 - student_agg['mean_attendance']) * 0.4
        ).round(2)
        
        risk_df = student_agg.sort_values('risk_score', ascending=False)
        self.results['risk_analysis'] = risk_df
        return risk_df
    
    def correlation_matrix(self, method: str = 'pearson') -> pd.DataFrame:
        """Compute correlation matrix for numeric columns."""
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        corr = self.df[numeric_cols].corr(method=method).round(4)
        self.results['correlation_matrix'] = corr
        return corr
    
    def pivot_analysis(self) -> Dict[str, pd.DataFrame]:
        """Create pivot tables for multi-dimensional analysis."""
        # Marks by subject and semester
        marks_pivot = self.df.pivot_table(
            values='marks', index='subject', columns='semester',
            aggfunc='mean', fill_value=0
        ).round(2)
        
        # Attendance by department and semester
        att_pivot = self.df.pivot_table(
            values='attendance_percentage', index='department', columns='semester',
            aggfunc='mean', fill_value=0
        ).round(2)
        
        # Grade distribution by subject and semester
        grade_pivot = self.df.pivot_table(
            values='grade_point', index='subject', columns='semester',
            aggfunc='mean', fill_value=0
        ).round(2)
        
        # Student count by department and semester
        count_pivot = self.df.pivot_table(
            values='student_id', index='department', columns='semester',
            aggfunc='nunique', fill_value=0
        )
        
        result = {
            'marks_by_subject_semester': marks_pivot,
            'attendance_by_dept_semester': att_pivot,
            'grade_points_by_subject_semester': grade_pivot,
            'student_count_by_dept_semester': count_pivot
        }
        
        self.results['pivot_tables'] = result
        return result
    
    def time_series_analysis(self) -> pd.DataFrame:
        """Analyze trends across semesters."""
        # Ensure semester order
        sem_order = sorted(self.df['semester'].unique())
        
        trends = self.df.groupby('semester').agg(
            avg_marks=('marks', 'mean'),
            median_marks=('marks', 'median'),
            avg_attendance=('attendance_percentage', 'mean'),
            pass_rate=('grade', lambda x: (x != 'F').mean() * 100),
            student_count=('student_id', 'nunique'),
            subject_count=('subject', 'nunique')
        ).reset_index()
        
        # Calculate semester-over-semester changes
        trends['marks_change'] = trends['avg_marks'].diff().round(2)
        trends['attendance_change'] = trends['avg_attendance'].diff().round(2)
        trends['pass_rate_change'] = trends['pass_rate'].diff().round(2)
        
        self.results['time_series'] = trends.round(2)
        return trends.round(2)
    
    def export_analysis_report(self, output_dir: str = None) -> Dict[str, str]:
        """Export all analysis results to CSV files."""
        import os
        if output_dir is None:
            output_dir = os.path.join(os.path.dirname(__file__), '..', 'reports', 'exports')
        output_dir = os.path.abspath(output_dir)
        os.makedirs(output_dir, exist_ok=True)
        
        exported = {}
        
        # Run all analyses if not already done
        if 'student_aggregation' not in self.results:
            self.group_by_student()
        if 'subject_aggregation' not in self.results:
            self.group_by_subject()
        if 'semester_aggregation' not in self.results:
            self.group_by_semester()
        if 'department_aggregation' not in self.results:
            self.group_by_department()
        
        # Export each result
        exports = {
            'student_performance.csv': self.results['student_aggregation'],
            'subject_performance.csv': self.results['subject_aggregation'],
            'semester_performance.csv': self.results['semester_aggregation'],
            'department_performance.csv': self.results['department_aggregation']
        }
        
        for filename, df in exports.items():
            path = os.path.join(output_dir, filename)
            df.to_csv(path, index=False)
            exported[filename] = path
        
        # Export grade analysis
        if 'grade_analysis' in self.results:
            for key, df in self.results['grade_analysis'].items():
                if isinstance(df, pd.DataFrame):
                    path = os.path.join(output_dir, f'grade_analysis_{key}.csv')
                    df.to_csv(path)
                    exported[f'grade_analysis_{key}.csv'] = path
        
        print(f"Exported {len(exported)} analysis files to {output_dir}")
        return exported
    
    def run_full_analysis(self) -> Dict[str, Any]:
        """Run complete Pandas analysis pipeline."""
        print("Running Pandas analysis pipeline...")
        
        self.data_inspection()
        self.group_by_subject()
        self.group_by_student()
        self.group_by_semester()
        self.group_by_department()
        self.grade_analysis()
        self.attendance_analysis()
        self.subject_performance_analysis()
        self.student_risk_analysis()
        self.correlation_matrix()
        self.pivot_analysis()
        self.time_series_analysis()
        
        print("Pandas analysis completed")
        return self.results


def analyze_with_pandas(df: pd.DataFrame) -> Dict[str, Any]:
    """Convenience function to run Pandas analysis."""
    analyzer = PandasAnalyzer(df)
    return analyzer.run_full_analysis()


if __name__ == '__main__':
    from generate_data import generate_student_records
    df = generate_student_records()
    results = analyze_with_pandas(df)
    print("\nAnalysis keys:", list(results.keys()))