"""
Synthetic Student Data Generator
Generates realistic student academic records for the Academic Performance Analytics Dashboard.
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import os

# Set seeds for reproducibility
np.random.seed(42)

# Constants
N_STUDENTS = 200
N_SUBJECTS = 8
N_SEMESTERS = 4
ACADEMIC_YEARS = ['2022-23', '2023-24', '2024-25', '2025-26']

SUBJECTS = [
    'Mathematics', 'Physics', 'Chemistry', 'Biology',
    'Computer Science', 'English', 'History', 'Economics'
]

SUBJECT_CREDITS = {
    'Mathematics': 4, 'Physics': 4, 'Chemistry': 4, 'Biology': 3,
    'Computer Science': 4, 'English': 3, 'History': 3, 'Economics': 3
}

GRADE_SCALE = {
    'A+': (90, 100), 'A': (80, 89), 'B+': (70, 79), 'B': (60, 69),
    'C+': (50, 59), 'C': (40, 49), 'D': (30, 39), 'F': (0, 29)
}

GRADE_POINTS = {
    'A+': 10, 'A': 9, 'B+': 8, 'B': 7, 'C+': 6, 'C': 5, 'D': 4, 'F': 0
}

DEPARTMENTS = ['Science', 'Engineering', 'Arts', 'Commerce']
SECTIONS = ['A', 'B', 'C', 'D']


def generate_student_ids(n):
    """Generate unique student IDs."""
    return [f'STU{str(i).zfill(4)}' for i in range(1, n + 1)]


def generate_names(n):
    """Generate realistic student names."""
    first_names = [
        'Aarav', 'Aditya', 'Arjun', 'Dev', 'Krish', 'Rohan', 'Vivaan', 'Kabir',
        'Ayaan', 'Dhruv', 'Ishaan', 'Neel', 'Reyansh', 'Vihaan', 'Atharv',
        'Anaya', 'Diya', 'Kavya', 'Myra', 'Navya', 'Prisha', 'Riya', 'Saanvi',
        'Tara', 'Zara', 'Aisha', 'Kiara', 'Meera', 'Naina', 'Pari', 'Sia'
    ]
    last_names = [
        'Sharma', 'Patel', 'Singh', 'Kumar', 'Gupta', 'Agarwal', 'Verma',
        'Jain', 'Shah', 'Desai', 'Mehta', 'Rao', 'Reddy', 'Nair', 'Iyer',
        'Menon', 'Pillai', 'Chopra', 'Malhotra', 'Khanna', 'Kapoor', 'Bhatia'
    ]
    
    names = []
    for _ in range(n):
        fn = np.random.choice(first_names)
        ln = np.random.choice(last_names)
        names.append(f'{fn} {ln}')
    return names


def calculate_grade(marks):
    """Calculate grade based on marks."""
    for grade, (min_m, max_m) in GRADE_SCALE.items():
        if min_m <= marks <= max_m:
            return grade
    return 'F'


def calculate_gpa(grades):
    """Calculate GPA from list of grades."""
    points = [GRADE_POINTS.get(g, 0) for g in grades]
    return round(np.mean(points), 2) if points else 0.0


def generate_student_records():
    """Generate complete student dataset."""
    student_ids = generate_student_ids(N_STUDENTS)
    names = generate_names(N_STUDENTS)
    
    records = []
    
    for i, (stu_id, name) in enumerate(zip(student_ids, names)):
        dept = np.random.choice(DEPARTMENTS, p=[0.35, 0.30, 0.20, 0.15])
        section = np.random.choice(SECTIONS)
        admission_year = np.random.choice([2022, 2023, 2024])
        current_semester = np.random.randint(1, 5)
        
        # Base academic strength (affects all subjects)
        base_strength = np.random.normal(0, 1)
        
        for sem in range(1, current_semester + 1):
            year = admission_year + (sem - 1) // 2
            semester_label = f'Sem {sem}'
            academic_year = f'{year}-{str(year+1)[-2:]}'
            
            # Attendance for this semester (70-100%)
            attendance_pct = np.clip(np.random.normal(85, 10), 40, 100)
            total_classes = np.random.randint(80, 120)
            attended_classes = int(total_classes * attendance_pct / 100)
            
            for subject in SUBJECTS:
                # Subject-specific performance with some correlation to base strength
                subject_difficulty = {
                    'Mathematics': -2, 'Physics': -1, 'Chemistry': 0, 'Biology': 1,
                    'Computer Science': 0, 'English': 2, 'History': 1, 'Economics': 0
                }
                
                mean_mark = 65 + base_strength * 8 + subject_difficulty.get(subject, 0)
                marks = int(np.clip(np.random.normal(mean_mark, 12), 0, 100))
                
                grade = calculate_grade(marks)
                credits = SUBJECT_CREDITS[subject]
                grade_point = GRADE_POINTS[grade]
                
                records.append({
                    'student_id': stu_id,
                    'student_name': name,
                    'department': dept,
                    'section': section,
                    'admission_year': admission_year,
                    'semester': sem,
                    'semester_label': semester_label,
                    'academic_year': academic_year,
                    'subject': subject,
                    'credits': credits,
                    'marks': marks,
                    'grade': grade,
                    'grade_point': grade_point,
                    'total_classes': total_classes,
                    'attended_classes': attended_classes,
                    'attendance_percentage': round(attendance_pct, 2)
                })
    
    df = pd.DataFrame(records)
    return df


def generate_summary_tables(df):
    """Generate summary tables for quick dashboard loading."""
    
    # Student summary
    student_summary = df.groupby(['student_id', 'student_name', 'department', 'section']).agg(
        total_subjects=('subject', 'count'),
        avg_marks=('marks', 'mean'),
        total_credits=('credits', 'sum'),
        weighted_gpa=('grade_point', lambda x: np.average(x, weights=df.loc[x.index, 'credits'])),
        avg_attendance=('attendance_percentage', 'mean'),
        semesters_completed=('semester', 'max')
    ).reset_index()
    
    student_summary.columns = ['student_id', 'student_name', 'department', 'section',
                                'total_subjects', 'avg_marks', 'total_credits',
                                'weighted_gpa', 'avg_attendance', 'semesters_completed']
    student_summary['avg_marks'] = student_summary['avg_marks'].round(2)
    student_summary['weighted_gpa'] = student_summary['weighted_gpa'].round(2)
    student_summary['avg_attendance'] = student_summary['avg_attendance'].round(2)
    
    # Subject summary
    subject_summary = df.groupby('subject').agg(
        avg_marks=('marks', 'mean'),
        median_marks=('marks', 'median'),
        std_marks=('marks', 'std'),
        min_marks=('marks', 'min'),
        max_marks=('marks', 'max'),
        pass_rate=('grade', lambda x: (x != 'F').mean() * 100),
        grade_distribution=('grade', lambda x: x.value_counts().to_dict())
    ).reset_index()
    subject_summary['avg_marks'] = subject_summary['avg_marks'].round(2)
    subject_summary['median_marks'] = subject_summary['median_marks'].round(2)
    subject_summary['std_marks'] = subject_summary['std_marks'].round(2)
    subject_summary['pass_rate'] = subject_summary['pass_rate'].round(2)
    
    # Semester summary
    semester_summary = df.groupby(['academic_year', 'semester', 'semester_label']).agg(
        students=('student_id', 'nunique'),
        avg_marks=('marks', 'mean'),
        avg_attendance=('attendance_percentage', 'mean'),
        total_subjects=('subject', 'count')
    ).reset_index()
    semester_summary['avg_marks'] = semester_summary['avg_marks'].round(2)
    semester_summary['avg_attendance'] = semester_summary['avg_attendance'].round(2)
    
    # Department summary
    dept_summary = df.groupby('department').agg(
        students=('student_id', 'nunique'),
        avg_marks=('marks', 'mean'),
        avg_attendance=('attendance_percentage', 'mean')
    ).reset_index()
    dept_summary['avg_marks'] = dept_summary['avg_marks'].round(2)
    dept_summary['avg_attendance'] = dept_summary['avg_attendance'].round(2)
    
    return student_summary, subject_summary, semester_summary, dept_summary


def main():
    """Main function to generate and save all datasets."""
    print("Generating synthetic student data...")
    
    # Generate main dataset
    df = generate_student_records()
    print(f"Generated {len(df)} records for {df['student_id'].nunique()} students")
    
    # Generate summary tables
    student_summary, subject_summary, semester_summary, dept_summary = generate_summary_tables(df)
    
    # Create data directory
    data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
    os.makedirs(data_dir, exist_ok=True)
    
    # Save raw data
    raw_path = os.path.join(data_dir, 'student_records_raw.csv')
    df.to_csv(raw_path, index=False)
    print(f"Saved raw data to {raw_path}")
    
    # Save cleaned data (same as raw for now, cleaning happens in notebooks)
    cleaned_path = os.path.join(data_dir, 'student_records_cleaned.csv')
    df.to_csv(cleaned_path, index=False)
    print(f"Saved cleaned data to {cleaned_path}")
    
    # Save summary tables
    student_summary.to_csv(os.path.join(data_dir, 'student_summary.csv'), index=False)
    subject_summary.to_csv(os.path.join(data_dir, 'subject_summary.csv'), index=False)
    semester_summary.to_csv(os.path.join(data_dir, 'semester_summary.csv'), index=False)
    dept_summary.to_csv(os.path.join(data_dir, 'department_summary.csv'), index=False)
    print("Saved summary tables")
    
    # Save as Excel for easy viewing
    excel_path = os.path.join(data_dir, 'student_records.xlsx')
    with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Raw Data', index=False)
        student_summary.to_excel(writer, sheet_name='Student Summary', index=False)
        subject_summary.to_excel(writer, sheet_name='Subject Summary', index=False)
        semester_summary.to_excel(writer, sheet_name='Semester Summary', index=False)
        dept_summary.to_excel(writer, sheet_name='Department Summary', index=False)
    print(f"Saved Excel file to {excel_path}")
    
    # Print basic stats
    print("\n--- Dataset Statistics ---")
    print(f"Total Students: {df['student_id'].nunique()}")
    print(f"Total Records: {len(df)}")
    print(f"Subjects: {df['subject'].nunique()}")
    print(f"Semesters: {df['semester'].nunique()}")
    print(f"Departments: {df['department'].nunique()}")
    print(f"Overall Average Marks: {df['marks'].mean():.2f}")
    print(f"Overall Average Attendance: {df['attendance_percentage'].mean():.2f}%")
    print(f"Grade Distribution:\n{df['grade'].value_counts().sort_index()}")


if __name__ == '__main__':
    main()