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

print(df.head())

