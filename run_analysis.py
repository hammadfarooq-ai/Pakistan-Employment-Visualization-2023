"""
Main script to run the complete analysis pipeline
This script ensures all directories exist and runs the analysis
"""

import os
import sys

def setup_directories():
    """Create necessary directories if they don't exist"""
    directories = ['visualizations']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")
        else:
            print(f"Directory already exists: {directory}")

def check_dataset():
    """Verify dataset exists"""
    dataset_path = 'Data/GenderBasedEmploymentInPakistan2023.csv'
    if not os.path.exists(dataset_path):
        print(f"ERROR: Dataset not found at {dataset_path}")
        print("Please ensure the dataset is in the correct location.")
        return False
    print(f"Dataset found: {dataset_path}")
    return True

def main():
    """Main execution function"""
    print("="*80)
    print("CASE STUDY ANALYSIS - SETUP AND EXECUTION")
    print("="*80)
    
    # Setup directories
    print("\n1. Setting up directories...")
    setup_directories()
    
    # Check dataset
    print("\n2. Checking dataset...")
    if not check_dataset():
        sys.exit(1)
    
    # Run analysis
    print("\n3. Running analysis...")
    print("="*80)
    try:
        import case_study_analysis
        print("\n" + "="*80)
        print("Analysis completed successfully!")
        print("="*80)
    except Exception as e:
        print(f"\nERROR during analysis: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    # Generate report (optional)
    print("\n4. Generating PDF report...")
    try:
        import generate_report
        generate_report.create_pdf_report()
        print("PDF report generated successfully!")
    except Exception as e:
        print(f"Warning: Could not generate PDF report: {str(e)}")
        print("You can generate it later by running: python generate_report.py")
    
    print("\n" + "="*80)
    print("ALL TASKS COMPLETED!")
    print("="*80)
    print("\nNext steps:")
    print("1. Review visualizations in the 'visualizations' folder")
    print("2. Open HTML files in a web browser for interactive visualizations")
    print("3. Review the PDF report (if generated)")
    print("4. Update the PDF with your Google Drive link before submission")
    print("="*80)

if __name__ == "__main__":
    main()

