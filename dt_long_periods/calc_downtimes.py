import datetime
import io
from typing import List, Optional
from pydantic import BaseModel, Field
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns
from datetime import datetime as dt, timedelta
from sqlalchemy import create_engine, text

matplotlib.use('Agg')
pd.set_option('future.no_silent_downcasting', True)


# table_names =   ['LoggerValues', 
#     'LoggerValues_Archive_Jan2025', 'LoggerValues_Archive_Dec2024', 
#     'LoggerValues_Archive_Nov2024', 'LoggerValues_Archive_Oct2024',
#     'LoggerValues_Archive_Sep2024', 'LoggerValues_Archive_Aug2024',
#     'LoggerValues_Archive_Jul2024', 'LoggerValues_Archive_Jun2024',
#     'LoggerValues_Archive_May2024', 'LoggerValues_Archive_Apr2024',  
#     'LoggerValues_Archive_Mar2024', 'LoggerValues_Archive_Feb2024',
#     'LoggerValues_Archive_Jan2024',
#     'LoggerValues_Archive_Dec2023', 
#     ]
table_names =   ['LoggerValues', 
    'LoggerValues_Archive_Sep2025', 'LoggerValues_Archive_Aug2025',
    'LoggerValues_Archive_Jul2025', 'LoggerValues_Archive_Jun2025',
    'LoggerValues_Archive_May2025', 'LoggerValues_Archive_Apr2025',  
    'LoggerValues_Archive_Mar2025', 'LoggerValues_Archive_Feb2025',
    'LoggerValues_Archive_Jan2025',
    ]  


class CalcDowntimes(BaseModel):
    tag: Optional[str]  = None 
    start: Optional[str] = None
    end: Optional[str] = None
    class Config:
        arbitrary_types_allowed = True 
    def __init__(self, **data):      
        super().__init__(**data)

    def sql_connect(self):
        server = '10.20.2.10' 
        database = 'pulse' 
        username = 'Pulse_RO' 
        password = 'PD@T@r3@der' 
        connection_string = f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};UID={username};PWD={password}"
        return create_engine("mssql+pyodbc:///?odbc_connect=" + connection_string)

    def fetch_data_by_tag(self, tag_id: str, start: str, end: str):
        engine = self.sql_connect()
        all_data = []
        
        with engine.connect() as connection:
            for table_name in table_names:
                query_str = f"""
                    SELECT IndexTime, LoggerTagID, Value 
                    FROM {table_name} 
                    WHERE LoggerTagID = {str(tag_id)}
                    AND IndexTime BETWEEN '{start}' AND '{end}' 
                """
                
                try:
                    df = pd.read_sql(query_str, connection)
                    if not df.empty:
                        all_data.append(df)
                except Exception as e:
                    print(f"Error querying table {table_name}: {e}")
            
            if not all_data:
                return pd.DataFrame(columns=['IndexTime', 'LoggerTagID', 'Value'])
            
            # Combine all dataframes
            combined_df = pd.concat(all_data, ignore_index=True)
            combined_df['timestamp'] = pd.to_datetime(combined_df['IndexTime'])
            combined_df = combined_df.drop_duplicates()
            # Sort by timestamp in descending order
            combined_df = combined_df.sort_values('timestamp', ascending=False)
            
            return combined_df

    def calculate_downtimes(self, tag_id: str, start: str, end: str) -> pd.DataFrame:
        """
        Calculate downtime periods for a specific tag.
        Returns DataFrame with columns: start_time, end_time, duration_minutes
        """
        df = self.fetch_data_by_tag(tag_id=tag_id, start=start, end=end)
            
        # Sort by timestamp
        df = df.sort_values('timestamp')
        
        # Initialize lists to store downtime periods
        start_times = []
        end_times = []
        
        # Track state
        current_start = None
        previous_value = None
        
        # Iterate through the data
        for _, row in df.iterrows():
            current_value = row['Value']
            
            # Start of downtime (transition from 1 to 0 - equipment turns OFF)
            if previous_value == 1 and current_value == 0:
                current_start = row['timestamp']
            
            # End of downtime (transition from 0 to 1 - equipment turns back ON)
            elif previous_value == 0 and current_value == 1 and current_start is not None:
                start_times.append(current_start)
                end_times.append(row['timestamp'])
                current_start = None
            
            previous_value = current_value
        
        # Create downtime periods DataFrame
        if start_times:
            downtimes_df = pd.DataFrame({
                'start_time': start_times,
                'end_time': end_times
            })
            
            # Calculate duration in minutes
            downtimes_df['duration_minutes'] = (
                (downtimes_df['end_time'] - downtimes_df['start_time'])
                .dt.total_seconds() / 60
            ).round()
            
            return downtimes_df
        
        return pd.DataFrame(columns=['start_time', 'end_time', 'duration_minutes'])

    def calculate_analog_downtimes(self, tag_id: str, threshold: float, start: str, end: str) -> pd.DataFrame:
        """
        Calculate downtime periods for an analog tag where values are below the specified threshold.
        Returns DataFrame with columns: start_time, end_time, duration_minutes
        """
        # Fetch data for the specified tag
        df = self.fetch_data_by_tag(tag_id=tag_id, start=start, end=end)
        
        # Check if dataframe is empty
        if df.empty:
            return pd.DataFrame(columns=['start_time', 'end_time', 'duration_minutes'])
        
        # Sort by timestamp to ensure correct sequence
        df = df.sort_values('timestamp')
        
        # Convert Value column to numeric type if it's not already
        df['Value'] = pd.to_numeric(df['Value'], errors='coerce')
        
        # Initialize lists to store downtime periods
        start_times = []
        end_times = []
        
        # Track state
        is_downtime = False
        current_start = None
        
        # Iterate through the data
        for _, row in df.iterrows():
            current_value = row['Value']
            current_time = row['timestamp']
            
            # Check if value is below threshold (downtime condition)
            below_threshold = current_value < threshold
            
            # Start of downtime (transition from above threshold to below threshold)
            if not is_downtime and below_threshold:
                current_start = current_time
                is_downtime = True
            
            # End of downtime (transition from below threshold to above threshold)
            elif is_downtime and not below_threshold:
                if current_start is not None:
                    start_times.append(current_start)
                    end_times.append(current_time)
                    current_start = None
                is_downtime = False
        
        # If we're still in a downtime state at the end of the data, close it with the last timestamp
        if is_downtime and current_start is not None and len(df) > 0:
            start_times.append(current_start)
            end_times.append(df['timestamp'].iloc[-1])
        
        # Create downtime periods DataFrame
        if start_times:
            downtimes_df = pd.DataFrame({
                'start_time': start_times,
                'end_time': end_times
            })
            
            # Calculate duration in minutes
            downtimes_df['duration_minutes'] = (
                (downtimes_df['end_time'] - downtimes_df['start_time'])
                .dt.total_seconds() / 60
            ).round()
            
            return downtimes_df
        
        return pd.DataFrame(columns=['start_time', 'end_time', 'duration_minutes'])
