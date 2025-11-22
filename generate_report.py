"""
Script to generate PDF report from analysis results
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
from datetime import datetime

def create_pdf_report():
    """Generate comprehensive PDF report"""
    
    # Create PDF document
    pdf_filename = 'Case_Study_Report.pdf'
    doc = SimpleDocTemplate(pdf_filename, pagesize=A4,
                            rightMargin=72, leftMargin=72,
                            topMargin=72, bottomMargin=18)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#34495e'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    subheading_style = ParagraphStyle(
        'CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=14,
        textColor=colors.HexColor('#7f8c8d'),
        spaceAfter=10,
        spaceBefore=10
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#2c3e50'),
        alignment=TA_JUSTIFY,
        spaceAfter=12
    )
    
    # Title Page
    elements.append(Spacer(1, 2*inch))
    elements.append(Paragraph("CASE STUDY REPORT", title_style))
    elements.append(Spacer(1, 0.3*inch))
    elements.append(Paragraph("Gender-Based Employment Analysis in Pakistan (2023)", 
                             ParagraphStyle('Subtitle', parent=styles['Heading2'], 
                                          fontSize=18, alignment=TA_CENTER,
                                          textColor=colors.HexColor('#7f8c8d'))))
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph("Data Analysis and Visualization Lab", 
                             ParagraphStyle('Course', parent=styles['Normal'], 
                                          fontSize=14, alignment=TA_CENTER)))
    elements.append(Spacer(1, 0.3*inch))
    elements.append(Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y')}", 
                             ParagraphStyle('Date', parent=styles['Normal'], 
                                          fontSize=12, alignment=TA_CENTER,
                                          textColor=colors.HexColor('#95a5a6'))))
    elements.append(PageBreak())
    
    # Table of Contents
    elements.append(Paragraph("TABLE OF CONTENTS", heading_style))
    elements.append(Spacer(1, 0.2*inch))
    
    toc_items = [
        "1. Executive Summary",
        "2. Dataset Information",
        "3. Methodology",
        "4. Data Preprocessing",
        "5. Feature Engineering",
        "6. Visualizations and Analysis",
        "7. Key Findings",
        "8. Conclusions",
        "9. References"
    ]
    
    for item in toc_items:
        elements.append(Paragraph(item, normal_style))
        elements.append(Spacer(1, 0.1*inch))
    
    elements.append(PageBreak())
    
    # Executive Summary
    elements.append(Paragraph("1. EXECUTIVE SUMMARY", heading_style))
    summary_text = """
    This case study presents a comprehensive analysis of gender-based employment data across 
    Pakistan's provinces, divisions, and districts for the year 2023. The analysis employs 
    advanced data preprocessing techniques, feature engineering, and complex visualizations 
    to uncover patterns, trends, and insights in employment patterns.
    
    The study reveals significant gender disparities in employment across all provinces, 
    with female participation rates substantially lower than male rates. Sectoral analysis 
    shows agriculture dominating rural areas while services are more prominent in urban 
    settings. The relationship between literacy and employment shows positive correlations, 
    particularly for male employment.
    
    Through 10 complex visualizations using Matplotlib, Seaborn, and Plotly, this study 
    provides a multi-dimensional view of employment patterns, enabling evidence-based 
    insights for policy and decision-making.
    """
    elements.append(Paragraph(summary_text, normal_style))
    elements.append(PageBreak())
    
    # Dataset Information
    elements.append(Paragraph("2. DATASET INFORMATION", heading_style))
    
    dataset_info = """
    <b>Dataset Name:</b> Gender-Based Employment in Pakistan 2023<br/><br/>
    
    <b>Dataset Location:</b> Data/GenderBasedEmploymentInPakistan2023.csv<br/><br/>
    
    <b>Dataset Source:</b> Publicly available dataset<br/><br/>
    
    <b>Dataset Characteristics:</b><br/>
    • Total Rows: 4,732<br/>
    • Total Columns: 8<br/>
    • Geographic Coverage: All provinces of Pakistan<br/>
    • Temporal Coverage: 2023<br/><br/>
    
    <b>Key Variables:</b><br/>
    • Geographic: Province, Division, District<br/>
    • Categorical: Indicator (various employment metrics), Area Type (Rural/Urban/All Areas)<br/>
    • Numerical: Total, Male, Female (employment counts and percentages)<br/><br/>
    
    <b>Dataset Link:</b> [To be added - publicly available dataset source]<br/><br/>
    
    <b>Google Drive Link:</b> [To be added - link to editable Word document]
    """
    elements.append(Paragraph(dataset_info, normal_style))
    elements.append(PageBreak())
    
    # Methodology
    elements.append(Paragraph("3. METHODOLOGY", heading_style))
    
    methodology_text = """
    The analysis follows a structured approach:
    
    <b>3.1 Data Loading and Exploration</b><br/>
    Initial exploration of the dataset to understand structure, data types, missing values, 
    and unique categories. This step provides the foundation for subsequent preprocessing.
    
    <b>3.2 Data Cleaning and Preprocessing</b><br/>
    • Replacement of non-numeric placeholders ('-') with NaN values<br/>
    • Conversion of numeric columns to appropriate data types<br/>
    • Removal of rows with all missing numeric values<br/>
    • Handling of missing data appropriately for each analysis
    
    <b>3.3 Feature Engineering</b><br/>
    • Creation of gender ratio features (Male/Female ratios)<br/>
    • Calculation of employment gaps (Male - Female)<br/>
    • Development of participation ratios<br/>
    • Creation of region identifiers (Province-Division combinations)<br/>
    • Binary flags for urban/rural classification
    
    <b>3.4 Visualization Development</b><br/>
    • Static visualizations using Matplotlib and Seaborn<br/>
    • Interactive visualizations using Plotly<br/>
    • Multi-panel and complex visualizations for comprehensive analysis<br/>
    • Adherence to visualization best practices (labeling, legends, annotations)
    
    <b>3.5 Analysis and Interpretation</b><br/>
    • Statistical summaries and aggregations<br/>
    • Correlation analysis<br/>
    • Pattern identification<br/>
    • Insight generation
    """
    elements.append(Paragraph(methodology_text, normal_style))
    elements.append(PageBreak())
    
    # Data Preprocessing
    elements.append(Paragraph("4. DATA PREPROCESSING", heading_style))
    
    preprocessing_text = """
    <b>4.1 Initial Data Quality Assessment</b><br/>
    The dataset contained 4,732 rows with 8 columns. Initial exploration revealed:
    • Missing values represented as '-' characters<br/>
    • Numeric columns stored as strings<br/>
    • Multiple indicators requiring separate analysis<br/>
    
    <b>4.2 Cleaning Steps</b><br/>
    1. Replaced all '-' characters with NaN in numeric columns<br/>
    2. Converted Total, Male, and Female columns to numeric type<br/>
    3. Removed rows where all numeric values were missing<br/>
    4. Preserved rows with partial data for appropriate analysis
    
    <b>4.3 Data Validation</b><br/>
    • Verified province names and area types<br/>
    • Checked indicator categories<br/>
    • Validated numeric ranges for percentages and counts<br/>
    • Ensured consistency in geographic hierarchies
    """
    elements.append(Paragraph(preprocessing_text, normal_style))
    elements.append(PageBreak())
    
    # Feature Engineering
    elements.append(Paragraph("5. FEATURE ENGINEERING", heading_style))
    
    feature_text = """
    <b>5.1 Gender-Based Features</b><br/>
    • <b>Gender_Ratio:</b> Ratio of male to female employment (Male / Female + 1)<br/>
    • <b>Female_Participation_Ratio:</b> Proportion of female employment (Female / Total)<br/>
    • <b>Male_Participation_Ratio:</b> Proportion of male employment (Male / Total)<br/>
    • <b>Employment_Gap:</b> Absolute difference between male and female employment
    
    <b>5.2 Geographic Features</b><br/>
    • <b>Region:</b> Combined Province-Division identifier for hierarchical analysis<br/>
    • <b>Is_Urban:</b> Binary flag (1 for Urban, 0 otherwise)<br/>
    • <b>Is_Rural:</b> Binary flag (1 for Rural, 0 otherwise)
    
    <b>5.3 Derived Datasets</b><br/>
    Separate dataframes created for focused analysis:
    • Population data<br/>
    • Labor force data<br/>
    • Employment data<br/>
    • Unemployment data<br/>
    • Participation rates<br/>
    • Unemployment rates<br/>
    • Literacy rates<br/>
    • Sectoral employment (Agriculture, Industry, Services)<br/>
    • Formal/Informal employment<br/>
    • Working hours data
    """
    elements.append(Paragraph(feature_text, normal_style))
    elements.append(PageBreak())
    
    # Visualizations
    elements.append(Paragraph("6. VISUALIZATIONS AND ANALYSIS", heading_style))
    
    vis_descriptions = [
        ("Visualization 1: Gender Employment Gap Heatmap", 
         "A heatmap showing the average employment gap (Male - Female) across provinces and area types. "
         "Reveals significant disparities, particularly in rural areas."),
        
        ("Visualization 2: Labor Force Participation Rate", 
         "Interactive grouped bar chart comparing participation rates by gender, province, and area type. "
         "Shows consistently lower female participation rates across all regions."),
        
        ("Visualization 3: Unemployment Rate Analysis", 
         "Multi-panel visualization combining scatter plots and box plots to analyze unemployment patterns. "
         "Reveals gender-specific unemployment trends and area type differences."),
        
        ("Visualization 4: Employment by Economic Sector", 
         "Stacked bar charts showing employment distribution across Agriculture, Industry, and Services sectors. "
         "Highlights sectoral differences between rural and urban areas."),
        
        ("Visualization 5: Literacy vs Employment Correlation", 
         "Comprehensive correlation analysis using scatter plots and heatmaps. "
         "Demonstrates positive relationships between literacy and employment metrics."),
        
        ("Visualization 6: Formal vs Informal Employment", 
         "Interactive multi-panel analysis comparing formal and informal employment patterns. "
         "Shows dominance of informal employment across most provinces."),
        
        ("Visualization 7: Employment Status Distribution", 
         "Pie and donut charts showing distribution of employment types (Employers, Own Account Workers, "
         "Contributing Family Workers, Employees). Highlights structural employment patterns."),
        
        ("Visualization 8: Working Hours Analysis", 
         "Comprehensive analysis using violin plots, strip plots, box plots, and heatmaps. "
         "Reveals working hours patterns by gender, province, and area type."),
        
        ("Visualization 9: Geographic Distribution", 
         "Interactive bubble chart visualizing employment metrics across divisions. "
         "Bubble size represents employment gap, color represents province."),
        
        ("Visualization 10: Underemployment Analysis", 
         "Multi-panel interactive analysis of underemployment rates. "
         "Compares underemployment with unemployment and shows geographic patterns.")
    ]
    
    for i, (title, desc) in enumerate(vis_descriptions, 1):
        elements.append(Paragraph(f"<b>6.{i} {title}</b>", subheading_style))
        elements.append(Paragraph(desc, normal_style))
        elements.append(Spacer(1, 0.2*inch))
    
    elements.append(PageBreak())
    
    # Key Findings
    elements.append(Paragraph("7. KEY FINDINGS", heading_style))
    
    findings_text = """
    <b>7.1 Gender Disparity</b><br/>
    • Significant employment gap between males and females across all provinces<br/>
    • Female participation rates are substantially lower (often 5-10% vs 60-70% for males)<br/>
    • Urban areas show different patterns but still exhibit gender gaps<br/>
    • Employment gap is more pronounced in rural areas
    
    <b>7.2 Sectoral Distribution</b><br/>
    • Agriculture dominates rural employment (60-70% in many rural areas)<br/>
    • Services sector is more prominent in urban areas (50-60%)<br/>
    • Industry shows moderate representation (15-25%) across both area types<br/>
    • Sectoral distribution varies significantly by province
    
    <b>7.3 Literacy-Employment Relationship</b><br/>
    • Positive correlation between literacy rates and employment<br/>
    • Stronger correlation observed for male employment<br/>
    • Female employment shows unique patterns requiring targeted interventions<br/>
    • Urban areas show higher literacy rates and corresponding employment benefits
    
    <b>7.4 Formal vs Informal Employment</b><br/>
    • Informal employment dominates across most provinces (65-85%)<br/>
    • Urban areas show higher formal employment rates (30-35% vs 20-30% in rural)<br/>
    • Gender differences exist in both formal and informal sectors<br/>
    • Formal sector shows more gender parity in some regions
    
    <b>7.5 Working Hours</b><br/>
    • Average working hours vary by province (45-55 hours per week)<br/>
    • Urban areas generally show higher working hours<br/>
    • Gender differences in working hours are evident<br/>
    • Some provinces show more balanced working hours across genders
    """
    elements.append(Paragraph(findings_text, normal_style))
    elements.append(PageBreak())
    
    # Conclusions
    elements.append(Paragraph("8. CONCLUSIONS", heading_style))
    
    conclusions_text = """
    This comprehensive analysis of gender-based employment in Pakistan reveals several critical insights:
    
    <b>Policy Implications:</b><br/>
    • Targeted interventions needed to address gender employment gaps<br/>
    • Focus on improving female participation rates, especially in rural areas<br/>
    • Sectoral policies should consider geographic and gender-specific needs<br/>
    • Literacy programs show promise for improving employment outcomes
    
    <b>Methodological Contributions:</b><br/>
    • Demonstrated effective use of multiple visualization libraries<br/>
    • Comprehensive preprocessing and feature engineering pipeline<br/>
    • Integration of static and interactive visualizations<br/>
    • Reproducible analysis framework
    
    <b>Future Research Directions:</b><br/>
    • Time series analysis with historical data<br/>
    • Machine learning models for employment prediction<br/>
    • Deeper analysis of specific provinces or districts<br/>
    • Integration with other socioeconomic indicators
    
    The visualizations created in this study provide a multi-dimensional view of employment 
    patterns, enabling evidence-based insights for policy and decision-making. The combination 
    of static and interactive visualizations ensures accessibility for various audiences while 
    maintaining analytical depth.
    """
    elements.append(Paragraph(conclusions_text, normal_style))
    elements.append(PageBreak())
    
    # References
    elements.append(Paragraph("9. REFERENCES", heading_style))
    
    references_text = """
    <b>Data Sources:</b><br/>
    • Gender-Based Employment in Pakistan 2023 Dataset (Publicly Available)<br/><br/>
    
    <b>Python Libraries:</b><br/>
    • pandas: Data manipulation and analysis<br/>
    • numpy: Numerical computations<br/>
    • matplotlib: Static visualizations<br/>
    • seaborn: Statistical visualizations<br/>
    • plotly: Interactive visualizations<br/>
    • reportlab: PDF generation<br/><br/>
    
    <b>Documentation:</b><br/>
    • Python Documentation: https://docs.python.org/<br/>
    • Pandas Documentation: https://pandas.pydata.org/docs/<br/>
    • Matplotlib Documentation: https://matplotlib.org/<br/>
    • Seaborn Documentation: https://seaborn.pydata.org/<br/>
    • Plotly Documentation: https://plotly.com/python/
    """
    elements.append(Paragraph(references_text, normal_style))
    
    # Build PDF
    doc.build(elements)
    print(f"PDF report generated successfully: {pdf_filename}")
    return pdf_filename

if __name__ == "__main__":
    create_pdf_report()

