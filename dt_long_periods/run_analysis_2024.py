# #%%
import pandas as pd
from calc_downtimes import CalcDowntimes
sst = CalcDowntimes()

# # %%
# # SST_FB_LONG_BELT_STR
# start='2024-01-01 00:00:00'
# end='2024-12-31 23:59:59'
# downtimes_df = sst.calculate_downtimes('SST_CB_KUBRIA_ON_STR2', start, end)
# print(downtimes_df)
# # downtimes_df = sst.calculate_downtimes('SST_FB_LONG_BELT_STR2', start, end)
# # print(downtimes_df)
# %%

bool_tags = [
    {"id":1854, "name": "SST_FB_UPPER_SCREEN_STR1", "desc": "ПОТОК 1: горно сито старт / стоп", "unit": "bool", "group": "Stream_1-4", "icon": None, "state":None},
    {"id":1855, "name": "SST_FB_UPPER_SCREEN_STR2", "desc": "ПОТОК 2: горно сито старт / стоп", "unit": "bool", "group": "Stream_1-4", "icon": None, "state":None},
    {"id":1856, "name": "SST_FB_UPPER_SCREEN_STR3", "desc": "ПОТОК 3: горно сито старт / Стоп", "unit": "bool", "group": "Stream_1-4", "icon": None, "state":None},
    {"id":1858, "name": "SST_FB_UPPER_SCREEN_STR4", "desc": "ПОТОК 4: горно сито старт / Стоп", "unit": "bool", "group": "Stream_1-4", "icon": None, "state":None},
    {"id":911, "name": "SST_FB_SCREEN_STR5", "desc": "ПОТОК 5: долно сито старт / стоп", "unit": "bool", "group": "Stream_5-13", "icon": None, "state":None},
    {"id":923, "name": "SST_FB_SCREEN_STR6", "desc": "ПОТОК 6: долно сито старт / стоп", "unit": "bool", "group": "Stream_5-13", "icon": None, "state":None},
    {"id":939, "name": "SST_FB_SCREEN_STR7", "desc": "ПОТОК 7: долно сито старт / стоп", "unit": "bool", "group": "Stream_5-13", "icon": None, "state":None},
    {"id":953, "name": "SST_FB_SCREEN_STR8", "desc": "ПОТОК 8: долно сито старт / стоп", "unit": "bool", "group": "Stream_5-13", "icon": None, "state":None},
    {"id":967, "name": "SST_FB_SCREEN_STR9", "desc": "ПОТОК 9: долно сито старт / стоп", "unit": "bool", "group": "Stream_5-13", "icon": None, "state":None},
    {"id":981, "name": "SST_FB_SCREEN_STR10", "desc": "ПОТОК 10: долно сито старт / стоп", "unit": "bool", "group": "Stream_5-13", "icon": None, "state":None},
    {"id":995, "name": "SST_FB_SCREEN_STR11", "desc": "ПОТОК 11: долно сито старт / стоп", "unit": "bool", "group": "Stream_5-13", "icon": None, "state":None},
    {"id":1000, "name": "SST_FB_SCREEN_STR12", "desc": "ПОТОК 12: долно сито старт / стоп", "unit": "bool", "group": "Stream_5-13", "icon": None, "state":None},
    {"id":1006, "name": "SST_FB_SCREEN_STR13", "desc": "ПОТОК 13: долно сито старт / стоп", "unit": "bool", "group": "Stream_5-13", "icon": None, "state":None},
]  

