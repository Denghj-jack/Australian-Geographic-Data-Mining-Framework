# IMPORTING PACKAGES
import pandas as pd
from dbfread import DBF

# IMPORTING DATA
income = pd.read_csv("Income.csv", na_values = "np")
income = income.dropna()
print(income)

business = pd.read_csv("Businesses.csv")
business = business.dropna()

future = DBF('catchments_future.dbf')
future = pd.DataFrame(iter(future))
future = future.drop('ADD_DATE', axis = 1)
future = future.dropna()

primary = DBF('catchments_primary.dbf')
primary = pd.DataFrame(iter(primary))
primary = primary.drop('ADD_DATE', axis = 1)
primary = primary.dropna()

secondary = DBF('catchments_secondary.dbf')
secondary = pd.DataFrame(iter(secondary))
secondary = secondary.drop('ADD_DATE', axis = 1)
secondary = secondary.dropna()

business.to_csv('business.csv', index=False)
income.to_csv('income_cleaned.csv', index=False)
primary.to_csv('primary.csv', index=False)
secondary.to_csv('secondary.csv', index=False)
future.to_csv('future.csv', index=False)

'''print(income.columns)
print(business.columns)
print(future.columns)
print(primary.columns)
print(secondary.columns)'''