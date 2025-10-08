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


table_names =   ['LoggerValues'] 


class CalcDowntimes(BaseModel):
    tag: Optional[str]  = None 
    to_date: Optional[str] = None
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

    def fetch_data_by_tag(self, tag_id: str, to_date: str, hours: int = 24):
        engine = self.sql_connect()
        all_data = []
        
        # Convert string date to datetime object
        to_date_dt = dt.strptime(to_date, '%Y-%m-%d %H:%M:%S') if isinstance(to_date, str) else to_date
        
        # Calculate from_date and convert both dates to strings for SQL query
        from_date_dt = to_date_dt - timedelta(hours=hours)
        from_date_str = from_date_dt.strftime('%Y-%m-%d %H:%M:%S')
        to_date_str = to_date_dt.strftime('%Y-%m-%d %H:%M:%S')
        
        with engine.connect() as connection:
            for table_name in table_names:
                query_str = f"""
                    SELECT IndexTime, LoggerTagID, Value 
                    FROM {table_name} 
                    WHERE LoggerTagID = {str(tag_id)}
                    AND IndexTime BETWEEN '{from_date_str}' AND '{to_date_str}' 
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
            
            print(combined_df)
            return combined_df

    def calculate_downtimes(self, tag_id: str, start: str) -> pd.DataFrame:
        """
        Calculate downtime periods for a specific tag.
        Returns DataFrame with columns: start_time, end_time, duration_minutes
        """
        df = self.fetch_data_by_tag(tag_id=tag_id, to_date=start)
            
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

