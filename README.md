# Norton Hospital EMR System (Python)

## Overview
This project is a Python-based Electronic Medical Records (EMR) system that simulates how healthcare data can be collected, cleaned, analyzed, and visualized to support decision-making.

The system integrates data from a REST API, processes patient information, and generates insights through analysis and visualizations.

## Objective
The goal of this project is to demonstrate how raw healthcare data can be transformed into meaningful insights using Python and data analysis tools.

## Tools & Technologies
- Python
- pandas (data processing)
- matplotlib (data visualization)
- requests (API integration)

## Key Features

### 1. Data Fetching & Cleaning
- Retrieves patient data from an external API
- Cleans and standardizes fields such as names and emails
- Simulates patient age data for analysis

### 2. Data Analysis
- Total number of patients
- Unique email domain analysis
- Condition frequency simulation (Flu, Hypertension, Diabetes)
- Average age calculation

### 3. Data Visualization
- Bar chart of condition prevalence
- Pie chart of condition distribution (NEW FEATURE)
- Age distribution histogram
- Filtered age histogram (based on user input)

### 4. Interactive Menu System
- User-friendly menu for navigating features
- Input validation for user entries
- Option to fetch data, analyze, filter, or exit

### 5. Data Filtering (Enhanced Feature)
- Filter patients by age range
- Generate filtered analysis and visualizations

### 6. Output & Reporting
- Saves analysis results to text files:
  - `analysis_summary.txt`
  - `filtered_analysis_summary.txt`
- Generates visualization files:
  - `conditions_plot.png`
  - `conditions_pie.png`
  - `age_distribution.png`

## How to Run

1. Clone or download this repository
2. Install required libraries:
   ```bash
   pip install -r requirements.txt


   ## Example Workflow

1. Fetch patient data from API  
2. View overall analysis  
3. Filter patients by age range  
4. Generate reports and visualizations  

## Business Value

This project demonstrates how raw data can be transformed into actionable insights through analysis and visualization.

Although built in a healthcare context, the same approach applies to business intelligence in industries like retail, where data is used to understand behavior, improve performance, and support decision-making.

## Skills Demonstrated

- Data analysis with pandas  
- Data visualization with matplotlib  
- API integration using requests  
- Error handling and input validation  
- Modular programming using functions  
- Building interactive applications  

## Future Improvements

- Integration with real datasets  
- Interactive dashboards (Power BI or Tableau)  
- Real-time data processing  
- Database integration using SQL  

## Author

Lesley Muzavazi  
