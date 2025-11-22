# Case Study: Gender-Based Employment Analysis in Pakistan (2023)

## Project Overview

This case study presents a comprehensive analysis of gender-based employment data across Pakistan's provinces, divisions, and districts for the year 2023. The project demonstrates advanced data preprocessing, feature engineering, and complex visualization techniques using Python libraries.

## Dataset Information

- **Dataset Name**: Gender-Based Employment in Pakistan 2023
- **Dataset Location**: `Data/GenderBasedEmploymentInPakistan2023.csv`
- **Dataset Source**: Publicly available dataset
- **Dataset Size**: 4,732 rows × 8 columns
- **Key Variables**:
  - Geographic: Province, Division, District
  - Categorical: Indicator, Area Type (Rural/Urban/All Areas)
  - Numerical: Total, Male, Female (employment metrics)

## Project Structure

```
DAV/
├── Data/
│   └── GenderBasedEmploymentInPakistan2023.csv
├── visualizations/
│   ├── vis1_employment_gap_heatmap.png
│   ├── vis2_participation_rate_interactive.html
│   ├── vis3_unemployment_analysis.png
│   ├── vis4_sector_employment.png
│   ├── vis5_literacy_employment_correlation.png
│   ├── vis6_formal_informal_employment.html
│   ├── vis7_employment_status_distribution.png
│   ├── vis8_working_hours_analysis.png
│   ├── vis9_geographic_distribution.html
│   └── vis10_underemployment_analysis.html
├── case_study_analysis.py
├── generate_report.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project**:
   ```bash
   cd DAV
   ```

2. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**:
   ```bash
   python -c "import pandas, numpy, matplotlib, seaborn, plotly; print('All packages installed successfully!')"
   ```

## Usage

### Running the Analysis

1. **Execute the main analysis script**:
   ```bash
   python case_study_analysis.py
   ```

   This will:
   - Load and clean the dataset
   - Perform feature engineering
   - Generate 10 complex visualizations
   - Save all visualizations to the `visualizations/` folder
   - Display summary statistics

2. **Generate PDF Report** (optional):
   ```bash
   python generate_report.py
   ```

### Expected Output

The script generates:
- **10 Static Visualizations** (PNG format, 300 DPI)
- **4 Interactive Visualizations** (HTML format, viewable in web browser)
- **Console output** with summary statistics and insights

## Visualizations Overview

### 1. Gender Employment Gap Heatmap
- **Type**: Heatmap
- **Library**: Seaborn
- **Insight**: Visualizes the employment gap between males and females across provinces and area types

### 2. Labor Force Participation Rate
- **Type**: Interactive Grouped Bar Chart
- **Library**: Plotly
- **Insight**: Compares participation rates by gender, province, and area type

### 3. Unemployment Rate Analysis
- **Type**: Multi-panel (Scatter + Box Plot)
- **Library**: Matplotlib + Seaborn
- **Insight**: Analyzes unemployment patterns and gender disparities

### 4. Employment by Economic Sector
- **Type**: Stacked Bar Chart
- **Library**: Matplotlib
- **Insight**: Shows distribution across Agriculture, Industry, and Services sectors

### 5. Literacy vs Employment Correlation
- **Type**: Multi-panel Scatter + Correlation Heatmap
- **Library**: Matplotlib + Seaborn
- **Insight**: Explores relationship between literacy rates and employment

### 6. Formal vs Informal Employment
- **Type**: Interactive Multi-panel
- **Library**: Plotly
- **Insight**: Compares formal and informal employment patterns

### 7. Employment Status Distribution
- **Type**: Pie and Donut Charts
- **Library**: Matplotlib
- **Insight**: Shows distribution of employment types (Employers, Own Account, Family Workers, Employees)

### 8. Working Hours Analysis
- **Type**: Violin, Strip, Box Plots, and Heatmap
- **Library**: Seaborn + Matplotlib
- **Insight**: Analyzes working hours patterns by gender, province, and area type

### 9. Geographic Distribution
- **Type**: Interactive Bubble Chart
- **Library**: Plotly
- **Insight**: Visualizes employment metrics across divisions

### 10. Underemployment Analysis
- **Type**: Interactive Multi-panel
- **Library**: Plotly
- **Insight**: Analyzes underemployment rates and their relationship with unemployment

## Data Preprocessing Steps

1. **Data Loading**: CSV file loaded using pandas
2. **Missing Value Handling**: 
   - Replaced '-' with NaN
   - Converted numeric columns to proper data types
   - Removed rows with all missing numeric values
3. **Feature Engineering**:
   - Created gender ratio features
   - Calculated employment gaps
   - Created region identifiers
   - Added binary flags for urban/rural classification

## Key Findings

### 1. Gender Disparity
- Significant gap between male and female employment across all provinces
- Female participation rates are substantially lower than male rates
- Urban areas show different patterns compared to rural areas

### 2. Sectoral Distribution
- Agriculture dominates in rural areas
- Services sector is more prominent in urban areas
- Industry shows moderate representation across both area types

### 3. Literacy-Employment Correlation
- Positive correlation between literacy rates and employment
- Stronger correlation observed for male employment
- Female employment shows unique patterns requiring further investigation

### 4. Formal vs Informal Employment
- Informal employment dominates across most provinces
- Urban areas show higher formal employment rates
- Gender differences exist in both formal and informal sectors

### 5. Working Hours
- Average working hours vary by province and area type
- Gender differences in working hours are evident
- Urban areas generally show higher working hours

## Technical Details

### Libraries Used
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computations
- **matplotlib**: Static visualizations
- **seaborn**: Statistical visualizations
- **plotly**: Interactive visualizations

### Visualization Principles Applied
- **Effectiveness**: Clear communication of data insights
- **Expressiveness**: Appropriate visual encoding for data types
- **Clarity**: Proper labeling, legends, and annotations
- **Aesthetics**: Professional color schemes and layouts

## Reproducibility

All code is documented and reproducible. To ensure reproducibility:

1. Use the exact versions specified in `requirements.txt`
2. Run scripts in the order specified
3. Ensure the dataset is in the correct location (`Data/GenderBasedEmploymentInPakistan2023.csv`)

## Team Contribution

This project was completed as a group assignment with three team members. Each member contributed to:
- Data preprocessing and cleaning
- Feature engineering
- Visualization development
- Analysis and interpretation
- Report writing

## Submission Requirements

### Files Included
1. **PDF Document**: Contains dataset information and Google Drive link
2. **Google Drive Document**: Full case study report (Word format)
3. **Source Code**: All Python scripts used for analysis
4. **Visualizations**: All generated charts and graphs
5. **README.md**: This documentation file

### Dataset Information
- **Name**: Gender-Based Employment in Pakistan 2023
- **Link**: [To be added in PDF submission]

## Future Work

Potential extensions for this analysis:
1. Time series analysis if historical data becomes available
2. Machine learning models for employment prediction
3. Deeper analysis of specific provinces or districts
4. Integration with other socioeconomic indicators

## Contact and Support

For questions or clarifications about this project, please contact the project team.

## License

This project is for educational purposes as part of the Data Analysis and Visualization Lab course.

## Acknowledgments

- Dataset providers for making the data publicly available
- Course instructors for guidance and feedback
- Python community for excellent data science libraries

---

**Last Updated**: November 2025
**Project Status**: Complete
**Version**: 1.0