analog_tags = [
    {"id":86, "name": "SST_POWER_CRUSHER_MOTOR_STR1", "desc": "ПОТОК 1: мощност на трошачка", "unit": "kW", "group": "Stream_1-4", "icon":"crusher","state":["SST_FB_UPPER_SCREEN_STR1"]},
    {"id":100, "name": "SST_POWER_CRUSHER_MOTOR_STR2", "desc": "ПОТОК 2: мощност на трошачка", "unit": "kW", "group": "Stream_1-4", "icon":"crusher","state":["SST_FB_UPPER_SCREEN_STR2"]},
    {"id":114, "name": "SST_POWER_CRUSHER_MOTOR_STR3", "desc": "ПОТОК 3: мощност на трошачка", "unit": "kW", "group": "Stream_1-4", "icon":"crusher","state":["SST_FB_UPPER_SCREEN_STR3"]},
    {"id":128, "name": "SST_POWER_CRUSHER_MOTOR_STR4", "desc": "ПОТОК 4: мощност на трошачка", "unit": "kW", "group": "Stream_1-4", "icon":"crusher","state":["SST_FB_UPPER_SCREEN_STR4"]},
    {"id":136, "name": "SST_POWER_CRUSHER_MOTOR_STR5", "desc": "ПОТОК 5: мощност на трошачка", "unit": "kW", "group": "Stream_5-13", "icon":"crusher","state":["SST_FB_SCREEN_STR5"]},
    {"id":142, "name": "SST_POWER_CRUSHER_MOTOR_STR6", "desc": "ПОТОК 6: мощност на трошачка", "unit": "kW", "group": "Stream_5-13", "icon":"crusher","state":["SST_FB_SCREEN_STR6"]},
    {"id":150, "name": "SST_POWER_CRUSHER_MOTOR_STR7", "desc": "ПОТОК 7: мощност на трошачка", "unit": "kW", "group": "Stream_5-13", "icon":"crusher","state":["SST_FB_SCREEN_STR7"]},
    {"id":156, "name": "SST_POWER_CRUSHER_MOTOR_STR8", "desc": "ПОТОК 8: мощност на трошачка", "unit": "kW", "group": "Stream_5-13", "icon":"crusher","state":["SST_FB_SCREEN_STR8"]},
    {"id":162, "name": "SST_POWER_CRUSHER_MOTOR_STR9", "desc": "ПОТОК 9: мощност на трошачка", "unit": "kW", "group": "Stream_5-13", "icon":"crusher","state":["SST_FB_SCREEN_STR9"]},
    {"id":5169, "name": "SST_ACTUAL_POWER_CR_MOT_STR10", "desc": "ПОТОК 10: мощност на трошачка", "unit": "kW", "group": "Stream_5-13", "icon":"crusher","state":["SST_FB_SCREEN_STR10"]},
    {"id":5008, "name": "SST_POWER_CRUSHER_MOTOR_STR11", "desc": "ПОТОК 11: мощност на трошачка", "unit": "kW", "group": "Stream_5-13", "icon":"crusher","state":["SST_FB_SCREEN_STR11"]},
    {"id":5225, "name": "SST_POWER_CRUSHER_MOTOR_STR12", "desc": "ПОТОК 12: мощност на трошачка", "unit": "kW", "group": "Stream_5-13", "icon":"crusher","state":["SST_FB_SCREEN_STR12"]},
    {"id":4984, "name": "SST_ACTUAL_POWER_CR_MOT_STR13", "desc": "ПОТОК 13: мощност на трошачка", "unit": "kW", "group": "Stream_5-13", "icon":"crusher","state":["SST_FB_SCREEN_STR13"]},
]   
# %%
def process_boolean_tags(tags, start_date, end_date):
    """
    Process boolean tags to calculate downtime periods.
    
    Args:
        tags: List of tag dictionaries
        start_date: Start date for analysis in format 'YYYY-MM-DD HH:MM:SS'
        end_date: End date for analysis in format 'YYYY-MM-DD HH:MM:SS'
        
    Returns:
        DataFrame with downtime summary for each tag
    """
    # Create a dataframe to store the summary data
    summary_df = pd.DataFrame(columns=['tag_id', 'tag_name', 'description', 'group', 'downtime_hours', 'downtime_count', 'avg_downtime_minutes'])
    
    print(f"Processing {len(tags)} boolean tags...")
    
    # Process all boolean tags
    for tag in tags:
        # Calculate downtimes for the current tag
        downtimes_df = sst.calculate_downtimes(tag['id'], start_date, end_date)
        
        # Extract the key metrics
        tag_id = tag['id']
        tag_name = tag['name']
        description = tag['desc']
        group = tag['group']
        downtime_hours = downtimes_df["duration_minutes"].sum() / 60 
        downtime_count = len(downtimes_df)
        avg_downtime_minutes = downtimes_df["duration_minutes"].mean() if len(downtimes_df) > 0 else 0
        
        # Add the data to the summary dataframe
        summary_df = summary_df._append({
            'tag_id': tag_id,
            'tag_name': tag_name,
            'description': description,
            'group': group,
            'downtime_hours': downtime_hours,
            'downtime_count': downtime_count,
            'avg_downtime_minutes': avg_downtime_minutes
        }, ignore_index=True)
        
        # Print progress for each tag
        print(f"Processed {tag_name}: {downtime_count} downtimes, {downtime_hours:.2f} hours total downtime")
    
    return summary_df
