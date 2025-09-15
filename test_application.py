"""
Test script to verify the Excel to Database processing works correctly
"""
import os
import sys

# Add current directory to path to import our modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from excel_reader import ExcelReader
from data_processor import DataProcessor
from database import db_manager

def test_excel_processing():
    """Test the complete Excel processing workflow"""
    print("Testing Excel to Database Processing")
    print("=" * 50)
    
    # Step 1: Initialize Excel reader and show file info
    print("\n1. Initializing Excel reader...")
    excel_reader = ExcelReader()
    
    # Show Excel file information
    print("\n2. Excel file information:")
    excel_info = excel_reader.get_excel_info()
    if 'error' not in excel_info:
        print(f"   File: {excel_info['file_path']}")
        print(f"   Sheets available: {excel_info['sheet_names']}")
        print(f"   Using sheet: {excel_info['current_sheet']}")
        print(f"   Header row: {excel_info['header_row']}")
    else:
        print(f"   Error: {excel_info['error']}")
        return False
    
    # Step 3: Test Excel reading
    print("\n3. Testing Excel file reading...")
    if not excel_reader.read_excel_file():
        print("❌ Failed to read Excel file")
        return False
    
    print("✅ Excel file read successfully")
    
    # Step 4: Show data preview
    print("\n4. Data preview:")
    excel_reader.preview_data(3)
    
    # Step 5: Test data extraction
    print("\n5. Testing data extraction...")
    extracted_data = excel_reader.extract_data_by_columns()
    
    if not extracted_data:
        print("❌ No data extracted")
        return False
    
    print(f"✅ Extracted {len(extracted_data)} records")
    
    # Show sample extracted record
    if extracted_data:
        print("\nSample extracted record:")
        for key, value in extracted_data[0].items():
            print(f"  {key}: {value}")
    
    # Step 6: Test database operations
    print("\n6. Testing database operations...")
    
    if not db_manager.create_connection():
        print("❌ Failed to create database connection")
        return False
    
    if not db_manager.create_tables():
        print("❌ Failed to create database tables")
        return False
    
    print("✅ Database setup completed")
    
    # Step 7: Test data processing
    print("\n7. Testing data processing...")
    data_processor = DataProcessor()
    
    if data_processor.process_and_save_data(extracted_data):
        print("✅ Data processing completed successfully")
        
        # Show summary
        summary = data_processor.get_data_summary()
        print("\nDatabase summary:")
        for table, count in summary.items():
            print(f"  {table}: {count} records")
    else:
        print("❌ Data processing failed")
        return False
    
    # Cleanup
    db_manager.close_connection()
    
    print("\n✅ All tests passed!")
    return True

if __name__ == "__main__":
    success = test_excel_processing()
    if not success:
        sys.exit(1)
