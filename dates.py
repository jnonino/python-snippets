#!/usr/bin/env python3

from datetime import datetime

# Convert timespampt to Date Time Object
timestamp_to_convert_to_date_time_object = 1267260840
print("Timestamp to convert to Date Time Object: ", timestamp_to_convert_to_date_time_object)
date_time_object_from_timestamp = datetime.fromtimestamp(timestamp_to_convert_to_date_time_object)
print("Date Time Object: ", date_time_object_from_timestamp)

# Separator
print("========================================================================")

# Convert Date Time Object to timestamp
date_time_object_to_convert_to_timestamp = datetime.now()
print("Date Time Object to convert to Timestamp: ", date_time_object_to_convert_to_timestamp)
timestamp_from_datetime_object = datetime.timestamp(date_time_object_to_convert_to_timestamp)
print("Timestamp from Data Time Object: ", timestamp_from_datetime_object)
