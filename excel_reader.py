"""
Excel file reader module for extracting data
"""
import pandas as pd
from typing import List, Dict, Any
from config import Config
import os

class ExcelReader:
    """Handles reading and parsing Excel files"""
    
    def __init__(self, file_path: str = None, sheet_name: str = None, header_row: int = None):
        self.file_path = file_path or Config.EXCEL_FILE_PATH
        self.sheet_name = sheet_name if sheet_name is not None else Config.EXCEL_SHEET_NAME
        self.header_row = header_row if header_row is not None else Config.EXCEL_HEADER_ROW
        self.data = None
        
    def read_excel_file(self) -> bool:
        """Read Excel file and load data into memory"""
        try:
            if not os.path.exists(self.file_path):
                print(f"Excel file not found: {self.file_path}")
                return False
                
            # Read Excel file with specified sheet and header row
            read_params = {
                'io': self.file_path,
                'sheet_name': self.sheet_name,
                'header': self.header_row
            }
            
            # Add sheet name if specified
            if self.sheet_name:
                read_params['sheet_name'] = self.sheet_name
                print(f"Reading sheet '{self.sheet_name}' from Excel file")
            else:
                print(f"Reading first sheet from Excel file")
            
            self.data = pd.read_excel(**read_params)
            print(f"Excel file loaded successfully: {len(self.data)} rows")
            print(f"Header row: {self.header_row}")
            return True
            
        except Exception as e:
            print(f"Error reading Excel file: {e}")
            return False
    
    def get_column_names(self) -> List[str]:
        """Get all column names from the Excel file"""
        if self.data is None:
            return []
        return self.data.columns.tolist()
    
    def extract_data_by_columns(self, column_mappings: Dict[str, str] = None) -> List[Dict[str, Any]]:
        """Extract data based on column mappings"""
        if self.data is None:
            print("No data loaded. Please read Excel file first.")
            return []
        
        mappings = column_mappings or Config.COLUMN_MAPPINGS
        extracted_data = []
        
        try:
            for index, row in self.data.iterrows():
                record = {}
                
                # Extract data for each mapped column
                for key, column_name in mappings.items():
                    if column_name in self.data.columns:
                        record[key] = row[column_name] if pd.notna(row[column_name]) else None
                    else:
                        print(f"Column '{column_name}' not found in Excel file")
                        record[key] = None
                
                # Add row index for reference
                record['row_index'] = index
                extracted_data.append(record)
            
            print(f"Extracted {len(extracted_data)} records")
            return extracted_data
            
        except Exception as e:
            print(f"Error extracting data: {e}")
            return []
    
    def preview_data(self, num_rows: int = 5) -> None:
        """Preview first few rows of data"""
        if self.data is None:
            print("No data loaded")
            return
        
        print(f"\nPreview of first {num_rows} rows:")
        print(self.data.head(num_rows).to_string())
    
    def get_data_info(self) -> Dict[str, Any]:
        """Get information about the loaded data"""
        if self.data is None:
            return {}
        
        return {
            'total_rows': len(self.data),
            'total_columns': len(self.data.columns),
            'column_names': self.data.columns.tolist(),
            'data_types': self.data.dtypes.to_dict(),
            'sheet_name': self.sheet_name,
            'header_row': self.header_row
        }
    
    def get_excel_info(self) -> Dict[str, Any]:
        """Get information about the Excel file structure"""
        try:
            if not os.path.exists(self.file_path):
                return {'error': f'File not found: {self.file_path}'}
            
            # Get sheet names
            excel_file = pd.ExcelFile(self.file_path)
            sheet_names = excel_file.sheet_names
            
            return {
                'file_path': self.file_path,
                'sheet_names': sheet_names,
                'current_sheet': self.sheet_name or sheet_names[0] if sheet_names else None,
                'header_row': self.header_row,
                'total_sheets': len(sheet_names)
            }
            
        except Exception as e:
            return {'error': f'Error reading Excel file info: {e}'}

