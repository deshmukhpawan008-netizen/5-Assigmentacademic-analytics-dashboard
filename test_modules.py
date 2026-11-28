"""
Unit tests for Academic Performance Analytics Dashboard modules.
"""

import sys
import os
import pytest
import pandas as pd
import numpy as np

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from generate_data import generate_student_records, GRADE_SCALE, GRADE_POINTS
from data_cleaning import DataCleaner, clean_student_data
from numpy_analysis import NumPyAnalyzer
from pandas_analysis import PandasAnalyzer


class TestDataGeneration:
    """Tests for data generation module."""
    
    def test_generate_student_records(self):
        df = generate_student_records()
        assert isinstance(df, pd.DataFrame)
        assert len(df) > 0
        assert df['student_id'].nunique() == 200
        assert df['subject'].nunique() == 8
        assert df['semester'].nunique() == 4
        assert df['department'].nunique() == 4
    
    def test_grade_scale_consistency(self):
        df = generate_student_records()
        for _, row in df.iterrows():
            marks = row['marks']
            grade = row['grade']
            min_m, max_m = GRADE_SCALE[grade]
            assert min_m <= marks <= max_m, f"Grade {grade} inconsistent with marks {marks}"
    
    def test_grade_points_consistency(self):
        df = generate_student_records()
        for _, row in df.iterrows():
            assert row['grade_point'] == GRADE_POINTS[row['grade']]
    
    def test_marks_range(self):
        df = generate_student_records()
        assert df['marks'].min() >= 0
        assert df['marks'].max() <= 100
    
    def test_attendance_range(self):
        df = generate_student_records()
        assert df['attendance_percentage'].min() >= 0
        assert df['attendance_percentage'].max() <= 100


class TestDataCleaning:
    """Tests for data cleaning module."""
    
    @pytest.fixture
    def dirty_df(self):
        """Create a DataFrame with various issues."""
        df = pd.DataFrame({
            'student_id': ['STU001', 'STU001', 'STU002', 'STU003'],
            'student_name': ['John', 'John', 'Jane', None],
            'department': ['Science', 'Science', 'Arts', 'Commerce'],
            'section': ['A', 'A', 'B', 'C'],
            'admission_year': [2023, 2023, 2023, 2023],
            'semester': [1, 1, 1, 1],
            'semester_label': ['Sem 1', 'Sem 1', 'Sem 1', 'Sem 1'],
            'academic_year': ['2023-24', '2023-24', '2023-24', '2023-24'],
            'subject': ['Math', 'Math', 'Physics', 'Chemistry'],
            'credits': [4, 4, 4, 3],
            'marks': [85, 85, -5, 150],  # Invalid marks
            'grade': ['A', 'A', 'B', 'A+'],  # Inconsistent grades
            'grade_point': [9, 9, 8, 10],
            'total_classes': [100, 100, 100, 100],
            'attended_classes': [90, 90, 90, 90],
            'attendance_percentage': [90, 90, 150, 90],  # Invalid attendance
        })
        return df
    
    def test_handle_missing_values(self):
        df = pd.DataFrame({'marks': [80, None, 90], 'name': ['A', 'B', 'B']})
        cleaner = DataCleaner(df)
        cleaned = cleaner.handle_missing_values().get_cleaned_data()
        assert cleaned['marks'].isnull().sum() == 0
        # Categorical column with mode 'B'
        assert cleaned['name'].isnull().sum() == 0
    
    def test_remove_duplicates(self):
        df = pd.DataFrame({'a': [1, 1, 2], 'b': [2, 2, 3]})
        cleaner = DataCleaner(df)
        cleaned = cleaner.remove_duplicates().get_cleaned_data()
        assert len(cleaned) == 2
    
    def test_validate_marks(self):
        df = pd.DataFrame({'marks': [-10, 50, 150]})
        cleaner = DataCleaner(df)
        cleaned = cleaner.validate_marks().get_cleaned_data()
        assert cleaned['marks'].min() >= 0
        assert cleaned['marks'].max() <= 100
    
    def test_validate_attendance(self):
        df = pd.DataFrame({'attendance_percentage': [-10, 50, 150]})
        cleaner = DataCleaner(df)
        cleaned = cleaner.validate_attendance().get_cleaned_data()
        assert cleaned['attendance_percentage'].min() >= 0
        assert cleaned['attendance_percentage'].max() <= 100
    
    def test_validate_grades(self):
        df = pd.DataFrame({'marks': [95, 50], 'grade': ['B', 'A+']})  # Inconsistent
        cleaner = DataCleaner(df)
        cleaned = cleaner.validate_grades().get_cleaned_data()
        assert cleaned.loc[0, 'grade'] == 'A+'  # 95 marks should be A+
        assert cleaned.loc[1, 'grade'] == 'C+'  # 50 marks should be C+
    
    def test_full_pipeline(self, dirty_df):
        cleaned_df, report = clean_student_data(dirty_df)
        assert len(cleaned_df) == 3  # One duplicate removed
        assert cleaned_df['marks'].between(0, 100).all()
        assert cleaned_df['attendance_percentage'].between(0, 100).all()
        assert len(report) > 0


