# User Manual

## Academic Performance Analytics Dashboard

### Version: 1.0
### For: Educators, Administrators, Academic Analysts

---

## Table of Contents

1. [Getting Started](#1-getting-started)
2. [Dashboard Overview](#2-dashboard-overview)
3. [Navigation Guide](#3-navigation-guide)
4. [Using Filters](#4-using-filters)
5. [Tab Reference](#5-tab-reference)
6. [Generating Reports](#6-generating-reports)
7. [Interpreting Visualizations](#7-interpreting-visualizations)
8. [Keyboard Shortcuts](#8-keyboard-shortcuts)
9. [Troubleshooting](#9-troubleshooting)
10. [FAQ](#10-faq)

---

## 1. Getting Started

### 1.1 System Requirements
- **Browser**: Chrome 90+, Firefox 88+, Safari 14+, Edge 90+
- **Screen Resolution**: Minimum 1366×768 (1920×1080 recommended)
- **Internet**: Required for initial load (local deployment doesn't need internet)

### 1.2 Accessing the Dashboard

#### Local Installation
```bash
# 1. Navigate to project directory
cd academic-analytics-dashboard

# 2. Install dependencies (one-time)
pip install -r requirements.txt

# 3. Generate sample data (one-time)
python src/generate_data.py

# 4. Launch dashboard
streamlit run dashboard/app.py
```

The dashboard will open at `http://localhost:8501`

#### Cloud Deployment
Visit the provided URL (e.g., `https://your-app.streamlit.app`)

### 1.3 First-Time Setup
On first launch:
1. Data is automatically generated (200 students, 4 semesters, 8 subjects)
2. Cleaning pipeline runs automatically
3. Dashboard loads with default view showing all data

---

## 2. Dashboard Overview

### 2.1 Layout Structure

```
┌─────────────────────────────────────────────────────────────────┐
│  📊 Academic Performance Analytics Dashboard        [Filters ▼] │
├─────────────────────────────────────────────────────────────────┤
│  👥 200    📝 6,400    📊 67.3    📅 84.2%    ✅ 78.5%          │
│  Students Records  Avg Marks  Avg Att.    Pass Rate            │
├─────────────────────────────────────────────────────────────────┤
│  [Overview] [Students] [Subjects] [Departments] [Attendance] [Risk] │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│                        TAB CONTENT                              │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 Key Metric Cards (Top Row)
| Metric | Description | Healthy Range |
|--------|-------------|---------------|
| **Total Students** | Unique student count | Context dependent |
| **Total Records** | All subject-semester records | Context dependent |
| **Avg Marks** | Mean across all records | > 60 (Good) |
| **Avg Attendance** | Mean attendance % | > 75% (Minimum) |
| **Pass Rate** | % of records with marks ≥ 40 | > 80% (Target) |

---

## 3. Navigation Guide

### 3.1 Sidebar Filters (Left Panel)
Access via the `Filters` expander in the sidebar:

| Filter | Options | Default |
|--------|---------|---------|
| **Department** | All, Science, Engineering, Arts, Commerce | All |
| **Semester** | All, Sem 1, Sem 2, Sem 3, Sem 4 | All |
| **Subject** | All, Mathematics, Physics, Chemistry, Biology, Computer Science, English, History, Economics | All |

### 3.2 Main Tabs (Top Navigation)
Click any tab to switch views:

| Tab | Icon | Purpose |
|-----|------|---------|
| **Overview** | 📈 | Executive summary with key charts |
| **Students** | 👨‍🎓 | Individual student deep-dive |
| **Subjects** | 📚 | Subject-wise performance analysis |
| **Departments** | 🏫 | Department comparisons |
| **Attendance** | 📅 | Attendance patterns & correlations |
| **Risk Analysis** | ⚠️ | At-risk student identification |

### 3.3 Reports Section (Sidebar)
Expand `📋 Reports & Export` in sidebar for:
- Full analysis report generation
- CSV data export
- Quick statistics reference

---

## 4. Using Filters

### 4.1 Applying Filters
1. Click the `Filters` expander in the left sidebar
2. Select desired values from dropdowns
3. Dashboard updates automatically

### 4.2 Filter Combinations
- **Single filter**: e.g., Department = Science
- **Multiple filters**: e.g., Department = Engineering AND Semester = Sem 2
- **All filters**: Most specific view

### 4.3 Filter Indicators
- Blue info banner shows: "Showing X records (filtered from Y total)"
- Metric cards reflect filtered data
- All charts update to filtered subset

### 4.4 Clearing Filters
- Set all dropdowns to "All"
- Or refresh the page (F5)

---

## 5. Tab Reference

### 5.1 Overview Tab 📈

**Purpose**: Executive dashboard for quick insights

**Components**:
1. **Grade Distribution** (Bar Chart)
   - Shows count of each grade (A+ through F)
   - Color-coded by performance level
   - Hover for exact counts

2. **Subject Performance** (Horizontal Bar)
   - Average marks per subject
   - Sorted lowest to highest
   - Identifies struggling subjects

3. **Semester Trends** (Three Line Charts)
   - **Average Marks**: Academic performance over time
   - **Attendance**: Participation trends
   - **Pass Rate**: Success rate trends

**Use Cases**:
- Monthly/quarterly academic reviews
- Board presentations
- Quick health check

### 5.2 Students Tab 👨‍🎓

**Purpose**: Individual student analysis

**Components**:
1. **Student Selector**
   - Dropdown with "Name (ID)" format
   - Search by typing

2. **Key Metrics** (4 Cards)
   - Average Marks
   - Average Attendance
   - Weighted GPA (credit-weighted)
   - Pass Rate

3. **Subject Performance** (Bar Chart)
   - Marks per subject with grade colors
   - Pass threshold line (40 marks)
   - Exact values on bars

4. **Performance Radar** (Polar Chart)
   - Dual axis: Marks (blue) + Attendance (green)
   - Compares across all subjects
   - Identifies strengths/weaknesses

5. **Detailed Records Table**
   - Semester, Subject, Credits, Marks, Grade, Grade Points, Attendance
   - Sortable by any column

**Use Cases**:
- Student counseling sessions
- Parent-teacher meetings
- Academic advising
- Scholarship evaluations

### 5.3 Subjects Tab 📚

**Purpose**: Subject-wise performance deep-dive

**Components**:
1. **Subject Selector**
   - Choose any of 8 subjects

2. **Subject Metrics** (4 Cards)
   - Average Marks
   - Pass Rate
   - Standard Deviation
   - Average Attendance

3. **Marks Distribution** (Histogram)
   - Frequency of marks
   - Pass threshold (40) and mean lines

4. **Grade Distribution** (Pie Chart)
   - Proportional grade breakdown
   - Color-coded by grade

5. **Semester Comparison** (Combo Chart)
   - Bars: Student count per semester
   - Lines: Avg marks & attendance trends

6. **Top/Bottom Students Tables**
   - Top 5 performers in subject
   - Bottom 5 needing support

**Use Cases**:
- Curriculum review
- Faculty performance evaluation
- Resource allocation decisions
- Exam difficulty calibration

### 5.4 Departments Tab 🏫

**Purpose**: Cross-department comparison

**Components**:
1. **Department Comparison** (Grouped Bar)
   - Avg Marks, Avg Attendance, Pass Rate
   - Side-by-side for all 4 departments

2. **Student Distribution** (Pie Chart)
   - Enrollment share by department

3. **Department Statistics Table**
   - Students, Records, Avg Marks, Attendance, Pass Rate, Credits

4. **Subject Performance by Department** (Grouped Bar)
   - Each subject split by department
   - Identifies departmental strengths

**Use Cases**:
- Inter-departmental benchmarking
- Resource allocation
- Strategic planning
- Accreditation reporting

### 5.5 Attendance Tab 📅

**Purpose**: Attendance analysis & correlation

**Components**:
1. **Attendance Metrics** (4 Cards)
   - Overall Average
   - Below 75% (Minimum threshold)
   - Below 60% (Critical)
   - Above 90% (Excellent)

2. **Attendance Distribution** (Histogram)
   - Color-coded bands (Poor to Excellent)
   - Threshold and mean lines

3. **Attendance Categories** (Bar Chart)
   - 5 bands: Poor, Below Avg, Average, Good, Excellent
   - Student counts per band

4. **Attendance vs Marks** (Scatter Plot)
   - Each point = one record
   - Colored by grade
   - Trend line with correlation
   - Quadrant lines (75% attendance, 40 marks)

5. **Semester Attendance Trend** (Line Chart)
   - Average attendance over semesters
   - 75% threshold reference

**Use Cases**:
- Attendance policy evaluation
- Early warning system
- Correlation studies
- Compliance reporting

### 5.6 Risk Analysis Tab ⚠️

**Purpose**: Identify students needing intervention

**Components**:
1. **Risk Summary** (4 Color-coded Cards)
   - 🟢 On Track (Green)
   - 🟡 Attendance Risk (Yellow)
   - 🟠 Academic Risk (Orange)
   - 🔴 High Risk (Red)

2. **Risk Scatter Plot**
   - X: Attendance %, Y: Average Marks
   - Point size = Risk Score
   - Color = Risk Category
   - Quadrant lines at thresholds

3. **High-Risk Students Table**
   - Sorted by Risk Score (highest first)
   - Name, ID, Department, Marks, Attendance, Category, Score

4. **Risk by Department** (Stacked Bar)
   - Department-wise risk distribution
   - Identifies departmental issues

**Risk Categories**:
| Category | Criteria | Action |
|----------|----------|--------|
| 🟢 On Track | Marks ≥ 50 & Attendance ≥ 75% | Monitor |
| 🟡 Attendance Risk | Marks ≥ 50 & Attendance < 75% | Attendance counseling |
| 🟠 Academic Risk | Marks < 50 & Attendance ≥ 75% | Academic support |
| 🔴 High Risk | Marks < 50 & Attendance < 75% | Immediate intervention |

**Risk Score Formula**:
```
Risk Score = 0.6 × (100 - Avg Marks) + 0.4 × (100 - Avg Attendance)
Range: 0 (no risk) to 100 (maximum risk)
```

**Use Cases**:
- Early intervention programs
- Academic probation decisions
- Resource targeting
- Retention improvement

---

## 6. Generating Reports

### 6.1 Full Analysis Report
1. Expand `📋 Reports & Export` in sidebar
2. Click **"📊 Generate Full Analysis Report"**
3. Wait for completion (shows spinner)
4. View summary statistics in dashboard
5. CSV files saved to `reports/exports/`

**Generated Files**:
- `student_performance.csv` - Per-student metrics
- `subject_performance.csv` - Per-subject metrics
- `semester_performance.csv` - Per-semester metrics
- `department_performance.csv` - Per-department metrics
- `grade_analysis_*.csv` - Grade distributions

### 6.2 Export Data to CSV
1. Click **"📈 Export Data to CSV"**
2. Files saved to `reports/exports/`
3. Success message shows file count

### 6.3 Quick Statistics Reference
Always visible in Reports section:
- Dataset information table
- Grade scale reference table

---

## 7. Interpreting Visualizations

### 7.1 Color Coding Guide

**Grades** (consistent across all charts):
- 🟢 **Green shades**: A+, A, B+, B (Pass with distinction)
- 🟡 **Yellow/Orange**: C+, C, D (Pass but needs improvement)
- 🔴 **Red**: F (Fail)

**Departments**:
- 🔵 **Blue**: Science
- 🟠 **Orange**: Engineering
- 🟢 **Green**: Arts
- 🔴 **Red**: Commerce

**Risk Levels**:
- 🟢 Green: On Track
- 🟡 Yellow: Attendance Risk
- 🟠 Orange: Academic Risk
- 🔴 Red: High Risk

### 7.2 Reading Charts

**Bar Charts**:
- Height = value
- Hover for exact numbers
- Colors indicate categories

**Line Charts**:
- Trend over time (semesters)
- Multiple lines = comparison
- Markers = data points

**Scatter Plots**:
- Each dot = one record/student
- Position = X vs Y values
- Color = category (grade, department, risk)
- Size = additional dimension (risk score)

**Histograms**:
- Bars = frequency in range
- Shape = distribution type
- Lines = thresholds/means

**Pie Charts**:
- Slice size = proportion
- Legend shows categories
- Percentages on hover

**Heatmaps**:
- Color intensity = value
- Darker = higher (or lower based on scale)
- Numbers in cells = exact values

**Radar Charts**:
- Axes = subjects
- Distance from center = performance
- Blue area = Marks, Green area = Attendance
- Compare shapes for balance

### 7.3 Key Thresholds to Remember
| Metric | Threshold | Significance |
|--------|-----------|--------------|
| Marks | 40 | Pass/Fail boundary |
| Marks | 50 | Academic Risk boundary |
| Marks | 60 | Good performance |
| Marks | 75 | Very Good |
| Marks | 90 | Excellent |
| Attendance | 60% | Critical |
| Attendance | 75% | Minimum requirement |
| Attendance | 90% | Excellent |
| GPA | 5.0 | Minimum for progression |
| GPA | 7.0 | Good standing |
| GPA | 9.0 | Dean's list |

---

## 8. Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `F5` / `Ctrl+R` | Refresh dashboard (reset filters) |
| `Tab` | Navigate between interactive elements |
| `Enter` | Activate focused button/dropdown |
| `Esc` | Close dropdown/modal |
| `Ctrl+F` | Browser find (search in tables) |
| `Ctrl+P` | Print current view |
| `Ctrl++` / `Ctrl+-` | Zoom in/out |

---

## 9. Troubleshooting

### 9.1 Common Issues

| Problem | Solution |
|---------|----------|
| **Dashboard won't load** | Check terminal for errors. Run `python src/generate_data.py` first. |
| **Charts not showing** | Hard refresh (`Ctrl+Shift+R`). Check browser console for JS errors. |
| **Data seems wrong** | Verify filters. Check "Showing X records" banner. |
| **Slow performance** | Reduce dataset size in `generate_data.py` (N_STUDENTS). |
| **Export fails** | Check `reports/exports/` directory permissions. |
| **Missing dependencies** | Run `pip install -r requirements.txt` |

### 9.2 Error Messages

| Error | Meaning | Fix |
|-------|---------|-----|
| `ModuleNotFoundError: streamlit` | Streamlit not installed | `pip install streamlit` |
| `FileNotFoundError: student_records_cleaned.csv` | Data not generated | Run `python src/generate_data.py` |
| `KeyError: 'column_name'` | Column missing from data | Re-run data generation |
| `MemoryError` | Dataset too large | Reduce N_STUDENTS in generate_data.py |

### 9.3 Getting Help
1. Check this manual's FAQ section
2. Review Technical Documentation
3. Check GitHub Issues (if deployed)
4. Contact system administrator

---

## 10. FAQ

### General Questions

**Q: How often is data updated?**
A: In this demo, data is static (generated once). In production, connect to your SIS/LMS for real-time updates.

**Q: Can I add more students/subjects?**
A: Yes, modify `N_STUDENTS`, `N_SUBJECTS` in `src/generate_data.py` and re-run.

**Q: Is the data real?**
A: No, this uses synthetic data with realistic distributions for demonstration.

**Q: Can I export charts as images?**
A: Yes, use Plotly's camera icon on any interactive chart, or right-click static charts.

### Dashboard Usage

**Q: Why don't my filters work?**
A: Ensure you've selected values from dropdowns. The dashboard updates automatically.

**Q: How do I compare two specific students?**
A: Use the Students tab, note metrics for first student, then select second student.

**Q: What does "Weighted GPA" mean?**
A: GPA weighted by subject credits: Σ(grade_point × credits) / Σ(credits)

**Q: Can I see historical data for a student?**
A: Yes, the Detailed Records table in Students tab shows all semesters.

### Analysis Questions

**Q: How is "Risk Score" calculated?**
A: `0.6 × (100 - avg_marks) + 0.4 × (100 - avg_attendance)`. Higher = more risk.

**Q: What's the difference between Academic Risk and Attendance Risk?**
A: Academic Risk = low marks but good attendance. Attendance Risk = good marks but low attendance.

**Q: Why does a subject have low pass rate?**
A: Check Subject tab → Marks Distribution. Could be difficulty, teaching, or student preparation.

**Q: How do I identify the best department?**
A: Departments tab → Department Comparison chart. Look at all three metrics.

### Technical Questions

**Q: Can I run this on a server?**
A: Yes, deploy via Streamlit Cloud, Docker, or any Python hosting.

**Q: How do I customize the grade scale?**
A: Modify `GRADE_SCALE` and `GRADE_POINTS` in `src/generate_data.py`.

**Q: Can I connect to a real database?**
A: Yes, replace `load_data()` in `dashboard/app.py` with your database query.

**Q: Is there an API?**
A: The analysis modules (`numpy_analysis.py`, `pandas_analysis.py`) can be imported as libraries.

---

## Appendix: Glossary

| Term | Definition |
|------|------------|
| **GPA** | Grade Point Average (weighted by credits) |
| **Pass Rate** | Percentage of records with marks ≥ 40 |
| **Weighted GPA** | GPA where each subject's weight = its credits |
| **Risk Score** | Composite metric (0-100) indicating intervention need |
| **IQR** | Interquartile Range (Q3 - Q1), used for outlier detection |
| **Z-Score** | Standardized score: (value - mean) / std dev |
| **Correlation** | Statistical relationship between two variables (-1 to 1) |
| **Percentile** | Value below which a percentage of observations fall |
| **Outlier** | Data point significantly different from others |
| **Imputation** | Filling missing values with estimated ones |

---

## Support Information

**Documentation Version**: 1.0  
**Last Updated**: November 2026  
**Project**: Academic Performance Analytics Dashboard  
**Course**: Student Record and Academic Management System  

For technical issues, refer to [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md)

---

*User Manual v1.0 - Academic Performance Analytics Dashboard*