import pandas as pd

df = pd.read_csv("cleaned_dataset.csv")

# Average satisfaction
print(df['customer_satisfaction_score'].mean())

# Tickets by priority
print(df['priority'].value_counts())

# SLA breaches
print(df['sla_breached'].value_counts())