class TestNumPyAnalysis:
    """Tests for NumPy analysis module."""
    
    @pytest.fixture
    def sample_df(self):
        return generate_student_records()
    
    def test_basic_statistics(self, sample_df):
        analyzer = NumPyAnalyzer(sample_df)
        stats = analyzer.basic_statistics('marks')
        assert 'mean' in stats
        assert 'median' in stats
        assert 'std' in stats
        assert stats['count'] == len(sample_df)
    
    def test_subject_wise_statistics(self, sample_df):
        analyzer = NumPyAnalyzer(sample_df)
        result = analyzer.subject_wise_statistics()
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 8  # 8 subjects
        assert 'subject' in result.columns
        assert 'mean' in result.columns
    
    def test_top_performers(self, sample_df):
        analyzer = NumPyAnalyzer(sample_df)
        top = analyzer.top_performers(5)
        assert len(top) == 5
        assert top['mean_marks'].is_monotonic_decreasing
    
    def test_bottom_performers(self, sample_df):
        analyzer = NumPyAnalyzer(sample_df)
        bottom = analyzer.bottom_performers(5)
        assert len(bottom) == 5
        assert bottom['mean_marks'].is_monotonic_increasing
    
    def test_grade_distribution(self, sample_df):
        analyzer = NumPyAnalyzer(sample_df)
        dist = analyzer.grade_distribution()
        assert len(dist) == 8  # All grades A+ through F
        assert dist['percentage'].sum() == pytest.approx(100, rel=1e-10)
    
    def test_correlation_analysis(self, sample_df):
        analyzer = NumPyAnalyzer(sample_df)
        corr = analyzer.correlation_analysis()
        assert isinstance(corr, pd.DataFrame)
        assert corr.shape[0] == corr.shape[1]
        # Diagonal should be 1
        assert np.allclose(np.diag(corr), 1.0)
    
    def test_outlier_detection(self, sample_df):
        analyzer = NumPyAnalyzer(sample_df)
        outliers = analyzer.outlier_detection_iqr('marks')
        assert 'outlier_count' in outliers
        assert 'lower_bound' in outliers
        assert 'upper_bound' in outliers
    
    def test_normalization(self, sample_df):
        analyzer = NumPyAnalyzer(sample_df)
        z_scores = analyzer.z_score_normalization('marks')
        assert abs(z_scores.mean()) < 0.01  # Should be ~0
        assert abs(z_scores.std() - 1.0) < 0.01  # Should be ~1
        
        minmax = analyzer.min_max_normalization('marks')
        assert minmax.min() == 0
        assert minmax.max() == 1


class TestPandasAnalysis:
    """Tests for Pandas analysis module."""
    
    @pytest.fixture
    def sample_df(self):
        return generate_student_records()
    
    def test_data_inspection(self, sample_df):
        analyzer = PandasAnalyzer(sample_df)
        inspection = analyzer.data_inspection()
        assert 'shape' in inspection
        assert 'missing_values' in inspection
        assert inspection['shape'][0] == len(sample_df)
    
    def test_filter_students(self, sample_df):
        analyzer = PandasAnalyzer(sample_df)
        filtered = analyzer.filter_students(department='Science', min_marks=80)
        assert len(filtered) <= len(sample_df)
        if len(filtered) > 0:
            assert (filtered['department'] == 'Science').all()
            assert (filtered['marks'] >= 80).all()
    
    def test_group_by_subject(self, sample_df):
        analyzer = PandasAnalyzer(sample_df)
        result = analyzer.group_by_subject()
        assert len(result) == 8
        assert 'subject' in result.columns
        assert 'mean_marks' in result.columns
    
    def test_group_by_student(self, sample_df):
        analyzer = PandasAnalyzer(sample_df)
        result = analyzer.group_by_student()
        assert len(result) == 200
        assert 'student_id' in result.columns
        assert 'weighted_gpa' in result.columns
    
    def test_grade_analysis(self, sample_df):
        analyzer = PandasAnalyzer(sample_df)
        result = analyzer.grade_analysis()
        assert 'overall' in result
        assert 'by_subject_pct' in result
        assert 'by_semester_pct' in result
    
    def test_risk_analysis(self, sample_df):
        analyzer = PandasAnalyzer(sample_df)
        result = analyzer.student_risk_analysis()
        assert 'risk_category' in result.columns
        assert 'risk_score' in result.columns
        expected_categories = {
            'On Track', 
            'Academic Risk (Low Marks)', 
            'Attendance Risk (Low Attendance)', 
            'High Risk (Low Marks + Low Attendance)'
        }
        assert set(result['risk_category'].unique()) == expected_categories
    
    def test_time_series_analysis(self, sample_df):
        analyzer = PandasAnalyzer(sample_df)
        result = analyzer.time_series_analysis()
        assert 'semester' in result.columns
        assert 'avg_marks' in result.columns
        assert len(result) == 4  # 4 semesters


class TestIntegration:
    """Integration tests for complete pipeline."""
    
    def test_full_pipeline(self):
        """Test complete data generation -> cleaning -> analysis pipeline."""
        # Generate
        df = generate_student_records()
        assert len(df) > 0
        
        # Clean
        cleaned_df, report = clean_student_data(df)
        assert len(cleaned_df) == len(df)  # No rows lost
        assert len(report) > 0
        
        # NumPy Analysis
        numpy_analyzer = NumPyAnalyzer(cleaned_df)
        numpy_results = numpy_analyzer.run_full_analysis()
        assert len(numpy_results) > 10
        
        # Pandas Analysis
        pandas_analyzer = PandasAnalyzer(cleaned_df)
        pandas_results = pandas_analyzer.run_full_analysis()
        assert len(pandas_results) > 10
        
        # Verify key results exist
        assert 'student_performance' in numpy_results
        assert 'student_aggregation' in pandas_results
        assert 'risk_analysis' in pandas_results


if __name__ == '__main__':
    pytest.main([__file__, '-v'])