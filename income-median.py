import pandas as pd
import sqlite3
from dbfread import DBF

# importing
income = pd.read_csv("income.csv", na_values = "np")
income = income.dropna()
#sa2 = pd.read_csv("SA2_2021_AUST_GDA94.csv")
#sa4 = pd.read_csv("SA4_2021_AUST_GDA2020.csv")
lol = DBF("SA2_2021_AUST_GDA94.dbf")
df = pd.DataFrame(iter(lol))

# defining conn
conn = sqlite3.connect(":memory:")

# converting
income.to_sql("income", con=conn, if_exists="replace", index=False)
df.to_sql("sa2", con=conn, if_exists='replace', index=False)

# sql
sql = """
select i.sa2_code21, i.sa2_name, i.median_income, i.mean_income, sa2.SA4_CODE21, sa2.SA4_NAME21
from income i
join sa2 on i.sa2_code21 = sa2.SA2_CODE21
where sa2.SA4_NAME21 in ('Sydney - Baulkham Hills and Hawkesbury', 'Sydney - Parramatta', 'Sydney - City and Inner South')
group by i.sa2_code21
"""
#sql = "SELECT distinct SA4_NAME21 FROM sa2"
# results
def query(conn, sql):
    return pd.read_sql_query(sql, conn)

result = query(conn, sql)
#print(result)

result.to_csv("income-sum.csv", index=False)