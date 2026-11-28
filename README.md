# Academic Performance Analytics Dashboard

A comprehensive Student Record and Academic Management System with advanced analytics capabilities, built as part of the academic curriculum project.

## 📋 Project Overview

This project extends a Student Record Management System into a complete analytics application capable of analyzing academic records and presenting insights through professional visualizations and an interactive dashboard.

### Objectives
- Analyze academic records to generate actionable insights
- Import, clean, analyze, and visualize data using Python
- Combine software development with data analysis
- Create a professional Academic Performance Dashboard

## 🏗️ Project Structure

```
academic-analytics-dashboard/
├── data/                    # Generated datasets (CSV, Excel)
├── notebooks/               # Jupyter notebooks for analysis
│   ├── 01_Data_Generation_and_Cleaning.ipynb
│   ├── 02_NumPy_Analysis.ipynb
│   ├── 03_Pandas_Analysis.ipynb
│   └── 04_Data_Visualization.ipynb
├── src/                     # Source code modules
│   ├── generate_data.py     # Synthetic data generation
│   ├── data_cleaning.py     # Data cleaning pipeline
│   ├── numpy_analysis.py    # NumPy statistical analysis
│   ├── pandas_analysis.py   # Pandas data manipulation
│   └── visualizations.py    # Matplotlib/Seaborn visualizations
├── dashboard/               # Streamlit dashboard
│   └── app.py              # Main dashboard application
├── docs/                    # Documentation
├── reports/                 # Generated reports and figures
│   ├── exports/            # CSV exports
│   └── figures/            # Visualization images
├── tests/                   # Unit tests
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
# Clone or navigate to project directory
cd academic-analytics-dashboard

# Install dependencies
pip install -r requirements.txt

# Generate data and run analysis
python src/generate_data.py

# Run Jupyter notebooks
jupyter notebook notebooks/

# Launch dashboard
streamlit run dashboard/app.py
```

## 📊 Features

### Data Generation
- **200 students** across 4 departments (Science, Engineering, Arts, Commerce)
- **8 subjects** with varying credits and difficulty levels
- **4 semesters** of academic records
- Realistic distributions for marks, attendance, and grades

### Data Cleaning
- Missing value handling
- Duplicate removal
- Data validation (marks 0-100, attendance 0-100%)
- Grade consistency checking
- Outlier detection and capping
- Derived column creation (performance categories, risk levels)

### NumPy Analysis
- Descriptive statistics (mean, median, std, skewness, kurtosis)
- Subject-wise, semester-wise, department-wise statistics
- Student performance metrics with weighted GPA
- Top/bottom performer identification
- Grade distribution analysis
- Correlation matrix computation
- Percentile analysis
- Outlier detection (IQR method)
- Z-score and Min-Max normalization

### Pandas Analysis
- Comprehensive data inspection
- Advanced filtering and sorting
- GroupBy aggregations (subject, student, semester, department)
- Grade distribution analysis (overall, by subject, by semester, by department)
- Attendance analysis with categorization
- Subject performance ranking and difficulty index
- Student risk assessment (academic + attendance)
- Correlation matrix
- Pivot tables for multi-dimensional analysis
- Time series trend analysis

### Visualizations (Matplotlib & Seaborn)
- Grade distribution (bar chart, pie chart)
- Subject performance (bar chart, box plot)
- Attendance distribution (histogram)
- Attendance vs Marks correlation (scatter with regression)
- Semester trends (line graphs)
- Department comparisons
- Correlation heatmap
- Grade distribution heatmaps (by subject, by department)
- Top performers chart
- At-risk students chart
- Marks distribution by grade (violin plot)
- Individual student radar charts
- Comprehensive dashboard summary

### Interactive Dashboard (Streamlit + Plotly)
- **Overview**: Key metrics, grade distribution, subject performance, semester trends
- **Student Analysis**: Individual student performance, radar charts, detailed records
- **Subject Analysis**: Subject-wise metrics, distributions, semester comparisons, top/bottom students
- **Department Analysis**: Department comparisons, subject performance by department
- **Attendance Analysis**: Distribution, categories, correlation with marks, trends
- **Risk Analysis**: Student risk categorization, scatter plot, high-risk student lists
- **Reports**: Export functionality, quick statistics

## 📈 Key Metrics Tracked

- **Student Level**: Average marks, weighted GPA, attendance, pass rate, risk score
- **Subject Level**: Average marks, pass rate, difficulty index, grade distribution
- **Semester Level**: Trends in marks, attendance, pass rates, enrollment
- **Department Level**: Comparative performance across all metrics
- **Institutional Level**: Overall statistics, grade distribution, correlation insights

## 🎯 Deliverables

1. ✅ Complete Student Record and Academic Management System
2. ✅ Student Dataset (raw & cleaned)
3. ✅ NumPy Analysis Notebook
4. ✅ Pandas Analysis Notebook
5. ✅ Data Cleaning Report
6. ✅ Exploratory Data Analysis Report
7. ✅ Data Visualization Report
8. ✅ Academic Performance Dashboard
9. ✅ Technical Documentation
10. ✅ User Manual
11. ✅ GitHub Repository Ready
12. ✅ Final Project Presentation Ready

## 📚 Documentation

- [Technical Documentation](docs/TECHNICAL_DOCUMENTATION.md)
- [User Manual](docs/USER_MANUAL.md)
- [Data Dictionary](docs/DATA_DICTIONARY.md)
- [API Reference](docs/API_REFERENCE.md)

## 🛠️ Technology Stack

| Category | Technologies |
|----------|--------------|
| **Core Language** | Python 3.8+ |
| **Data Processing** | NumPy, Pandas |
| **Visualization** | Matplotlib, Seaborn, Plotly |
| **Dashboard** | Streamlit |
| **Data Storage** | CSV, Excel (OpenPyXL) |
| **Notebooks** | Jupyter |
| **Testing** | pytest |

## 📝 Data Dictionary

| Column | Type | Description |
|--------|------|-------------|
| student_id | string | Unique student identifier (STU0001-STU0200) |
| student_name | string | Student full name |
| department | string | Academic department (Science/Engineering/Arts/Commerce) |
| section | string | Class section (A/B/C/D) |
| admission_year | int | Year of admission |
| semester | int | Semester number (1-4) |
| semester_label | string | Semester label (Sem 1, Sem 2, etc.) |
| academic_year | string | Academic year (e.g., 2023-24) |
| subject | string | Subject name |
| credits | int | Subject credits |
| marks | int | Marks obtained (0-100) |
| grade | string | Letter grade (A+ to F) |
| grade_point | int | Grade points (10 to 0) |
| total_classes | int | Total classes held |
| attended_classes | int | Classes attended |
| attendance_percentage | float | Attendance percentage |

## 🔮 Future Enhancements

- [ ] Machine Learning models for grade prediction
- [ ] Real-time data integration with LMS
- [ ] Mobile-responsive dashboard
- [ ] Automated report scheduling
- [ ] Multi-institution support
- [ ] Advanced forecasting (enrollment, performance)
- [ ] Parent/guardian portal
- [ ] Integration with attendance systems (biometric, RFID)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is developed for academic purposes as part of the curriculum.

## 👨‍💻 Author

**Student Name** - Academic Performance Analytics Dashboard Project

---

*Built with ❤️ using Python, NumPy, Pandas, Matplotlib, Seaborn, Plotly, and Streamlit*