"""
Visualization Module
Creates charts and plots using Matplotlib and Seaborn for academic analytics.
"""

import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
from typing import Dict, List, Optional, Tuple
import os
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# Color palettes
GRADE_COLORS = {
    'A+': '#1a9641', 'A': '#4daf4a', 'B+': '#98df8a', 'B': '#a6d96a',
    'C+': '#fee08b', 'C': '#fdae61', 'D': '#f46d43', 'F': '#d73027'
}

DEPT_COLORS = {
    'Science': '#1f77b4', 'Engineering': '#ff7f0e', 
    'Arts': '#2ca02c', 'Commerce': '#d62728'
}


class Visualizer:
    """Creates comprehensive visualizations for academic analytics."""
    
    def __init__(self, df: pd.DataFrame, output_dir: str = None):
        self.df = df.copy()
        if output_dir is None:
            # Default to project_root/reports/figures
            output_dir = os.path.join(os.path.dirname(__file__), '..', 'reports', 'figures')
        self.output_dir = os.path.abspath(output_dir)
        self.figures = {}
        os.makedirs(self.output_dir, exist_ok=True)
    
    def save_figure(self, name: str, dpi: int = 300, bbox_inches: str = 'tight'):
        """Save current figure to file."""
        path = os.path.join(self.output_dir, f'{name}.png')
        plt.savefig(path, dpi=dpi, bbox_inches=bbox_inches)
        self.figures[name] = path
        plt.close()
        print(f"Saved: {path}")
    
    def grade_distribution_bar(self) -> plt.Figure:
        """Bar chart of grade distribution."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        grade_counts = self.df['grade'].value_counts().sort_index()
        grades = grade_counts.index.tolist()
        counts = grade_counts.values
        colors = [GRADE_COLORS.get(g, '#7f7f7f') for g in grades]
        
        bars = ax.bar(grades, counts, color=colors, edgecolor='white', linewidth=1.5)
        
        # Add value labels on bars
        for bar, count in zip(bars, counts):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                   str(count), ha='center', va='bottom', fontweight='bold', fontsize=11)
        
        ax.set_title('Grade Distribution', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Grade', fontsize=12)
        ax.set_ylabel('Number of Records', fontsize=12)
        ax.set_ylim(0, max(counts) * 1.15)
        
        # Add percentage labels
        total = sum(counts)
        for i, (grade, count) in enumerate(zip(grades, counts)):
            pct = count / total * 100
            ax.text(i, count / 2, f'{pct:.1f}%', ha='center', va='center',
                   fontweight='bold', color='white', fontsize=10)
        
        plt.tight_layout()
        self.save_figure('grade_distribution_bar')
        return fig
    
    def grade_distribution_pie(self) -> plt.Figure:
        """Pie chart of grade distribution."""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        grade_counts = self.df['grade'].value_counts().sort_index()
        grades = grade_counts.index.tolist()
        counts = grade_counts.values
        colors = [GRADE_COLORS.get(g, '#7f7f7f') for g in grades]
        
        wedges, texts, autotexts = ax.pie(
            counts, labels=grades, autopct='%1.1f%%',
            colors=colors, startangle=90, textprops={'fontsize': 11}
        )
        
        for autotext in autotexts:
            autotext.set_fontweight('bold')
            autotext.set_color('white')
        
        ax.set_title('Grade Distribution (%)', fontsize=16, fontweight='bold', pad=20)
        
        # Add legend with counts
        legend_labels = [f'{g}: {c} ({c/sum(counts)*100:.1f}%)' for g, c in zip(grades, counts)]
        ax.legend(wedges, legend_labels, title="Grades", loc="center left", 
                 bbox_to_anchor=(1, 0.5), fontsize=10)
        
        plt.tight_layout()
        self.save_figure('grade_distribution_pie')
        return fig
    
    def subject_performance_bar(self) -> plt.Figure:
        """Bar chart of average marks by subject."""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        subject_stats = self.df.groupby('subject')['marks'].mean().sort_values(ascending=True)
        
        bars = ax.barh(subject_stats.index, subject_stats.values, 
                       color=sns.color_palette("viridis", len(subject_stats)),
                       edgecolor='white', linewidth=1.5)
        
        for bar, val in zip(bars, subject_stats.values):
            ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                   f'{val:.1f}', ha='left', va='center', fontweight='bold', fontsize=11)
        
        ax.set_title('Average Marks by Subject', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Average Marks', fontsize=12)
        ax.set_xlim(0, max(subject_stats.values) * 1.2)
        
        # Add pass rate as secondary info
        pass_rates = self.df.groupby('subject').apply(lambda x: (x['marks'] >= 40).mean() * 100)
        for i, (subject, avg) in enumerate(subject_stats.items()):
            pr = pass_rates[subject]
            ax.text(avg / 2, i, f'Pass: {pr:.1f}%', ha='center', va='center',
                   fontweight='bold', color='white', fontsize=9)
        
        plt.tight_layout()
        self.save_figure('subject_performance_bar')
        return fig
    
    def subject_performance_box(self) -> plt.Figure:
        """Box plot of marks distribution by subject."""
        fig, ax = plt.subplots(figsize=(12, 7))
        
        subjects_order = self.df.groupby('subject')['marks'].median().sort_values().index
        sns.boxplot(data=self.df, x='marks', y='subject', order=subjects_order,
                   palette="viridis", ax=ax, width=0.6)
        
        # Add mean markers
        means = self.df.groupby('subject')['marks'].mean()
        for i, subject in enumerate(subjects_order):
            ax.plot(means[subject], i, 'D', color='red', markersize=8, 
                   label='Mean' if i == 0 else "")
        
        ax.axvline(x=40, color='red', linestyle='--', alpha=0.5, label='Pass Threshold (40)')
        ax.axvline(x=60, color='orange', linestyle='--', alpha=0.5, label='Good Threshold (60)')
        
        ax.set_title('Marks Distribution by Subject', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Marks', fontsize=12)
        ax.set_ylabel('Subject', fontsize=12)
        ax.legend(loc='lower right')
        
        plt.tight_layout()
        self.save_figure('subject_performance_box')
        return fig
    
    def attendance_histogram(self) -> plt.Figure:
        """Histogram of attendance distribution."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        data = self.df['attendance_percentage']
        
        n, bins, patches = ax.hist(data, bins=20, edgecolor='white', 
                                   color=sns.color_palette("Blues_r", 20)[5], alpha=0.8)
        
        # Color bars by attendance category
        for i, (patch, bin_left) in enumerate(zip(patches, bins[:-1])):
            if bin_left < 60:
                patch.set_facecolor('#d73027')
            elif bin_left < 75:
                patch.set_facecolor('#fdae61')
            elif bin_left < 90:
                patch.set_facecolor('#a6d96a')
            else:
                patch.set_facecolor('#1a9641')
        
        # Add threshold lines
        ax.axvline(x=75, color='red', linestyle='--', linewidth=2, 
                  label='Minimum Attendance (75%)')
        ax.axvline(x=data.mean(), color='blue', linestyle='--', linewidth=2,
                  label=f'Mean ({data.mean():.1f}%)')
        
        ax.set_title('Attendance Percentage Distribution', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Attendance Percentage', fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        ax.legend()
        
        # Add stats text
        stats_text = (f'Mean: {data.mean():.1f}%\n'
                     f'Median: {data.median():.1f}%\n'
                     f'Std: {data.std():.1f}%\n'
                     f'Below 75%: {(data < 75).mean()*100:.1f}%')
        ax.text(0.98, 0.98, stats_text, transform=ax.transAxes, 
               ha='right', va='top', fontsize=10,
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        plt.tight_layout()
        self.save_figure('attendance_histogram')
        return fig
    
    def attendance_vs_marks_scatter(self) -> plt.Figure:
        """Scatter plot of attendance vs marks with regression line."""
        fig, ax = plt.subplots(figsize=(10, 7))
        
        # Scatter with density
        scatter = ax.scatter(self.df['attendance_percentage'], self.df['marks'],
                           c=self.df['grade_point'], cmap='RdYlGn', 
                           alpha=0.6, s=30, edgecolors='white', linewidth=0.5)
        
        # Add regression line
        z = np.polyfit(self.df['attendance_percentage'], self.df['marks'], 1)
        p = np.poly1d(z)
        x_line = np.linspace(self.df['attendance_percentage'].min(), 
                            self.df['attendance_percentage'].max(), 100)
        ax.plot(x_line, p(x_line), 'r--', linewidth=2, label=f'Trend (slope={z[0]:.2f})')
        
        # Add quadrant lines
        ax.axvline(x=75, color='gray', linestyle=':', alpha=0.5)
        ax.axhline(y=60, color='gray', linestyle=':', alpha=0.5)
        
        ax.set_title('Attendance vs Marks Correlation', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Attendance Percentage', fontsize=12)
        ax.set_ylabel('Marks', fontsize=12)
        
        # Colorbar
        cbar = plt.colorbar(scatter, ax=ax)
        cbar.set_label('Grade Point', fontsize=11)
        
        ax.legend()
        plt.tight_layout()
        self.save_figure('attendance_vs_marks_scatter')
        return fig
    
    def semester_trend_line(self) -> plt.Figure:
        """Line graph of semester-wise trends."""
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        semesters = sorted(self.df['semester'].unique())
        
        # Average marks trend
        marks_trend = self.df.groupby('semester')['marks'].mean()
        axes[0, 0].plot(semesters, marks_trend.values, 'o-', linewidth=2, markersize=8, color='#1f77b4')
        axes[0, 0].set_title('Average Marks Trend', fontweight='bold')
        axes[0, 0].set_xlabel('Semester')
        axes[0, 0].set_ylabel('Average Marks')
        axes[0, 0].grid(True, alpha=0.3)
        
        # Add value labels
        for x, y in zip(semesters, marks_trend.values):
            axes[0, 0].text(x, y + 0.5, f'{y:.1f}', ha='center', fontweight='bold')
        
        # Attendance trend
        att_trend = self.df.groupby('semester')['attendance_percentage'].mean()
        axes[0, 1].plot(semesters, att_trend.values, 'o-', linewidth=2, markersize=8, color='#2ca02c')
        axes[0, 1].axhline(y=75, color='red', linestyle='--', alpha=0.5, label='Threshold (75%)')
        axes[0, 1].set_title('Average Attendance Trend', fontweight='bold')
        axes[0, 1].set_xlabel('Semester')
        axes[0, 1].set_ylabel('Attendance %')
        axes[0, 1].legend()
        axes[0, 1].grid(True, alpha=0.3)
        
        for x, y in zip(semesters, att_trend.values):
            axes[0, 1].text(x, y + 0.5, f'{y:.1f}%', ha='center', fontweight='bold')
        
        # Pass rate trend
        pass_trend = self.df.groupby('semester').apply(lambda x: (x['marks'] >= 40).mean() * 100)
        axes[1, 0].plot(semesters, pass_trend.values, 'o-', linewidth=2, markersize=8, color='#ff7f0e')
        axes[1, 0].set_title('Pass Rate Trend', fontweight='bold')
        axes[1, 0].set_xlabel('Semester')
        axes[1, 0].set_ylabel('Pass Rate %')
        axes[1, 0].grid(True, alpha=0.3)
        
        for x, y in zip(semesters, pass_trend.values):
            axes[1, 0].text(x, y + 0.5, f'{y:.1f}%', ha='center', fontweight='bold')
        
        # Student count trend
        count_trend = self.df.groupby('semester')['student_id'].nunique()
        axes[1, 1].plot(semesters, count_trend.values, 'o-', linewidth=2, markersize=8, color='#d62728')
        axes[1, 1].set_title('Enrolled Students Trend', fontweight='bold')
        axes[1, 1].set_xlabel('Semester')
        axes[1, 1].set_ylabel('Number of Students')
        axes[1, 1].grid(True, alpha=0.3)
        
        for x, y in zip(semesters, count_trend.values):
            axes[1, 1].text(x, y + 0.5, str(y), ha='center', fontweight='bold')
        
        fig.suptitle('Semester-wise Academic Trends', fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        self.save_figure('semester_trends')
        return fig
    
    def department_comparison(self) -> plt.Figure:
        """Compare departments across metrics."""
        fig, axes = plt.subplots(1, 3, figsize=(18, 6))
        
        depts = sorted(self.df['department'].unique())
        colors = [DEPT_COLORS.get(d, '#7f7f7f') for d in depts]
        
        # Average marks by department
        dept_marks = self.df.groupby('department')['marks'].mean()
        bars1 = axes[0].bar(depts, dept_marks.values, color=colors, edgecolor='white')
        for bar, val in zip(bars1, dept_marks.values):
            axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                        f'{val:.1f}', ha='center', fontweight='bold')
        axes[0].set_title('Average Marks by Department', fontweight='bold')
        axes[0].set_ylabel('Average Marks')
        axes[0].set_ylim(0, max(dept_marks.values) * 1.2)
        
        # Average attendance by department
        dept_att = self.df.groupby('department')['attendance_percentage'].mean()
        bars2 = axes[1].bar(depts, dept_att.values, color=colors, edgecolor='white')
        for bar, val in zip(bars2, dept_att.values):
            axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                        f'{val:.1f}%', ha='center', fontweight='bold')
        axes[1].axhline(y=75, color='red', linestyle='--', alpha=0.5)
        axes[1].set_title('Average Attendance by Department', fontweight='bold')
        axes[1].set_ylabel('Attendance %')
        axes[1].set_ylim(0, max(dept_att.values) * 1.2)
        
        # Pass rate by department
        dept_pass = self.df.groupby('department').apply(lambda x: (x['marks'] >= 40).mean() * 100)
        bars3 = axes[2].bar(depts, dept_pass.values, color=colors, edgecolor='white')
        for bar, val in zip(bars3, dept_pass.values):
            axes[2].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                        f'{val:.1f}%', ha='center', fontweight='bold')
        axes[2].set_title('Pass Rate by Department', fontweight='bold')
        axes[2].set_ylabel('Pass Rate %')
        axes[2].set_ylim(0, max(dept_pass.values) * 1.2)
        
        fig.suptitle('Department-wise Performance Comparison', fontsize=16, fontweight='bold', y=1.05)
        plt.tight_layout()
        self.save_figure('department_comparison')
        return fig
    
    def correlation_heatmap(self) -> plt.Figure:
        """Correlation heatmap of numeric variables."""
        fig, ax = plt.subplots(figsize=(10, 8))
        
        numeric_cols = ['marks', 'attendance_percentage', 'credits', 'grade_point',
                       'total_classes', 'attended_classes', 'semester']
        available_cols = [c for c in numeric_cols if c in self.df.columns]
        
        corr_matrix = self.df[available_cols].corr()
        
        mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
        sns.heatmap(corr_matrix, mask=mask, annot=True, fmt='.3f', 
                   cmap='RdBu_r', center=0, square=True, 
                   cbar_kws={'label': 'Correlation Coefficient'}, ax=ax)
        
        ax.set_title('Correlation Matrix', fontsize=16, fontweight='bold', pad=20)
        plt.tight_layout()
        self.save_figure('correlation_heatmap')
        return fig
    
    def grade_heatmap_by_subject(self) -> plt.Figure:
        """Heatmap of grade distribution by subject."""
        fig, ax = plt.subplots(figsize=(12, 8))
        
        grade_order = ['A+', 'A', 'B+', 'B', 'C+', 'C', 'D', 'F']
        subject_grade = pd.crosstab(self.df['subject'], self.df['grade'])
        subject_grade = subject_grade.reindex(columns=grade_order, fill_value=0)
        subject_grade_pct = subject_grade.div(subject_grade.sum(axis=1), axis=0) * 100
        
        sns.heatmap(subject_grade_pct, annot=True, fmt='.1f', cmap='RdYlGn',
                   cbar_kws={'label': 'Percentage'}, ax=ax)
        
        ax.set_title('Grade Distribution by Subject (%)', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Grade', fontsize=12)
        ax.set_ylabel('Subject', fontsize=12)
        
        plt.tight_layout()
        self.save_figure('grade_heatmap_by_subject')
        return fig
    
    def top_students_chart(self, n: int = 10) -> plt.Figure:
        """Horizontal bar chart of top N students."""
        fig, ax = plt.subplots(figsize=(10, 7))
        
        student_avg = self.df.groupby(['student_id', 'student_name'])['marks'].mean().sort_values(ascending=True)
        top_students = student_avg.tail(n)
        
        colors = sns.color_palette("Greens_r", n)
        bars = ax.barh(range(n), top_students.values, color=colors, edgecolor='white')
        
        ax.set_yticks(range(n))
        ax.set_yticklabels([f"{name} ({sid})" for sid, name in top_students.index], fontsize=10)
        
        for i, (bar, val) in enumerate(zip(bars, top_students.values)):
            ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
                   f'{val:.1f}', ha='left', va='center', fontweight='bold')
        
        ax.set_title(f'Top {n} Students by Average Marks', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Average Marks', fontsize=12)
        ax.set_xlim(0, max(top_students.values) * 1.2)
        
        plt.tight_layout()
        self.save_figure(f'top_{n}_students')
        return fig
    
    def at_risk_students_chart(self, n: int = 10) -> plt.Figure:
        """Chart of students needing academic support."""
        fig, ax = plt.subplots(figsize=(10, 7))
        
        student_avg = self.df.groupby(['student_id', 'student_name']).agg(
            avg_marks=('marks', 'mean'),
            avg_attendance=('attendance_percentage', 'mean')
        ).sort_values('avg_marks', ascending=True)
        
        at_risk = student_avg.head(n)
        
        # Color by risk level
        colors = []
        for _, row in at_risk.iterrows():
            if row['avg_marks'] < 40 and row['avg_attendance'] < 75:
                colors.append('#d73027')  # High risk
            elif row['avg_marks'] < 40:
                colors.append('#f46d43')  # Academic risk
            elif row['avg_attendance'] < 75:
                colors.append('#fdae61')  # Attendance risk
            else:
                colors.append('#a6d96a')
        
        bars = ax.barh(range(n), at_risk['avg_marks'].values, color=colors, edgecolor='white')
        
        ax.set_yticks(range(n))
        labels = [f"{name} ({sid})\nMarks: {row['avg_marks']:.1f} | Att: {row['avg_attendance']:.1f}%" 
                 for (sid, name), (_, row) in zip(at_risk.index, at_risk.iterrows())]
        ax.set_yticklabels(labels, fontsize=9)
        
        for i, (bar, val) in enumerate(zip(bars, at_risk['avg_marks'].values)):
            ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
                   f'{val:.1f}', ha='left', va='center', fontweight='bold')
        
        ax.set_title(f'Students Needing Academic Support (Bottom {n})', 
                    fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Average Marks', fontsize=12)
        ax.set_xlim(0, max(at_risk['avg_marks'].values) * 1.5)
        
        # Legend
        from matplotlib.patches import Patch
        legend_elements = [
            Patch(facecolor='#d73027', label='High Risk (Low Marks + Low Att.)'),
            Patch(facecolor='#f46d43', label='Academic Risk (Low Marks)'),
            Patch(facecolor='#fdae61', label='Attendance Risk (Low Att.)')
        ]
        ax.legend(handles=legend_elements, loc='lower right')
        
        plt.tight_layout()
        self.save_figure(f'at_risk_students_{n}')
        return fig
    
    def marks_distribution_by_grade(self) -> plt.Figure:
        """Violin plot of marks distribution by grade."""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        grade_order = ['A+', 'A', 'B+', 'B', 'C+', 'C', 'D', 'F']
        present_grades = [g for g in grade_order if g in self.df['grade'].values]
        
        sns.violinplot(data=self.df[self.df['grade'].isin(present_grades)], 
                      x='grade', y='marks', order=present_grades,
                      palette=[GRADE_COLORS[g] for g in present_grades], ax=ax)
        
        # Add mean markers
        means = self.df.groupby('grade')['marks'].mean()
        for i, grade in enumerate(present_grades):
            ax.plot(i, means[grade], 'D', color='black', markersize=6)
        
        ax.set_title('Marks Distribution by Grade', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Grade', fontsize=12)
        ax.set_ylabel('Marks', fontsize=12)
        
        plt.tight_layout()
        self.save_figure('marks_distribution_by_grade')
        return fig
    
    def subject_attendance_heatmap(self) -> plt.Figure:
        """Heatmap of average attendance by subject and semester."""
        fig, ax = plt.subplots(figsize=(10, 7))
        
        pivot = self.df.pivot_table(
            values='attendance_percentage', index='subject', columns='semester',
            aggfunc='mean', fill_value=0
        )
        
        sns.heatmap(pivot, annot=True, fmt='.1f', cmap='YlOrRd',
                   cbar_kws={'label': 'Attendance %'}, ax=ax)
        
        ax.set_title('Average Attendance by Subject and Semester', 
                    fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Semester', fontsize=12)
        ax.set_ylabel('Subject', fontsize=12)
        
        plt.tight_layout()
        self.save_figure('subject_attendance_heatmap')
        return fig
    
    def performance_radar(self, student_id: str) -> plt.Figure:
        """Radar chart for individual student performance across subjects."""
        student_data = self.df[self.df['student_id'] == student_id]
        if len(student_data) == 0:
            return None
        
        subjects = student_data['subject'].tolist()
        marks = student_data['marks'].tolist()
        attendance = student_data['attendance_percentage'].tolist()
        
        # Normalize to 0-100 scale (already in that range)
        angles = np.linspace(0, 2 * np.pi, len(subjects), endpoint=False).tolist()
        angles += angles[:1]  # Close the loop
        
        marks_norm = marks + marks[:1]
        attendance_norm = attendance + attendance[:1]
        
        fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
        
        ax.plot(angles, marks_norm, 'o-', linewidth=2, label='Marks', color='#1f77b4')
        ax.fill(angles, marks_norm, alpha=0.25, color='#1f77b4')
        
        ax.plot(angles, attendance_norm, 'o-', linewidth=2, label='Attendance', color='#2ca02c')
        ax.fill(angles, attendance_norm, alpha=0.25, color='#2ca02c')
        
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(subjects, fontsize=10)
        ax.set_ylim(0, 100)
        ax.set_title(f'Performance Radar: {student_data["student_name"].iloc[0]} ({student_id})',
                    fontsize=14, fontweight='bold', pad=20)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1))
        
        plt.tight_layout()
        self.save_figure(f'radar_{student_id}')
        return fig
    
    def create_dashboard_summary(self) -> plt.Figure:
        """Create a comprehensive dashboard summary figure."""
        fig = plt.figure(figsize=(20, 14))
        gs = fig.add_gridspec(3, 4, hspace=0.3, wspace=0.3)
        
        # 1. Grade Distribution (top-left, span 2 cols)
        ax1 = fig.add_subplot(gs[0, :2])
        grade_counts = self.df['grade'].value_counts().sort_index()
        colors = [GRADE_COLORS.get(g, '#7f7f7f') for g in grade_counts.index]
        ax1.bar(grade_counts.index, grade_counts.values, color=colors, edgecolor='white')
        ax1.set_title('Grade Distribution', fontweight='bold', fontsize=14)
        ax1.set_ylabel('Count')
        
        # 2. Subject Performance (top-right, span 2 cols)
        ax2 = fig.add_subplot(gs[0, 2:])
        subject_avg = self.df.groupby('subject')['marks'].mean().sort_values()
        ax2.barh(subject_avg.index, subject_avg.values, color=sns.color_palette("viridis", len(subject_avg)))
        ax2.set_title('Average Marks by Subject', fontweight='bold', fontsize=14)
        ax2.set_xlabel('Average Marks')
        
        # 3. Semester Trends (middle row, span 2 cols)
        ax3 = fig.add_subplot(gs[1, :2])
        semesters = sorted(self.df['semester'].unique())
        marks_trend = self.df.groupby('semester')['marks'].mean()
        att_trend = self.df.groupby('semester')['attendance_percentage'].mean()
        ax3_twin = ax3.twinx()
        ax3.plot(semesters, marks_trend.values, 'o-', color='#1f77b4', label='Avg Marks')
        ax3_twin.plot(semesters, att_trend.values, 's-', color='#2ca02c', label='Avg Attendance')
        ax3.set_title('Semester Trends', fontweight='bold', fontsize=14)
        ax3.set_xlabel('Semester')
        ax3.set_ylabel('Average Marks', color='#1f77b4')
        ax3_twin.set_ylabel('Attendance %', color='#2ca02c')
        ax3.legend(loc='upper left')
        ax3_twin.legend(loc='upper right')
        
        # 4. Department Comparison (middle-right)
        ax4 = fig.add_subplot(gs[1, 2])
        depts = sorted(self.df['department'].unique())
        dept_marks = self.df.groupby('department')['marks'].mean()
        colors_dept = [DEPT_COLORS.get(d, '#7f7f7f') for d in depts]
        ax4.bar(depts, dept_marks.values, color=colors_dept)
        ax4.set_title('Avg Marks by Department', fontweight='bold', fontsize=12)
        ax4.tick_params(axis='x', rotation=45)
        
        # 5. Pass Rate by Dept (middle-right)
        ax5 = fig.add_subplot(gs[1, 3])
        dept_pass = self.df.groupby('department').apply(lambda x: (x['marks'] >= 40).mean() * 100)
        ax5.bar(depts, dept_pass.values, color=colors_dept)
        ax5.set_title('Pass Rate by Department', fontweight='bold', fontsize=12)
        ax5.tick_params(axis='x', rotation=45)
        
        # 6. Attendance Distribution (bottom-left)
        ax6 = fig.add_subplot(gs[2, 0])
        ax6.hist(self.df['attendance_percentage'], bins=15, color='#2ca02c', alpha=0.7, edgecolor='white')
        ax6.axvline(x=75, color='red', linestyle='--', label='Threshold')
        ax6.set_title('Attendance Distribution', fontweight='bold', fontsize=12)
        ax6.set_xlabel('Attendance %')
        ax6.legend()
        
        # 7. Marks vs Attendance (bottom-left-middle)
        ax7 = fig.add_subplot(gs[2, 1])
        ax7.scatter(self.df['attendance_percentage'], self.df['marks'], alpha=0.5, s=10)
        z = np.polyfit(self.df['attendance_percentage'], self.df['marks'], 1)
        x_line = np.linspace(40, 100, 100)
        ax7.plot(x_line, z[0]*x_line + z[1], 'r--', label=f'Slope: {z[0]:.2f}')
        ax7.set_title('Attendance vs Marks', fontweight='bold', fontsize=12)
        ax7.set_xlabel('Attendance %')
        ax7.set_ylabel('Marks')
        ax7.legend()
        
        # 8. Top 5 Students (bottom-right-middle)
        ax8 = fig.add_subplot(gs[2, 2])
        student_avg = self.df.groupby(['student_id', 'student_name'])['marks'].mean().sort_values(ascending=False).head(5)
        ax8.barh(range(5), student_avg.values[::-1], color=sns.color_palette("Greens", 5))
        ax8.set_yticks(range(5))
        ax8.set_yticklabels([f"{n} ({s})" for s, n in student_avg.index[::-1]], fontsize=8)
        ax8.set_title('Top 5 Students', fontweight='bold', fontsize=12)
        
        # 9. At Risk Count (bottom-right)
        ax9 = fig.add_subplot(gs[2, 3])
        student_stats = self.df.groupby('student_id').agg(
            avg_marks=('marks', 'mean'),
            avg_attendance=('attendance_percentage', 'mean')
        )
        risk_counts = {
            'On Track': ((student_stats['avg_marks'] >= 50) & (student_stats['avg_attendance'] >= 75)).sum(),
            'Academic Risk': ((student_stats['avg_marks'] < 50) & (student_stats['avg_attendance'] >= 75)).sum(),
            'Attendance Risk': ((student_stats['avg_marks'] >= 50) & (student_stats['avg_attendance'] < 75)).sum(),
            'High Risk': ((student_stats['avg_marks'] < 50) & (student_stats['avg_attendance'] < 75)).sum()
        }
        colors_risk = ['#1a9641', '#fdae61', '#f46d43', '#d73027']
        ax9.pie(risk_counts.values(), labels=risk_counts.keys(), colors=colors_risk, autopct='%1.0f%%')
        ax9.set_title('Student Risk Categories', fontweight='bold', fontsize=12)
        
        fig.suptitle('Academic Performance Analytics Dashboard', fontsize=20, fontweight='bold', y=0.98)
        self.save_figure('dashboard_summary')
        return fig
    
    def generate_all_visualizations(self) -> Dict[str, str]:
        """Generate all standard visualizations."""
        print("Generating all visualizations...")
        
        self.grade_distribution_bar()
        self.grade_distribution_pie()
        self.subject_performance_bar()
        self.subject_performance_box()
        self.attendance_histogram()
        self.attendance_vs_marks_scatter()
        self.semester_trend_line()
        self.department_comparison()
        self.correlation_heatmap()
        self.grade_heatmap_by_subject()
        self.top_students_chart(10)
        self.at_risk_students_chart(10)
        self.marks_distribution_by_grade()
        self.subject_attendance_heatmap()
        self.create_dashboard_summary()
        
        # Generate radar charts for top 3 and bottom 3 students
        student_avg = self.df.groupby(['student_id', 'student_name'])['marks'].mean().sort_values()
        for sid, _ in student_avg.head(3).index:
            self.performance_radar(sid)
        for sid, _ in student_avg.tail(3).index:
            self.performance_radar(sid)
        
        print(f"All visualizations saved to {self.output_dir}")
        return self.figures


def create_visualizations(df: pd.DataFrame, output_dir: str = '../reports/figures') -> Dict[str, str]:
    """Convenience function to create all visualizations."""
    viz = Visualizer(df, output_dir)
    return viz.generate_all_visualizations()


if __name__ == '__main__':
    from generate_data import generate_student_records
    df = generate_student_records()
    create_visualizations(df)