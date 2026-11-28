"""
Academic Performance Analytics Dashboard
Streamlit-based interactive dashboard for student academic analytics.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from generate_data import generate_student_records
from data_cleaning import clean_student_data
from numpy_analysis import NumPyAnalyzer
from pandas_analysis import PandasAnalyzer


# Page config
st.set_page_config(
    page_title="Academic Performance Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
    }
    .metric-label {
        font-size: 0.9rem;
        opacity: 0.9;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #333;
        border-bottom: 2px solid #1f77b4;
        padding-bottom: 0.5rem;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        padding: 0 24px;
        background-color: #f0f2f6;
        border-radius: 8px 8px 0 0;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1f77b4;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    """Load and cache the student data."""
    data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'student_records_cleaned.csv')
    if os.path.exists(data_path):
        df = pd.read_csv(data_path)
    else:
        # Generate data if not exists
        df = generate_student_records()
    return df


@st.cache_data
def get_summary_stats(df):
    """Calculate summary statistics."""
    return {
        'total_students': df['student_id'].nunique(),
        'total_records': len(df),
        'avg_marks': df['marks'].mean(),
        'avg_attendance': df['attendance_percentage'].mean(),
        'pass_rate': (df['marks'] >= 40).mean() * 100,
        'subjects': df['subject'].nunique(),
        'semesters': df['semester'].nunique(),
        'departments': df['department'].nunique()
    }


def render_metric_cards(stats):
    """Render key metric cards."""
    col1, col2, col3, col4, col5 = st.columns(5)
    
    metrics = [
        ("👥 Total Students", stats['total_students']),
        ("📝 Total Records", f"{stats['total_records']:,}"),
        ("📊 Avg Marks", f"{stats['avg_marks']:.1f}"),
        ("📅 Avg Attendance", f"{stats['avg_attendance']:.1f}%"),
        ("✅ Pass Rate", f"{stats['pass_rate']:.1f}%")
    ]
    
    for col, (label, value) in zip([col1, col2, col3, col4, col5], metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{value}</div>
                <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)


def render_overview_tab(df):
    """Render overview tab with key charts."""
    st.markdown('<div class="section-header">📈 Overview</div>', unsafe_allow_html=True)
    
    # Row 1: Grade Distribution & Subject Performance
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Grade Distribution")
        grade_counts = df['grade'].value_counts().sort_index()
        fig = px.bar(
            x=grade_counts.index, y=grade_counts.values,
            labels={'x': 'Grade', 'y': 'Count'},
            color=grade_counts.index,
            color_discrete_map={
                'A+': '#1a9641', 'A': '#4daf4a', 'B+': '#98df8a', 'B': '#a6d96a',
                'C+': '#fee08b', 'C': '#fdae61', 'D': '#f46d43', 'F': '#d73027'
            }
        )
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Average Marks by Subject")
        subject_avg = df.groupby('subject')['marks'].mean().sort_values(ascending=True)
        fig = px.bar(
            x=subject_avg.values, y=subject_avg.index,
            orientation='h', labels={'x': 'Average Marks', 'y': 'Subject'},
            color=subject_avg.values, color_continuous_scale='Viridis'
        )
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    # Row 2: Semester Trends
    st.subheader("Semester-wise Trends")
    semesters = sorted(df['semester'].unique())
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        marks_trend = df.groupby('semester')['marks'].mean()
        fig = px.line(x=semesters, y=marks_trend.values, markers=True,
                     labels={'x': 'Semester', 'y': 'Average Marks'},
                     title="Average Marks Trend")
        fig.update_traces(line_color='#1f77b4')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        att_trend = df.groupby('semester')['attendance_percentage'].mean()
        fig = px.line(x=semesters, y=att_trend.values, markers=True,
                     labels={'x': 'Semester', 'y': 'Attendance %'},
                     title="Attendance Trend")
        fig.update_traces(line_color='#2ca02c')
        fig.add_hline(y=75, line_dash="dash", line_color="red", annotation_text="Threshold")
        st.plotly_chart(fig, use_container_width=True)
    
    with col3:
        pass_trend = df.groupby('semester').apply(lambda x: (x['marks'] >= 40).mean() * 100)
        fig = px.line(x=semesters, y=pass_trend.values, markers=True,
                     labels={'x': 'Semester', 'y': 'Pass Rate %'},
                     title="Pass Rate Trend")
        fig.update_traces(line_color='#ff7f0e')
        st.plotly_chart(fig, use_container_width=True)


def render_student_analysis_tab(df):
    """Render student analysis tab."""
    st.markdown('<div class="section-header">👨‍🎓 Student Analysis</div>', unsafe_allow_html=True)
    
    # Student selector
    student_list = df.groupby(['student_id', 'student_name']).size().reset_index()
    student_options = {f"{row['student_name']} ({row['student_id']})": row['student_id'] 
                       for _, row in student_list.iterrows()}
    
    selected_student = st.selectbox("Select Student", list(student_options.keys()))
    student_id = student_options[selected_student]
    
    student_data = df[df['student_id'] == student_id]
    
    # Student metrics
    col1, col2, col3, col4 = st.columns(4)
    avg_marks = student_data['marks'].mean()
    avg_att = student_data['attendance_percentage'].mean()
    gpa = np.average(student_data['grade_point'], weights=student_data['credits'])
    pass_rate = (student_data['marks'] >= 40).mean() * 100
    
    for col, (label, value, fmt) in zip([col1, col2, col3, col4], [
        ("Avg Marks", avg_marks, ".1f"),
        ("Avg Attendance", avg_att, ".1f%"),
        ("Weighted GPA", gpa, ".2f"),
        ("Pass Rate", pass_rate, ".1f%")
    ]):
        with col:
            st.metric(label, f"{value:{fmt}}")
    
    # Subject performance chart
    st.subheader("Subject-wise Performance")
    fig = px.bar(
        student_data, x='subject', y='marks', color='grade',
        color_discrete_map={
            'A+': '#1a9641', 'A': '#4daf4a', 'B+': '#98df8a', 'B': '#a6d96a',
            'C+': '#fee08b', 'C': '#fdae61', 'D': '#f46d43', 'F': '#d73027'
        },
        text='marks'
    )
    fig.update_traces(texttemplate='%{text:.0f}', textposition='outside')
    fig.add_hline(y=40, line_dash="dash", line_color="red", annotation_text="Pass")
    st.plotly_chart(fig, use_container_width=True)
    
    # Radar chart
    st.subheader("Performance Radar")
    categories = student_data['subject'].tolist()
    marks = student_data['marks'].tolist()
    attendance = student_data['attendance_percentage'].tolist()
    
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=marks, theta=categories, fill='toself', name='Marks',
        line_color='#1f77b4', fillcolor='rgba(31, 119, 180, 0.2)'
    ))
    fig.add_trace(go.Scatterpolar(
        r=attendance, theta=categories, fill='toself', name='Attendance',
        line_color='#2ca02c', fillcolor='rgba(44, 160, 44, 0.2)'
    ))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        showlegend=True, height=500
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Detailed table
    st.subheader("Detailed Records")
    display_cols = ['semester_label', 'subject', 'credits', 'marks', 'grade', 
                    'grade_point', 'attendance_percentage']
    st.dataframe(student_data[display_cols].sort_values('semester_label'), 
                 use_container_width=True, hide_index=True)


def render_subject_analysis_tab(df):
    """Render subject analysis tab."""
    st.markdown('<div class="section-header">📚 Subject Analysis</div>', unsafe_allow_html=True)
    
    # Subject selector
    subjects = sorted(df['subject'].unique())
    selected_subject = st.selectbox("Select Subject", subjects)
    
    subject_data = df[df['subject'] == selected_subject]
    
    # Subject metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Average Marks", f"{subject_data['marks'].mean():.1f}")
    with col2:
        st.metric("Pass Rate", f"{(subject_data['marks'] >= 40).mean() * 100:.1f}%")
    with col3:
        st.metric("Std Deviation", f"{subject_data['marks'].std():.1f}")
    with col4:
        st.metric("Avg Attendance", f"{subject_data['attendance_percentage'].mean():.1f}%")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Marks Distribution")
        fig = px.histogram(subject_data, x='marks', nbins=20,
                          color_discrete_sequence=['#1f77b4'])
        fig.add_vline(x=40, line_dash="dash", line_color="red")
        fig.add_vline(x=subject_data['marks'].mean(), line_dash="dash", 
                     line_color="blue", annotation_text="Mean")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Grade Distribution")
        grade_counts = subject_data['grade'].value_counts().sort_index()
        fig = px.pie(values=grade_counts.values, names=grade_counts.index,
                    color=grade_counts.index,
                    color_discrete_map={
                        'A+': '#1a9641', 'A': '#4daf4a', 'B+': '#98df8a', 'B': '#a6d96a',
                        'C+': '#fee08b', 'C': '#fdae61', 'D': '#f46d43', 'F': '#d73027'
                    })
        st.plotly_chart(fig, use_container_width=True)
    
    # Semester comparison for subject
    st.subheader("Performance Across Semesters")
    sem_stats = subject_data.groupby('semester_label').agg(
        avg_marks=('marks', 'mean'),
        avg_attendance=('attendance_percentage', 'mean'),
        pass_rate=('marks', lambda x: (x >= 40).mean() * 100),
        student_count=('student_id', 'nunique')
    ).reset_index()
    
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Bar(x=sem_stats['semester_label'], y=sem_stats['student_count'],
                        name='Students', marker_color='lightgray'), secondary_y=False)
    fig.add_trace(go.Scatter(x=sem_stats['semester_label'], y=sem_stats['avg_marks'],
                            name='Avg Marks', mode='lines+markers', line_color='#1f77b4'), secondary_y=True)
    fig.add_trace(go.Scatter(x=sem_stats['semester_label'], y=sem_stats['avg_attendance'],
                            name='Avg Attendance', mode='lines+markers', line_color='#2ca02c'), secondary_y=True)
    fig.update_xaxes(title_text="Semester")
    fig.update_yaxes(title_text="Number of Students", secondary_y=False)
    fig.update_yaxes(title_text="Percentage / Marks", secondary_y=True)
    st.plotly_chart(fig, use_container_width=True)
    
    # Top/Bottom students in subject
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Top 5 Students")
        top_students = subject_data.nlargest(5, 'marks')[['student_name', 'marks', 'grade', 'attendance_percentage']]
        st.dataframe(top_students, use_container_width=True, hide_index=True)
    with col2:
        st.subheader("Bottom 5 Students")
        bottom_students = subject_data.nsmallest(5, 'marks')[['student_name', 'marks', 'grade', 'attendance_percentage']]
        st.dataframe(bottom_students, use_container_width=True, hide_index=True)


def render_department_analysis_tab(df):
    """Render department analysis tab."""
    st.markdown('<div class="section-header">🏫 Department Analysis</div>', unsafe_allow_html=True)
    
    # Department comparison
    dept_stats = df.groupby('department').agg(
        students=('student_id', 'nunique'),
        avg_marks=('marks', 'mean'),
        avg_attendance=('attendance_percentage', 'mean'),
        pass_rate=('marks', lambda x: (x >= 40).mean() * 100),
        total_records=('marks', 'count')
    ).round(2).reset_index()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Department Performance Comparison")
        fig = px.bar(dept_stats, x='department', y=['avg_marks', 'avg_attendance', 'pass_rate'],
                    barmode='group', title="Key Metrics by Department")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Student Count by Department")
        fig = px.pie(dept_stats, values='students', names='department',
                    color_discrete_sequence=px.colors.qualitative.Set2)
        st.plotly_chart(fig, use_container_width=True)
    
    # Department detailed table
    st.subheader("Department Statistics")
    st.dataframe(dept_stats, use_container_width=True, hide_index=True)
    
    # Subject performance by department
    st.subheader("Subject Performance by Department")
    dept_subject = df.groupby(['department', 'subject']).agg(
        avg_marks=('marks', 'mean'),
        pass_rate=('marks', lambda x: (x >= 40).mean() * 100),
        student_count=('student_id', 'nunique')
    ).round(2).reset_index()
    
    fig = px.bar(dept_subject, x='subject', y='avg_marks', color='department',
                barmode='group', title="Average Marks by Subject and Department")
    st.plotly_chart(fig, use_container_width=True)


def render_attendance_analysis_tab(df):
    """Render attendance analysis tab."""
    st.markdown('<div class="section-header">📅 Attendance Analysis</div>', unsafe_allow_html=True)
    
    # Overall attendance stats
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Overall Average", f"{df['attendance_percentage'].mean():.1f}%")
    with col2:
        st.metric("Below 75%", f"{(df['attendance_percentage'] < 75).mean() * 100:.1f}%")
    with col3:
        st.metric("Below 60%", f"{(df['attendance_percentage'] < 60).mean() * 100:.1f}%")
    with col4:
        st.metric("Above 90%", f"{(df['attendance_percentage'] > 90).mean() * 100:.1f}%")
    
    # Attendance distribution
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Attendance Distribution")
        fig = px.histogram(df, x='attendance_percentage', nbins=20,
                          color_discrete_sequence=['#2ca02c'])
        fig.add_vline(x=75, line_dash="dash", line_color="red", annotation_text="75% Threshold")
        fig.add_vline(x=df['attendance_percentage'].mean(), line_dash="dash", 
                     line_color="blue", annotation_text="Mean")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Attendance by Category")
        df['att_category'] = pd.cut(df['attendance_percentage'], 
                                   bins=[0, 60, 70, 80, 90, 100],
                                   labels=['Poor (<60%)', 'Below Avg (60-70%)', 
                                          'Average (70-80%)', 'Good (80-90%)', 'Excellent (>90%)'])
        cat_counts = df['att_category'].value_counts().sort_index()
        fig = px.bar(x=cat_counts.index, y=cat_counts.values,
                    labels={'x': 'Category', 'y': 'Count'},
                    color=cat_counts.values, color_continuous_scale='RdYlGn')
        st.plotly_chart(fig, use_container_width=True)
    
    # Attendance vs Marks scatter
    st.subheader("Attendance vs Marks Correlation")
    fig = px.scatter(df, x='attendance_percentage', y='marks', color='grade',
                    color_discrete_map={
                        'A+': '#1a9641', 'A': '#4daf4a', 'B+': '#98df8a', 'B': '#a6d96a',
                        'C+': '#fee08b', 'C': '#fdae61', 'D': '#f46d43', 'F': '#d73027'
                    },
                    opacity=0.6, trendline="ols",
                    title="Attendance vs Marks (colored by Grade)")
    fig.add_vline(x=75, line_dash="dash", line_color="gray")
    fig.add_hline(y=40, line_dash="dash", line_color="gray")
    st.plotly_chart(fig, use_container_width=True)
    
    # Attendance by semester
    st.subheader("Attendance Trend by Semester")
    sem_att = df.groupby(['academic_year', 'semester_label']).agg(
        avg_attendance=('attendance_percentage', 'mean'),
        min_attendance=('attendance_percentage', 'min'),
        max_attendance=('attendance_percentage', 'max'),
        below_75=('attendance_percentage', lambda x: (x < 75).mean() * 100)
    ).round(2).reset_index()
    
    fig = px.line(sem_att, x='semester_label', y='avg_attendance', markers=True,
                 title="Average Attendance by Semester")
    fig.add_hline(y=75, line_dash="dash", line_color="red")
    st.plotly_chart(fig, use_container_width=True)


def render_risk_analysis_tab(df):
    """Render at-risk students analysis tab."""
    st.markdown('<div class="section-header">⚠️ At-Risk Students Analysis</div>', unsafe_allow_html=True)
    
    # Calculate risk scores
    student_stats = df.groupby(['student_id', 'student_name', 'department', 'section']).agg(
        avg_marks=('marks', 'mean'),
        avg_attendance=('attendance_percentage', 'mean'),
        pass_rate=('marks', lambda x: (x >= 40).mean() * 100),
        subjects=('subject', 'count')
    ).reset_index()
    
    # Risk categorization
    conditions = [
        (student_stats['avg_marks'] < 50) & (student_stats['avg_attendance'] < 75),
        (student_stats['avg_marks'] < 50) & (student_stats['avg_attendance'] >= 75),
        (student_stats['avg_marks'] >= 50) & (student_stats['avg_attendance'] < 75)
    ]
    choices = ['🔴 High Risk', '🟠 Academic Risk', '🟡 Attendance Risk']
    student_stats['risk_category'] = np.select(conditions, choices, default='🟢 On Track')
    
    # Risk score
    student_stats['risk_score'] = (
        (100 - student_stats['avg_marks']) * 0.6 + 
        (100 - student_stats['avg_attendance']) * 0.4
    ).round(2)
    
    # Risk summary
    risk_summary = student_stats['risk_category'].value_counts()
    col1, col2, col3, col4 = st.columns(4)
    for col, (cat, color) in zip([col1, col2, col3, col4], [
        ('🟢 On Track', '#1a9641'), ('🟡 Attendance Risk', '#fdae61'),
        ('🟠 Academic Risk', '#f46d43'), ('🔴 High Risk', '#d73027')
    ]):
        count = risk_summary.get(cat, 0)
        with col:
            st.markdown(f"""
            <div style="background: {color}; color: white; padding: 1rem; border-radius: 8px; text-align: center;">
                <div style="font-size: 2rem; font-weight: bold;">{count}</div>
                <div>{cat}</div>
            </div>
            """, unsafe_allow_html=True)
    
    # Risk scatter plot
    st.subheader("Student Risk Scatter Plot")
    fig = px.scatter(student_stats, x='avg_attendance', y='avg_marks', 
                    color='risk_category', size='risk_score',
                    hover_data=['student_name', 'student_id', 'department'],
                    color_discrete_map={
                        '🟢 On Track': '#1a9641', '🟡 Attendance Risk': '#fdae61',
                        '🟠 Academic Risk': '#f46d43', '🔴 High Risk': '#d73027'
                    },
                    title="Student Risk Assessment (Size = Risk Score)")
    fig.add_vline(x=75, line_dash="dash", line_color="gray")
    fig.add_hline(y=50, line_dash="dash", line_color="gray")
    st.plotly_chart(fig, use_container_width=True)
    
    # High risk students table
    st.subheader("Students Requiring Immediate Attention")
    high_risk = student_stats[student_stats['risk_category'].isin(['🔴 High Risk', '🟠 Academic Risk'])]
    high_risk = high_risk.sort_values('risk_score', ascending=False)
    
    display_cols = ['student_name', 'student_id', 'department', 'section', 
                   'avg_marks', 'avg_attendance', 'pass_rate', 'risk_category', 'risk_score']
    st.dataframe(high_risk[display_cols].round(2), use_container_width=True, hide_index=True)
    
    # Department-wise risk
    st.subheader("Risk Distribution by Department")
    dept_risk = student_stats.groupby(['department', 'risk_category']).size().unstack(fill_value=0)
    fig = px.bar(dept_risk, barmode='stack',
                color_discrete_map={
                    '🟢 On Track': '#1a9641', '🟡 Attendance Risk': '#fdae61',
                    '🟠 Academic Risk': '#f46d43', '🔴 High Risk': '#d73027'
                })
    st.plotly_chart(fig, use_container_width=True)


def render_reports_tab(df):
    """Render reports and export tab."""
    st.markdown('<div class="section-header">📋 Reports & Export</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Generate Reports")
        
        if st.button("📊 Generate Full Analysis Report", type="primary"):
            with st.spinner("Running analysis..."):
                # Run analyses
                numpy_analyzer = NumPyAnalyzer(df)
                numpy_results = numpy_analyzer.run_full_analysis()
                
                pandas_analyzer = PandasAnalyzer(df)
                pandas_results = pandas_analyzer.run_full_analysis()
                
                st.success("Analysis completed!")
                
                # Show summary
                st.write("**NumPy Analysis Summary:**")
                st.dataframe(numpy_analyzer.get_results_summary())
                
                st.write("**Key Findings:**")
                st.write(f"- Overall Average Marks: {numpy_results['basic_stats_marks']['mean']:.2f}")
                st.write(f"- Overall Average Attendance: {numpy_results['attendance_stats']['mean']:.2f}%")
                st.write(f"- Grade Distribution: {numpy_results['grade_distribution'].to_dict('records')}")
        
        if st.button("📈 Export Data to CSV"):
            export_dir = os.path.join(os.path.dirname(__file__), '..', 'reports', 'exports')
            os.makedirs(export_dir, exist_ok=True)
            
            pandas_analyzer = PandasAnalyzer(df)
            pandas_analyzer.run_full_analysis()
            exported = pandas_analyzer.export_analysis_report(export_dir)
            
            st.success(f"Exported {len(exported)} files to {export_dir}")
            for fname, fpath in exported.items():
                st.write(f"- {fname}")
    
    with col2:
        st.subheader("Quick Statistics")
        
        # Dataset info
        st.write("**Dataset Information:**")
        info_df = pd.DataFrame({
            'Metric': ['Total Records', 'Unique Students', 'Subjects', 'Semesters', 
                      'Departments', 'Academic Years', 'Missing Values', 'Duplicates'],
            'Value': [len(df), df['student_id'].nunique(), df['subject'].nunique(),
                     df['semester'].nunique(), df['department'].nunique(),
                     df['academic_year'].nunique(), df.isnull().sum().sum(), df.duplicated().sum()]
        })
        st.dataframe(info_df, hide_index=True, use_container_width=True)
        
        # Grade scale reference
        st.write("**Grade Scale Reference:**")
        grade_scale = pd.DataFrame({
            'Grade': ['A+', 'A', 'B+', 'B', 'C+', 'C', 'D', 'F'],
            'Marks Range': ['90-100', '80-89', '70-79', '60-69', '50-59', '40-49', '30-39', '0-29'],
            'Grade Points': [10, 9, 8, 7, 6, 5, 4, 0]
        })
        st.dataframe(grade_scale, hide_index=True, use_container_width=True)


def main():
    """Main dashboard application."""
    # Header
    st.markdown('<div class="main-header">📊 Academic Performance Analytics Dashboard</div>', unsafe_allow_html=True)
    st.markdown("**Student Record and Academic Management System** - Comprehensive analytics for educational insights")
    
    # Load data
    with st.spinner("Loading data..."):
        df = load_data()
    
    # Ensure data is clean
    if 'performance_category' not in df.columns:
        df, _ = clean_student_data(df)
    
    # Summary stats
    stats = get_summary_stats(df)
    render_metric_cards(stats)
    
    # Sidebar filters
    st.sidebar.header("🔍 Filters")
    
    # Department filter
    departments = ['All'] + sorted(df['department'].unique().tolist())
    selected_dept = st.sidebar.selectbox("Department", departments)
    
    # Semester filter
    semesters = ['All'] + sorted(df['semester'].unique().tolist())
    selected_sem = st.sidebar.selectbox("Semester", semesters)
    
    # Subject filter
    subjects = ['All'] + sorted(df['subject'].unique().tolist())
    selected_subject = st.sidebar.selectbox("Subject", subjects)
    
    # Apply filters
    filtered_df = df.copy()
    if selected_dept != 'All':
        filtered_df = filtered_df[filtered_df['department'] == selected_dept]
    if selected_sem != 'All':
        filtered_df = filtered_df[filtered_df['semester'] == selected_sem]
    if selected_subject != 'All':
        filtered_df = filtered_df[filtered_df['subject'] == selected_subject]
    
    if len(filtered_df) == 0:
        st.warning("No data matches the selected filters.")
        return
    
    # Show filter info
    if selected_dept != 'All' or selected_sem != 'All' or selected_subject != 'All':
        st.info(f"Showing {len(filtered_df)} records (filtered from {len(df)} total)")
    
    # Tabs
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📈 Overview", "👨‍🎓 Students", "📚 Subjects", 
        "🏫 Departments", "📅 Attendance", "⚠️ Risk Analysis"
    ])
    
    with tab1:
        render_overview_tab(filtered_df)
    
    with tab2:
        render_student_analysis_tab(filtered_df)
    
    with tab3:
        render_subject_analysis_tab(filtered_df)
    
    with tab4:
        render_department_analysis_tab(filtered_df)
    
    with tab5:
        render_attendance_analysis_tab(filtered_df)
    
    with tab6:
        render_risk_analysis_tab(filtered_df)
    
    # Reports tab in sidebar
    with st.sidebar.expander("📋 Reports & Export"):
        render_reports_tab(filtered_df)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "**Academic Performance Analytics Dashboard** | "
        "Built with Streamlit, Plotly, Pandas & NumPy | "
        "Student Record and Academic Management System"
    )


if __name__ == '__main__':
    main()