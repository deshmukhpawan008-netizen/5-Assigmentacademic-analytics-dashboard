"""
Data Cleaning Module
Handles missing values, outliers, data type corrections, and validation.
"""

import numpy as np
import pandas as pd
from typing import Tuple, Dict, Any


class DataCleaner:
    """Comprehensive data cleaning for student academic records."""
    
    def __init__(self, df: pd.DataFrame):
        self.original_df = df.copy()
        self.df = df.copy()
        self.cleaning_log = []
    
    def log(self, message: str):
        """Log cleaning operations."""
        self.cleaning_log.append(message)
        print(f"[CLEANING] {message}")
    
    def inspect_data(self) -> Dict[str, Any]:
        """Perform initial data inspection."""
        info = {
            'shape': self.df.shape,
            'columns': list(self.df.columns),
            'dtypes': self.df.dtypes.to_dict(),
            'missing_values': self.df.isnull().sum().to_dict(),
            'duplicate_rows': self.df.duplicated().sum(),
            'numeric_stats': self.df.describe(include=[np.number]).to_dict(),
            'categorical_unique': {col: self.df[col].nunique() 
                                   for col in self.df.select_dtypes(include=['object']).columns}
        }
        return info
    
    def handle_missing_values(self, strategy: str = 'median') -> 'DataCleaner':
        """Handle missing values in numeric and categorical columns."""
        missing_before = self.df.isnull().sum().sum()
        
        if missing_before == 0:
            self.log("No missing values found")
            return self
        
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        categorical_cols = self.df.select_dtypes(include=['object']).columns
        
        # Numeric columns
        for col in numeric_cols:
            if self.df[col].isnull().any():
                if strategy == 'median':
                    fill_value = self.df[col].median()
                elif strategy == 'mean':
                    fill_value = self.df[col].mean()
                elif strategy == 'zero':
                    fill_value = 0
                else:
                    fill_value = self.df[col].median()
                
                self.df[col] = self.df[col].fillna(fill_value)
                self.log(f"Filled missing values in '{col}' with {strategy} ({fill_value:.2f})")
        
        # Categorical columns
        for col in categorical_cols:
            if self.df[col].isnull().any():
                fill_value = self.df[col].mode()[0] if not self.df[col].mode().empty else 'Unknown'
                self.df[col] = self.df[col].fillna(fill_value)
                self.log(f"Filled missing values in '{col}' with mode ('{fill_value}')")
        
        missing_after = self.df.isnull().sum().sum()
        self.log(f"Missing values: {missing_before} -> {missing_after}")
        return self
    
    def remove_duplicates(self) -> 'DataCleaner':
        """Remove duplicate rows."""
        dup_count = self.df.duplicated().sum()
        if dup_count > 0:
            self.df = self.df.drop_duplicates()
            self.log(f"Removed {dup_count} duplicate rows")
        else:
            self.log("No duplicate rows found")
        return self
    
    def validate_marks(self) -> 'DataCleaner':
        """Validate and correct marks values (0-100)."""
        invalid_mask = (self.df['marks'] < 0) | (self.df['marks'] > 100)
        invalid_count = invalid_mask.sum()
        
        if invalid_count > 0:
            # Clip to valid range
            self.df.loc[self.df['marks'] < 0, 'marks'] = 0
            self.df.loc[self.df['marks'] > 100, 'marks'] = 100
            self.log(f"Corrected {invalid_count} invalid marks values (clipped to 0-100)")
        else:
            self.log("All marks values are within valid range (0-100)")
        return self
    
    def validate_attendance(self) -> 'DataCleaner':
        """Validate and correct attendance percentages (0-100)."""
        invalid_mask = (self.df['attendance_percentage'] < 0) | (self.df['attendance_percentage'] > 100)
        invalid_count = invalid_mask.sum()
        
        if invalid_count > 0:
            self.df.loc[self.df['attendance_percentage'] < 0, 'attendance_percentage'] = 0
            self.df.loc[self.df['attendance_percentage'] > 100, 'attendance_percentage'] = 100
            self.log(f"Corrected {invalid_count} invalid attendance values (clipped to 0-100)")
        else:
            self.log("All attendance values are within valid range (0-100)")
        return self
    
    def validate_grades(self) -> 'DataCleaner':
        """Validate and correct grades based on marks."""
        grade_scale = {
            'A+': (90, 100), 'A': (80, 89), 'B+': (70, 79), 'B': (60, 69),
            'C+': (50, 59), 'C': (40, 49), 'D': (30, 39), 'F': (0, 29)
        }
        
        def correct_grade(row):
            marks = row['marks']
            for grade, (min_m, max_m) in grade_scale.items():
                if min_m <= marks <= max_m:
                    return grade
            return 'F'
        
        # Check consistency
        self.df['expected_grade'] = self.df.apply(correct_grade, axis=1)
        mismatch = self.df[self.df['grade'] != self.df['expected_grade']]
        
        if len(mismatch) > 0:
            self.df['grade'] = self.df['expected_grade']
            self.log(f"Corrected {len(mismatch)} grade mismatches based on marks")
        else:
            self.log("All grades are consistent with marks")
        
        self.df.drop('expected_grade', axis=1, inplace=True)
        return self
    
    def validate_grade_points(self) -> 'DataCleaner':
        """Validate and correct grade points."""
        grade_points_map = {
            'A+': 10, 'A': 9, 'B+': 8, 'B': 7, 'C+': 6, 'C': 5, 'D': 4, 'F': 0
        }
        
        self.df['expected_grade_point'] = self.df['grade'].map(grade_points_map)
        mismatch = self.df[self.df['grade_point'] != self.df['expected_grade_point']]
        
        if len(mismatch) > 0:
            self.df['grade_point'] = self.df['expected_grade_point']
            self.log(f"Corrected {len(mismatch)} grade point mismatches")
        else:
            self.log("All grade points are consistent with grades")
        
        self.df.drop('expected_grade_point', axis=1, inplace=True)
        return self
    
    def handle_outliers(self, method: str = 'iqr', columns: list = None) -> 'DataCleaner':
        """Handle outliers in numeric columns using IQR or Z-score method."""
        if columns is None:
            columns = ['marks', 'attendance_percentage', 'total_classes', 'attended_classes']
        
        for col in columns:
            if col not in self.df.columns:
                continue
            
            if method == 'iqr':
                Q1 = self.df[col].quantile(0.25)
                Q3 = self.df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                outliers = self.df[(self.df[col] < lower_bound) | (self.df[col] > upper_bound)]
            elif method == 'zscore':
                z_scores = np.abs((self.df[col] - self.df[col].mean()) / self.df[col].std())
                outliers = self.df[z_scores > 3]
            else:
                continue
            
            outlier_count = len(outliers)
            if outlier_count > 0:
                # Cap outliers instead of removing (preserves data)
                if method == 'iqr':
                    self.df[col] = self.df[col].clip(lower_bound, upper_bound)
                self.log(f"Capped {outlier_count} outliers in '{col}' using {method.upper()} method")
            else:
                self.log(f"No outliers found in '{col}' using {method.upper()} method")
        return self
    
    def fix_data_types(self) -> 'DataCleaner':
        """Ensure correct data types."""
        type_map = {
            'student_id': 'string',
            'student_name': 'string',
            'department': 'string',
            'section': 'string',
            'admission_year': 'int64',
            'semester': 'int64',
            'semester_label': 'string',
            'academic_year': 'string',
            'subject': 'string',
            'credits': 'int64',
            'marks': 'int64',
            'grade': 'string',
            'grade_point': 'int64',
            'total_classes': 'int64',
            'attended_classes': 'int64',
            'attendance_percentage': 'float64'
        }
        
        for col, dtype in type_map.items():
            if col in self.df.columns:
                try:
                    self.df[col] = self.df[col].astype(dtype)
                except Exception as e:
                    self.log(f"Could not convert '{col}' to {dtype}: {e}")
        
        self.log("Data types validated and corrected")
        return self
    
    def add_derived_columns(self) -> 'DataCleaner':
        """Add useful derived columns for analysis."""
        # Pass/Fail
        self.df['passed'] = self.df['grade'] != 'F'
        
        # Performance category
        def perf_category(marks):
            if marks >= 90: return 'Excellent'
            elif marks >= 80: return 'Very Good'
            elif marks >= 70: return 'Good'
            elif marks >= 60: return 'Average'
            elif marks >= 50: return 'Below Average'
            elif marks >= 40: return 'Needs Improvement'
            else: return 'Critical'
        
        self.df['performance_category'] = self.df['marks'].apply(perf_category)
        
        # Attendance category
        def att_category(pct):
            if pct >= 90: return 'Excellent'
            elif pct >= 80: return 'Good'
            elif pct >= 70: return 'Average'
            elif pct >= 60: return 'Below Average'
            else: return 'Poor'
        
        self.df['attendance_category'] = self.df['attendance_percentage'].apply(att_category)
        
        self.log("Added derived columns: passed, performance_category, attendance_category")
        return self
    
    def get_cleaned_data(self) -> pd.DataFrame:
        """Return the cleaned dataframe."""
        return self.df.copy()
    
    def get_cleaning_report(self) -> pd.DataFrame:
        """Return cleaning log as DataFrame."""
        return pd.DataFrame({'step': range(1, len(self.cleaning_log) + 1), 
                             'action': self.cleaning_log})
    
    def run_full_pipeline(self) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """Run complete cleaning pipeline."""
        self.log("Starting data cleaning pipeline...")
        
        self.inspect_data()
        self.handle_missing_values()
        self.remove_duplicates()
        self.validate_marks()
        self.validate_attendance()
        self.validate_grades()
        self.validate_grade_points()
        self.handle_outliers()
        self.fix_data_types()
        self.add_derived_columns()
        
        self.log("Data cleaning pipeline completed")
        return self.get_cleaned_data(), self.get_cleaning_report()


def clean_student_data(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Convenience function to clean student data."""
    cleaner = DataCleaner(df)
    return cleaner.run_full_pipeline()


if __name__ == '__main__':
    # Test with generated data
    from generate_data import generate_student_records
    df = generate_student_records()
    cleaned_df, report = clean_student_data(df)
    print("\nCleaning Report:")
    print(report)
    print(f"\nCleaned data shape: {cleaned_df.shape}")