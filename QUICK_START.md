# Quick Start Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Verify Dataset

Ensure your dataset is located at:
```
Data/GenderBasedEmploymentInPakistan2023.csv
```

## Step 3: Run Analysis

```bash
python run_analysis.py
```

This will:
- Create necessary directories
- Verify dataset exists
- Run complete analysis
- Generate all 10 visualizations
- Create PDF report

## Step 4: Review Output

### Visualizations Location
All visualizations are saved in the `visualizations/` folder:
- **PNG files**: Open with any image viewer
- **HTML files**: Open in web browser for interactivity

### PDF Report
The PDF report (`Case_Study_Report.pdf`) will be generated automatically.

## Step 5: Before Submission

1. **Update PDF with links**:
   - Add dataset source link
   - Add Google Drive link to Word document

2. **Create Word document**:
   - Copy content from PDF or create comprehensive report
   - Include all visualizations
   - Upload to Google Drive
   - Set sharing to "Anyone with link → Editor"

3. **Final PDF submission**:
   - Should contain dataset name, dataset link, and Google Drive link

## Troubleshooting

### Import Errors
```bash
pip install --upgrade pandas numpy matplotlib seaborn plotly reportlab
```

### Dataset Not Found
- Verify file path: `Data/GenderBasedEmploymentInPakistan2023.csv`
- Check file name spelling (case-sensitive)

### Visualization Errors
- Ensure all required packages are installed
- Check Python version (3.8+ required)

## Expected Runtime

- Analysis: ~2-5 minutes (depending on system)
- PDF Generation: ~30 seconds

## Output Files

After running, you should have:
- 6 PNG visualization files
- 4 HTML interactive visualization files
- 1 PDF report file
- Console output with summary statistics