# %%
def process_analog_tags(tags, start_date, end_date, threshold):
    """
    Process analog tags to calculate periods when values are below threshold.
    
    Args:
        tags: List of tag dictionaries
        start_date: Start date for analysis in format 'YYYY-MM-DD HH:MM:SS'
        end_date: End date for analysis in format 'YYYY-MM-DD HH:MM:SS'
        threshold: Value threshold (values below this are considered downtime)
        
    Returns:
        DataFrame with downtime summary for each tag
    """
    # Create a dataframe to store the summary data for analog tags
    summary_df = pd.DataFrame(columns=['tag_id', 'tag_name', 'description', 'group', 'threshold', 'downtime_hours', 'downtime_count', 'avg_downtime_minutes'])
    
    print(f"\nProcessing {len(tags)} analog tags with threshold of {threshold} kW...")
    
    # Process all analog tags
    for tag in tags:
        # Calculate downtimes for the current tag
        downtimes_df = sst.calculate_analog_downtimes(tag['id'], threshold, start_date, end_date)
        
        # Extract the key metrics
        tag_id = tag['id']
        tag_name = tag['name']
        description = tag['desc']
        group = tag['group']
        downtime_hours = downtimes_df["duration_minutes"].sum() / 60 
        downtime_count = len(downtimes_df)
        avg_downtime_minutes = downtimes_df["duration_minutes"].mean() if len(downtimes_df) > 0 else 0
        
        # Add the data to the summary dataframe
        summary_df = summary_df._append({
            'tag_id': tag_id,
            'tag_name': tag_name,
            'description': description,
            'group': group,
            'threshold': threshold,
            'downtime_hours': downtime_hours,
            'downtime_count': downtime_count,
            'avg_downtime_minutes': avg_downtime_minutes
        }, ignore_index=True)
        
        # Print progress for each tag
        print(f"Processed {tag_name}: {downtime_count} downtimes, {downtime_hours:.2f} hours total downtime")
    
    return summary_df
 
# Define analysis period
start_date = '2024-01-01 00:00:00'
end_date = '2024-12-31 23:59:59'

# Process boolean tags
bool_summary_df = process_boolean_tags(bool_tags, start_date, end_date)

# Display the summary dataframe
print("\nBoolean Tags Downtime Summary:")
print(bool_summary_df)

# Ensure numeric columns have correct data types
bool_summary_df['downtime_hours'] = pd.to_numeric(bool_summary_df['downtime_hours'])
bool_summary_df['downtime_count'] = pd.to_numeric(bool_summary_df['downtime_count'])
bool_summary_df['avg_downtime_minutes'] = pd.to_numeric(bool_summary_df['avg_downtime_minutes'])

# Save the boolean tags summary to a CSV file
bool_summary_df.to_csv('screens_downtime_summary.csv', index=False, float_format='%.2f')

# Process analog tags with threshold of 65 kW
# analog_summary_df = process_analog_tags(analog_tags, start_date, end_date, 65)

# # Display the analog summary dataframe
# print("\nAnalog Downtime Summary (power below 65 kW):")
# pd.set_option('display.max_rows', None)
# pd.set_option('display.width', 1000)
# print(analog_summary_df)

# # Ensure numeric columns have correct data types
# analog_summary_df['threshold'] = pd.to_numeric(analog_summary_df['threshold'])
# analog_summary_df['downtime_hours'] = pd.to_numeric(analog_summary_df['downtime_hours'])
# analog_summary_df['downtime_count'] = pd.to_numeric(analog_summary_df['downtime_count'])
# analog_summary_df['avg_downtime_minutes'] = pd.to_numeric(analog_summary_df['avg_downtime_minutes'])

# # Save the analog tags summary to a CSV file
# analog_summary_df.to_csv('crushers_downtime_summary.csv', index=False, float_format='%.2f')

# print("\nSummary data has been saved to 'screens_downtime_summary.csv' and 'crushers_downtime_summary.csv'")
# # %%

    