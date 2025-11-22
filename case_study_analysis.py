"""
================================================================================
CASE STUDY: Gender-Based Employment Analysis in Pakistan (2023)
Data Analysis and Visualization Lab
================================================================================

This script performs comprehensive analysis of gender-based employment data
across Pakistan's provinces, divisions, and districts.

Dataset: GenderBasedEmploymentInPakistan2023.csv
Source: Publicly available dataset
"""

# ============================================================================
# IMPORTS
# ============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
try:
    plt.style.use('seaborn-v0_8-darkgrid')
except:
    plt.style.use('seaborn-darkgrid')
sns.set_palette("husl")

# ============================================================================
# DATA LOADING AND INITIAL EXPLORATION
# ============================================================================

print("="*80)
print("STEP 1: DATA LOADING AND INITIAL EXPLORATION")
print("="*80)

# Load the dataset
df = pd.read_csv('Data/GenderBasedEmploymentInPakistan2023.csv')

print(f"\nDataset Shape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print(f"\nFirst few rows:")
print(df.head(10))

print(f"\nData Types:")
print(df.dtypes)

print(f"\nMissing Values:")
print(df.isnull().sum())

print(f"\nUnique Values:")
print(f"Provinces: {df['Province'].unique()}")
print(f"Area Types: {df['Area Type'].unique()}")
print(f"Number of Unique Indicators: {df['Indicator'].nunique()}")
print(f"Indicators: {df['Indicator'].unique()}")

# ============================================================================
# DATA CLEANING AND PREPROCESSING
# ============================================================================

print("\n" + "="*80)
print("STEP 2: DATA CLEANING AND PREPROCESSING")
print("="*80)

# Create a copy for processing
df_clean = df.copy()

# Replace '-' with NaN for numeric columns
numeric_cols = ['Total', 'Male', 'Female']
for col in numeric_cols:
    df_clean[col] = df_clean[col].replace('-', np.nan)
    df_clean[col] = df_clean[col].replace('', np.nan)
    df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')

print(f"\nMissing values after cleaning:")
print(df_clean[numeric_cols].isnull().sum())

# Remove rows where all numeric values are missing
df_clean = df_clean.dropna(subset=numeric_cols, how='all')

print(f"\nDataset shape after cleaning: {df_clean.shape}")

# ============================================================================
# FEATURE ENGINEERING
# ============================================================================

print("\n" + "="*80)
print("STEP 3: FEATURE ENGINEERING")
print("="*80)

# Create gender ratio features
df_clean['Gender_Ratio'] = df_clean['Male'] / (df_clean['Female'] + 1)  # +1 to avoid division by zero
df_clean['Female_Participation_Ratio'] = df_clean['Female'] / (df_clean['Total'] + 1)
df_clean['Male_Participation_Ratio'] = df_clean['Male'] / (df_clean['Total'] + 1)

# Create employment gap (difference between male and female)
df_clean['Employment_Gap'] = df_clean['Male'] - df_clean['Female'].fillna(0)

# Create region identifier
df_clean['Region'] = df_clean['Province'] + ' - ' + df_clean['Division']

# Create binary urban/rural flag
df_clean['Is_Urban'] = (df_clean['Area Type'] == 'Urban').astype(int)
df_clean['Is_Rural'] = (df_clean['Area Type'] == 'Rural').astype(int)

# Extract percentage indicators
percentage_indicators = df_clean[df_clean['Indicator'].str.contains('%', na=False)]['Indicator'].unique()
print(f"\nPercentage-based indicators identified: {len(percentage_indicators)}")

# Create separate dataframes for different analysis
df_population = df_clean[df_clean['Indicator'] == 'Working Age Population'].copy()
df_labour_force = df_clean[df_clean['Indicator'] == 'Labour Force'].copy()
df_employed = df_clean[df_clean['Indicator'] == 'Employed'].copy()
df_unemployed = df_clean[df_clean['Indicator'] == 'Unemployed'].copy()
df_participation_rate = df_clean[df_clean['Indicator'] == 'Refined Participation Rate (%)'].copy()
df_unemployment_rate = df_clean[df_clean['Indicator'] == 'Unemployment Rate (%)'].copy()
df_literacy = df_clean[df_clean['Indicator'] == 'Literacy Rate (%)'].copy()

print("\nFeature engineering completed!")

# ============================================================================
# VISUALIZATION 1: Gender Employment Gap by Province (Heatmap)
# ============================================================================

print("\n" + "="*80)
print("VISUALIZATION 1: Gender Employment Gap by Province and Area Type")
print("="*80)

# Prepare data for heatmap
heatmap_data = df_employed.groupby(['Province', 'Area Type'])['Employment_Gap'].mean().unstack(fill_value=0)

plt.figure(figsize=(14, 8))
sns.heatmap(heatmap_data, annot=True, fmt='.0f', cmap='RdYlGn_r', 
            cbar_kws={'label': 'Average Employment Gap (Male - Female)'},
            linewidths=0.5, linecolor='gray')
plt.title('Gender Employment Gap by Province and Area Type\n(Average Difference: Male - Female Employment)', 
          fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Area Type', fontsize=12, fontweight='bold')
plt.ylabel('Province', fontsize=12, fontweight='bold')
plt.tight_layout()
plt.savefig('visualizations/vis1_employment_gap_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Visualization 1 saved: vis1_employment_gap_heatmap.png")

# ============================================================================
# VISUALIZATION 2: Participation Rate Comparison (Interactive Plotly)
# ============================================================================

print("\n" + "="*80)
print("VISUALIZATION 2: Labor Force Participation Rate by Gender and Province")
print("="*80)

# Prepare data
participation_data = df_participation_rate.groupby(['Province', 'Area Type']).agg({
    'Male': 'mean',
    'Female': 'mean',
    'Total': 'mean'
}).reset_index()

fig = go.Figure()

# Add traces for each area type
for area_type in participation_data['Area Type'].unique():
    data_subset = participation_data[participation_data['Area Type'] == area_type]
    
    fig.add_trace(go.Bar(
        name=f'Male - {area_type}',
        x=data_subset['Province'],
        y=data_subset['Male'],
        marker_color='#3498db',
        opacity=0.8,
        text=[f'{val:.1f}%' for val in data_subset['Male']],
        textposition='outside'
    ))
    
    fig.add_trace(go.Bar(
        name=f'Female - {area_type}',
        x=data_subset['Province'],
        y=data_subset['Female'],
        marker_color='#e74c3c',
        opacity=0.8,
        text=[f'{val:.1f}%' for val in data_subset['Female']],
        textposition='outside'
    ))

fig.update_layout(
    title={
        'text': 'Labor Force Participation Rate by Gender, Province, and Area Type<br><sub>Refined Participation Rate (%)</sub>',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 18, 'color': 'black'}
    },
    xaxis_title='Province',
    yaxis_title='Participation Rate (%)',
    barmode='group',
    height=600,
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    plot_bgcolor='white',
    paper_bgcolor='white'
)

fig.write_html('visualizations/vis2_participation_rate_interactive.html')
print("✓ Visualization 2 saved: vis2_participation_rate_interactive.html")

# ============================================================================
# VISUALIZATION 3: Unemployment Rate by District (Complex Scatter Plot)
# ============================================================================

print("\n" + "="*80)
print("VISUALIZATION 3: Unemployment Rate Analysis by District")
print("="*80)

# Prepare data
unemp_data = df_unemployment_rate.copy()
unemp_data = unemp_data.dropna(subset=['Male', 'Female', 'Total'])

fig, axes = plt.subplots(1, 2, figsize=(18, 8))

# Scatter plot: Male vs Female Unemployment
scatter1 = axes[0].scatter(unemp_data['Male'], unemp_data['Female'], 
                          c=unemp_data['Total'], s=100, 
                          cmap='viridis', alpha=0.6, edgecolors='black', linewidth=0.5)
axes[0].set_xlabel('Male Unemployment Rate (%)', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Female Unemployment Rate (%)', fontsize=12, fontweight='bold')
axes[0].set_title('Unemployment Rate: Male vs Female by District\n(Size = Total Unemployment Rate)', 
                  fontsize=14, fontweight='bold')
axes[0].grid(True, alpha=0.3)
plt.colorbar(scatter1, ax=axes[0], label='Total Unemployment Rate (%)')

# Add diagonal line
max_val = max(unemp_data[['Male', 'Female']].max())
axes[0].plot([0, max_val], [0, max_val], 'r--', alpha=0.5, label='Equal Line')
axes[0].legend()

# Box plot: Unemployment by Area Type
unemp_melted = pd.melt(unemp_data[['Area Type', 'Male', 'Female', 'Total']], 
                       id_vars='Area Type', 
                       value_vars=['Male', 'Female', 'Total'],
                       var_name='Gender', value_name='Unemployment Rate')

sns.boxplot(data=unemp_melted, x='Area Type', y='Unemployment Rate', 
            hue='Gender', ax=axes[1], palette=['#3498db', '#e74c3c', '#2ecc71'])
axes[1].set_title('Unemployment Rate Distribution by Area Type and Gender', 
                  fontsize=14, fontweight='bold')
axes[1].set_xlabel('Area Type', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Unemployment Rate (%)', fontsize=12, fontweight='bold')
axes[1].legend(title='Gender', title_fontsize=11, fontsize=10)
axes[1].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('visualizations/vis3_unemployment_analysis.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Visualization 3 saved: vis3_unemployment_analysis.png")

# ============================================================================
# VISUALIZATION 4: Employment by Sector (Stacked Area Chart)
# ============================================================================

print("\n" + "="*80)
print("VISUALIZATION 4: Employment Distribution by Economic Sector")
print("="*80)

# Extract sector data
sectors = ['Agriculture Employee (%)', 'Industry Employee (%)', 'Services Employee (%)']
sector_data = df_clean[df_clean['Indicator'].isin(sectors)].copy()

# Pivot for better visualization
sector_pivot = sector_data.pivot_table(
    index=['Province', 'Area Type'],
    columns='Indicator',
    values='Total',
    aggfunc='mean'
).reset_index()

# Create stacked bar chart
fig, axes = plt.subplots(1, 2, figsize=(18, 8))

# Rural areas
rural_data = sector_pivot[sector_pivot['Area Type'] == 'Rural']
provinces = rural_data['Province'].values
agriculture = rural_data['Agriculture Employee (%)'].values
industry = rural_data['Industry Employee (%)'].values
services = rural_data['Services Employee (%)'].values

axes[0].bar(provinces, agriculture, label='Agriculture', color='#27ae60', alpha=0.8)
axes[0].bar(provinces, industry, bottom=agriculture, label='Industry', color='#3498db', alpha=0.8)
axes[0].bar(provinces, services, bottom=agriculture+industry, label='Services', color='#e74c3c', alpha=0.8)

axes[0].set_title('Employment Distribution by Sector - Rural Areas', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Province', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Percentage (%)', fontsize=12, fontweight='bold')
axes[0].legend(loc='upper right')
axes[0].tick_params(axis='x', rotation=45)
axes[0].grid(True, alpha=0.3, axis='y')

# Urban areas
urban_data = sector_pivot[sector_pivot['Area Type'] == 'Urban']
provinces_urban = urban_data['Province'].values
agriculture_urban = urban_data['Agriculture Employee (%)'].values
industry_urban = urban_data['Industry Employee (%)'].values
services_urban = urban_data['Services Employee (%)'].values

axes[1].bar(provinces_urban, agriculture_urban, label='Agriculture', color='#27ae60', alpha=0.8)
axes[1].bar(provinces_urban, industry_urban, bottom=agriculture_urban, label='Industry', color='#3498db', alpha=0.8)
axes[1].bar(provinces_urban, services_urban, bottom=agriculture_urban+industry_urban, label='Services', color='#e74c3c', alpha=0.8)

axes[1].set_title('Employment Distribution by Sector - Urban Areas', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Province', fontsize=12, fontweight='bold')
axes[1].set_ylabel('Percentage (%)', fontsize=12, fontweight='bold')
axes[1].legend(loc='upper right')
axes[1].tick_params(axis='x', rotation=45)
axes[1].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('visualizations/vis4_sector_employment.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Visualization 4 saved: vis4_sector_employment.png")

# ============================================================================
# VISUALIZATION 5: Literacy vs Employment Correlation (Multi-panel)
# ============================================================================

print("\n" + "="*80)
print("VISUALIZATION 5: Literacy Rate vs Employment Metrics Correlation")
print("="*80)

# Merge literacy and employment data
literacy_emp = df_literacy.merge(
    df_employed[['Province', 'District', 'Area Type', 'Total', 'Male', 'Female']],
    on=['Province', 'District', 'Area Type'],
    suffixes=('_literacy', '_employed'),
    how='inner'
)

literacy_emp = literacy_emp.dropna()

fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Scatter: Literacy vs Total Employment
axes[0, 0].scatter(literacy_emp['Total_literacy'], literacy_emp['Total_employed'], 
                   alpha=0.6, s=50, c='blue', edgecolors='black', linewidth=0.5)
axes[0, 0].set_xlabel('Literacy Rate (%)', fontsize=11, fontweight='bold')
axes[0, 0].set_ylabel('Total Employed', fontsize=11, fontweight='bold')
axes[0, 0].set_title('Literacy Rate vs Total Employment', fontsize=12, fontweight='bold')
axes[0, 0].grid(True, alpha=0.3)
# Add trend line
z = np.polyfit(literacy_emp['Total_literacy'], literacy_emp['Total_employed'], 1)
p = np.poly1d(z)
axes[0, 0].plot(literacy_emp['Total_literacy'], p(literacy_emp['Total_literacy']), 
                "r--", alpha=0.8, linewidth=2, label=f'Trend: y={z[0]:.2f}x+{z[1]:.0f}')
axes[0, 0].legend()

# Scatter: Male Literacy vs Male Employment
axes[0, 1].scatter(literacy_emp['Male_literacy'], literacy_emp['Male_employed'], 
                   alpha=0.6, s=50, c='green', edgecolors='black', linewidth=0.5)
axes[0, 1].set_xlabel('Male Literacy Rate (%)', fontsize=11, fontweight='bold')
axes[0, 1].set_ylabel('Male Employed', fontsize=11, fontweight='bold')
axes[0, 1].set_title('Male Literacy Rate vs Male Employment', fontsize=12, fontweight='bold')
axes[0, 1].grid(True, alpha=0.3)
z = np.polyfit(literacy_emp['Male_literacy'], literacy_emp['Male_employed'], 1)
p = np.poly1d(z)
axes[0, 1].plot(literacy_emp['Male_literacy'], p(literacy_emp['Male_literacy']), 
                "r--", alpha=0.8, linewidth=2)
axes[0, 1].legend()

# Scatter: Female Literacy vs Female Employment
female_data = literacy_emp[literacy_emp['Female_employed'].notna() & 
                           (literacy_emp['Female_employed'] > 0)]
axes[1, 0].scatter(female_data['Female_literacy'], female_data['Female_employed'], 
                   alpha=0.6, s=50, c='red', edgecolors='black', linewidth=0.5)
axes[1, 0].set_xlabel('Female Literacy Rate (%)', fontsize=11, fontweight='bold')
axes[1, 0].set_ylabel('Female Employed', fontsize=11, fontweight='bold')
axes[1, 0].set_title('Female Literacy Rate vs Female Employment', fontsize=12, fontweight='bold')
axes[1, 0].grid(True, alpha=0.3)
if len(female_data) > 1:
    z = np.polyfit(female_data['Female_literacy'], female_data['Female_employed'], 1)
    p = np.poly1d(z)
    axes[1, 0].plot(female_data['Female_literacy'], p(female_data['Female_literacy']), 
                    "r--", alpha=0.8, linewidth=2)
    axes[1, 0].legend()

# Correlation heatmap
corr_data = literacy_emp[['Total_literacy', 'Male_literacy', 'Female_literacy',
                          'Total_employed', 'Male_employed', 'Female_employed']].corr()
sns.heatmap(corr_data, annot=True, fmt='.2f', cmap='coolwarm', center=0,
            square=True, linewidths=1, cbar_kws={"shrink": 0.8}, ax=axes[1, 1])
axes[1, 1].set_title('Correlation Matrix: Literacy vs Employment', fontsize=12, fontweight='bold')

plt.suptitle('Literacy Rate vs Employment Metrics: Comprehensive Analysis', 
             fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('visualizations/vis5_literacy_employment_correlation.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Visualization 5 saved: vis5_literacy_employment_correlation.png")

# ============================================================================
# VISUALIZATION 6: Formal vs Informal Employment (Interactive Plotly)
# ============================================================================

print("\n" + "="*80)
print("VISUALIZATION 6: Formal vs Informal Employment Analysis")
print("="*80)

formal_data = df_clean[df_clean['Indicator'] == 'Formal Activity (%)'].copy()
informal_data = df_clean[df_clean['Indicator'] == 'Informal Activity (%)'].copy()

# Merge and prepare
employment_type = formal_data.merge(
    informal_data[['Province', 'District', 'Area Type', 'Total', 'Male', 'Female']],
    on=['Province', 'District', 'Area Type'],
    suffixes=('_formal', '_informal'),
    how='inner'
)

employment_type = employment_type.dropna(subset=['Total_formal', 'Total_informal'])

fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=('Formal vs Informal Employment by Province (Rural)', 
                    'Formal vs Informal Employment by Province (Urban)',
                    'Gender Distribution: Formal Employment',
                    'Gender Distribution: Informal Employment'),
    specs=[[{"type": "bar"}, {"type": "bar"}],
           [{"type": "box"}, {"type": "box"}]]
)

# Rural stacked bar
rural_emp = employment_type[employment_type['Area Type'] == 'Rural']
province_rural = rural_emp.groupby('Province').agg({
    'Total_formal': 'mean',
    'Total_informal': 'mean'
}).reset_index()

fig.add_trace(
    go.Bar(name='Formal', x=province_rural['Province'], y=province_rural['Total_formal'],
           marker_color='#2ecc71', text=[f'{x:.1f}%' for x in province_rural['Total_formal']],
           textposition='outside'),
    row=1, col=1
)
fig.add_trace(
    go.Bar(name='Informal', x=province_rural['Province'], y=province_rural['Total_informal'],
           marker_color='#e74c3c', text=[f'{x:.1f}%' for x in province_rural['Total_informal']],
           textposition='outside'),
    row=1, col=1
)

# Urban stacked bar
urban_emp = employment_type[employment_type['Area Type'] == 'Urban']
province_urban = urban_emp.groupby('Province').agg({
    'Total_formal': 'mean',
    'Total_informal': 'mean'
}).reset_index()

fig.add_trace(
    go.Bar(name='Formal', x=province_urban['Province'], y=province_urban['Total_formal'],
           marker_color='#2ecc71', text=[f'{x:.1f}%' for x in province_urban['Total_formal']],
           textposition='outside', showlegend=False),
    row=1, col=2
)
fig.add_trace(
    go.Bar(name='Informal', x=province_urban['Province'], y=province_urban['Total_informal'],
           marker_color='#e74c3c', text=[f'{x:.1f}%' for x in province_urban['Total_informal']],
           textposition='outside', showlegend=False),
    row=1, col=2
)

# Gender distribution box plots
formal_gender = employment_type[['Male_formal', 'Female_formal']].melt(
    value_vars=['Male_formal', 'Female_formal'],
    var_name='Gender', value_name='Percentage'
)
informal_gender = employment_type[['Male_informal', 'Female_informal']].melt(
    value_vars=['Male_informal', 'Female_informal'],
    var_name='Gender', value_name='Percentage'
)

fig.add_trace(
    go.Box(y=formal_gender['Percentage'], name='Formal Employment',
           marker_color='#2ecc71', boxmean='sd'),
    row=2, col=1
)
fig.add_trace(
    go.Box(y=informal_gender['Percentage'], name='Informal Employment',
           marker_color='#e74c3c', boxmean='sd'),
    row=2, col=2
)

fig.update_layout(
    title_text='Formal vs Informal Employment: Comprehensive Analysis',
    height=900,
    barmode='group',
    showlegend=True,
    plot_bgcolor='white',
    paper_bgcolor='white'
)

fig.update_xaxes(title_text="Province", row=1, col=1)
fig.update_xaxes(title_text="Province", row=1, col=2)
fig.update_yaxes(title_text="Percentage (%)", row=1, col=1)
fig.update_yaxes(title_text="Percentage (%)", row=1, col=2)
fig.update_yaxes(title_text="Percentage (%)", row=2, col=1)
fig.update_yaxes(title_text="Percentage (%)", row=2, col=2)

fig.write_html('visualizations/vis6_formal_informal_employment.html')
print("✓ Visualization 6 saved: vis6_formal_informal_employment.html")

# ============================================================================
# VISUALIZATION 7: Employment Status Distribution (Pie and Donut Charts)
# ============================================================================

print("\n" + "="*80)
print("VISUALIZATION 7: Employment Status Distribution")
print("="*80)

# Get employment status indicators
status_indicators = ['Employers (%)', 'Own Account Workers (%)', 
                    'Contributing Family  Workers (%)', 'Employees (%)']
status_data = df_clean[df_clean['Indicator'].isin(status_indicators)].copy()

# Aggregate by province
status_agg = status_data.groupby(['Province', 'Indicator'])['Total'].mean().reset_index()
status_pivot = status_agg.pivot(index='Province', columns='Indicator', values='Total')

fig, axes = plt.subplots(2, 2, figsize=(16, 14))

# Overall pie chart
overall_avg = status_pivot.mean()
axes[0, 0].pie(overall_avg.values, labels=overall_avg.index, autopct='%1.1f%%',
               startangle=90, colors=['#3498db', '#e74c3c', '#2ecc71', '#f39c12'])
axes[0, 0].set_title('Overall Employment Status Distribution\n(Average Across All Provinces)', 
                     fontsize=13, fontweight='bold')

# Top province - Punjab
if 'Punjab' in status_pivot.index:
    punjab_data = status_pivot.loc['Punjab'].dropna()
    axes[0, 1].pie(punjab_data.values, labels=punjab_data.index, autopct='%1.1f%%',
                   startangle=90, colors=['#3498db', '#e74c3c', '#2ecc71', '#f39c12'])
    axes[0, 1].set_title('Employment Status Distribution - Punjab', 
                         fontsize=13, fontweight='bold')

# Rural vs Urban comparison (donut charts)
rural_status = status_data[status_data['Area Type'] == 'Rural'].groupby('Indicator')['Total'].mean()
urban_status = status_data[status_data['Area Type'] == 'Urban'].groupby('Indicator')['Total'].mean()

# Rural donut
axes[1, 0].pie(rural_status.values, labels=rural_status.index, autopct='%1.1f%%',
               startangle=90, colors=['#3498db', '#e74c3c', '#2ecc71', '#f39c12'],
               pctdistance=0.85)
centre_circle = plt.Circle((0,0), 0.70, fc='white')
axes[1, 0].add_artist(centre_circle)
axes[1, 0].set_title('Employment Status - Rural Areas', fontsize=13, fontweight='bold')

# Urban donut
axes[1, 1].pie(urban_status.values, labels=urban_status.index, autopct='%1.1f%%',
               startangle=90, colors=['#3498db', '#e74c3c', '#2ecc71', '#f39c12'],
               pctdistance=0.85)
centre_circle = plt.Circle((0,0), 0.70, fc='white')
axes[1, 1].add_artist(centre_circle)
axes[1, 1].set_title('Employment Status - Urban Areas', fontsize=13, fontweight='bold')

plt.suptitle('Employment Status Distribution Analysis', fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('visualizations/vis7_employment_status_distribution.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Visualization 7 saved: vis7_employment_status_distribution.png")

# ============================================================================
# VISUALIZATION 8: Working Hours Analysis (Violin and Strip Plots)
# ============================================================================

print("\n" + "="*80)
print("VISUALIZATION 8: Mean Working Hours per Week Analysis")
print("="*80)

hours_data = df_clean[df_clean['Indicator'] == 'Mean Hours Work/Per Week'].copy()
hours_data = hours_data.dropna(subset=['Total', 'Male', 'Female'])

fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Violin plot by province
hours_melted = pd.melt(hours_data[['Province', 'Total', 'Male', 'Female']],
                       id_vars='Province',
                       value_vars=['Total', 'Male', 'Female'],
                       var_name='Gender', value_name='Hours')

sns.violinplot(data=hours_melted, x='Province', y='Hours', hue='Gender',
               ax=axes[0, 0], palette=['#3498db', '#e74c3c', '#2ecc71'], split=True)
axes[0, 0].set_title('Working Hours Distribution by Province and Gender', 
                     fontsize=13, fontweight='bold')
axes[0, 0].set_xlabel('Province', fontsize=11, fontweight='bold')
axes[0, 0].set_ylabel('Hours per Week', fontsize=11, fontweight='bold')
axes[0, 0].tick_params(axis='x', rotation=45)
axes[0, 0].legend(title='Gender')

# Strip plot: Rural vs Urban
sns.stripplot(data=hours_data, x='Area Type', y='Total', hue='Area Type',
              ax=axes[0, 1], palette=['#3498db', '#e74c3c'], size=4, alpha=0.6)
axes[0, 1].set_title('Working Hours: Rural vs Urban Distribution', 
                     fontsize=13, fontweight='bold')
axes[0, 1].set_xlabel('Area Type', fontsize=11, fontweight='bold')
axes[0, 1].set_ylabel('Hours per Week', fontsize=11, fontweight='bold')
axes[0, 1].legend().remove()

# Box plot: Gender comparison
sns.boxplot(data=hours_melted, x='Gender', y='Hours', ax=axes[1, 0],
            palette=['#3498db', '#e74c3c', '#2ecc71'])
axes[1, 0].set_title('Working Hours Distribution by Gender', fontsize=13, fontweight='bold')
axes[1, 0].set_xlabel('Gender', fontsize=11, fontweight='bold')
axes[1, 0].set_ylabel('Hours per Week', fontsize=11, fontweight='bold')

# Heatmap: Average hours by province and area type
hours_heatmap = hours_data.groupby(['Province', 'Area Type'])['Total'].mean().unstack(fill_value=0)
sns.heatmap(hours_heatmap, annot=True, fmt='.1f', cmap='YlOrRd',
            cbar_kws={'label': 'Average Hours per Week'},
            linewidths=0.5, linecolor='gray', ax=axes[1, 1])
axes[1, 1].set_title('Average Working Hours by Province and Area Type', 
                     fontsize=13, fontweight='bold')
axes[1, 1].set_xlabel('Area Type', fontsize=11, fontweight='bold')
axes[1, 1].set_ylabel('Province', fontsize=11, fontweight='bold')

plt.suptitle('Mean Working Hours per Week: Comprehensive Analysis', 
             fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('visualizations/vis8_working_hours_analysis.png', dpi=300, bbox_inches='tight')
plt.close()
print("✓ Visualization 8 saved: vis8_working_hours_analysis.png")

# ============================================================================
# VISUALIZATION 9: Geographic Distribution (Interactive Map-like Visualization)
# ============================================================================

print("\n" + "="*80)
print("VISUALIZATION 9: Geographic Distribution of Key Metrics")
print("="*80)

# Create a comprehensive geographic analysis
geo_data = df_employed.groupby(['Province', 'Division']).agg({
    'Total': 'sum',
    'Male': 'sum',
    'Female': 'sum',
    'Employment_Gap': 'mean'
}).reset_index()

geo_data['Female_Percentage'] = (geo_data['Female'] / geo_data['Total'] * 100).fillna(0)

# Create interactive scatter plot
fig = go.Figure()

# Add traces for each province
provinces = geo_data['Province'].unique()
colors = px.colors.qualitative.Set3

for i, province in enumerate(provinces):
    prov_data = geo_data[geo_data['Province'] == province]
    
    fig.add_trace(go.Scatter(
        x=prov_data['Total'],
        y=prov_data['Female_Percentage'],
        mode='markers+text',
        name=province,
        text=prov_data['Division'],
        textposition='top center',
        marker=dict(
            size=prov_data['Employment_Gap'] / 1000,
            sizemode='diameter',
            sizemin=5,
            sizeref=2.*max(prov_data['Employment_Gap'])/(40.**2),
            color=colors[i % len(colors)],
            line=dict(width=2, color='black'),
            opacity=0.7
        ),
        hovertemplate='<b>%{text}</b><br>' +
                      'Total Employed: %{x:,.0f}<br>' +
                      'Female %: %{y:.1f}%<br>' +
                      '<extra></extra>'
    ))

fig.update_layout(
    title={
        'text': 'Geographic Distribution: Employment by Division<br><sub>Bubble size = Employment Gap, Color = Province</sub>',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 18}
    },
    xaxis_title='Total Employed (Count)',
    yaxis_title='Female Employment Percentage (%)',
    height=700,
    hovermode='closest',
    plot_bgcolor='white',
    paper_bgcolor='white',
    legend=dict(orientation="v", yanchor="top", y=0.98, xanchor="left", x=1.02)
)

fig.write_html('visualizations/vis9_geographic_distribution.html')
print("✓ Visualization 9 saved: vis9_geographic_distribution.html")

# ============================================================================
# VISUALIZATION 10: Underemployment Analysis (Complex Multi-metric)
# ============================================================================

print("\n" + "="*80)
print("VISUALIZATION 10: Underemployment Rate Analysis")
print("="*80)

underemp_data = df_clean[df_clean['Indicator'] == 'Underemployment Rate (%)'].copy()
underemp_data = underemp_data.dropna(subset=['Total', 'Male', 'Female'])

fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=('Underemployment Rate by Province (Rural)', 
                    'Underemployment Rate by Province (Urban)',
                    'Underemployment vs Unemployment Rate',
                    'Underemployment Rate Distribution'),
    specs=[[{"type": "bar"}, {"type": "bar"}],
           [{"type": "scatter"}, {"type": "histogram"}]]
)

# Rural underemployment
rural_under = underemp_data[underemp_data['Area Type'] == 'Rural']
rural_agg = rural_under.groupby('Province')['Total'].mean().sort_values(ascending=True)

fig.add_trace(
    go.Bar(x=rural_agg.values, y=rural_agg.index, orientation='h',
           marker_color='#3498db', text=[f'{x:.1f}%' for x in rural_agg.values],
           textposition='outside', name='Rural'),
    row=1, col=1
)

# Urban underemployment
urban_under = underemp_data[underemp_data['Area Type'] == 'Urban']
urban_agg = urban_under.groupby('Province')['Total'].mean().sort_values(ascending=True)

fig.add_trace(
    go.Bar(x=urban_agg.values, y=urban_agg.index, orientation='h',
           marker_color='#e74c3c', text=[f'{x:.1f}%' for x in urban_agg.values],
           textposition='outside', name='Urban'),
    row=1, col=2
)

# Underemployment vs Unemployment scatter
under_unemp = underemp_data.merge(
    df_unemployment_rate[['Province', 'District', 'Area Type', 'Total']],
    on=['Province', 'District', 'Area Type'],
    suffixes=('_under', '_unemp'),
    how='inner'
)
under_unemp = under_unemp.dropna()

fig.add_trace(
    go.Scatter(x=under_unemp['Total_unemp'], y=under_unemp['Total_under'],
               mode='markers',
               marker=dict(size=8, color='#2ecc71', opacity=0.6, line=dict(width=1, color='black')),
               name='Districts',
               text=under_unemp['Province'],
               hovertemplate='Unemployment: %{x:.1f}%<br>Underemployment: %{y:.1f}%<br>Province: %{text}<extra></extra>'),
    row=2, col=1
)

# Distribution histogram
fig.add_trace(
    go.Histogram(x=underemp_data['Total'], nbinsx=30, marker_color='#f39c12',
                 name='Distribution', opacity=0.7),
    row=2, col=2
)

fig.update_xaxes(title_text="Underemployment Rate (%)", row=1, col=1)
fig.update_xaxes(title_text="Underemployment Rate (%)", row=1, col=2)
fig.update_xaxes(title_text="Unemployment Rate (%)", row=2, col=1)
fig.update_yaxes(title_text="Underemployment Rate (%)", row=2, col=1)
fig.update_xaxes(title_text="Underemployment Rate (%)", row=2, col=2)
fig.update_yaxes(title_text="Frequency", row=2, col=2)

fig.update_layout(
    title_text='Underemployment Rate: Comprehensive Analysis',
    height=900,
    showlegend=True,
    plot_bgcolor='white',
    paper_bgcolor='white'
)

fig.write_html('visualizations/vis10_underemployment_analysis.html')
print("✓ Visualization 10 saved: vis10_underemployment_analysis.html")

# ============================================================================
# SUMMARY STATISTICS AND INSIGHTS
# ============================================================================

print("\n" + "="*80)
print("SUMMARY STATISTICS AND KEY INSIGHTS")
print("="*80)

print("\n1. OVERALL EMPLOYMENT STATISTICS:")
print("-" * 80)
total_employed = df_employed['Total'].sum()
total_male = df_employed['Male'].sum()
total_female = df_employed['Female'].sum()
print(f"Total Employed: {total_employed:,.0f}")
print(f"Male Employed: {total_male:,.0f} ({total_male/total_employed*100:.1f}%)")
print(f"Female Employed: {total_female:,.0f} ({total_female/total_employed*100:.1f}%)")
print(f"Gender Gap: {total_male - total_female:,.0f}")

print("\n2. PARTICIPATION RATE INSIGHTS:")
print("-" * 80)
avg_participation = df_participation_rate.groupby('Province').agg({
    'Male': 'mean',
    'Female': 'mean'
})
print(avg_participation)

print("\n3. UNEMPLOYMENT RATE INSIGHTS:")
print("-" * 80)
avg_unemployment = df_unemployment_rate.groupby(['Province', 'Area Type']).agg({
    'Total': 'mean',
    'Male': 'mean',
    'Female': 'mean'
})
print(avg_unemployment)

print("\n4. SECTOR DISTRIBUTION:")
print("-" * 80)
sector_avg = sector_pivot.groupby('Area Type')[['Agriculture Employee (%)', 
                                                'Industry Employee (%)', 
                                                'Services Employee (%)']].mean()
print(sector_avg)

print("\n5. LITERACY AND EMPLOYMENT CORRELATION:")
print("-" * 80)
if len(literacy_emp) > 0:
    corr_lit_emp = literacy_emp[['Total_literacy', 'Total_employed']].corr().iloc[0, 1]
    print(f"Correlation between Literacy Rate and Employment: {corr_lit_emp:.3f}")

print("\n" + "="*80)
print("ANALYSIS COMPLETE!")
print("="*80)
print("\nAll visualizations have been saved to the 'visualizations' folder.")
print("Total visualizations created: 10")
print("="*80)

