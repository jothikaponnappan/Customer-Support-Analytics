import pandas as pd
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Welcome@aspire123",
    database="support_analytics"
)

query = "SELECT * FROM support_analytics.customer_support_tickets_200k "

df = pd.read_sql(query, conn)

#missing values
print(df.isnull().sum())

# Remove Duplicates 
print(df.drop_duplicates())

# Covert Date
df['ticket_created_date'] = pd.to_datetime(df['ticket_created_date'])

df['ticket_resolved_date'] = pd.to_datetime(df['ticket_resolved_date'])

# Create resolution days column
df['resolution_days'] = (
    df['ticket_resolved_date'] - df['ticket_created_date']
).dt.days
# Save the Final dataset to file
df.to_csv('cleaned_dataset.csv',index='False')

print("Data Cleaning Completed")