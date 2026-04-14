'''     IMPORTS AND CREDENTIALS     '''
import os
import json
import requests
import psycopg2
import psycopg2.extras
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from shapely import wkt
from shapely.geometry import Point, Polygon, MultiPolygon, mapping
from sqlalchemy import create_engine, text
from geoalchemy2 import Geometry, WKTElement

credentials = "Credentials.json"

def pgconnect(credential_filepath, db_schema="public"):
    with open(credential_filepath) as f:
        db_conn_dict = json.load(f)
        host       = db_conn_dict['host']
        db_user    = db_conn_dict['user']
        db_pw      = db_conn_dict['password']
        default_db = db_conn_dict['user']
        try:
            db = create_engine('postgresql+psycopg2://'+db_user+':'+db_pw+'@'+host+'/'+default_db, echo=False)
            conn = db.connect()
            print('Connected successfully.')
        except Exception as e:
            print("Unable to connect to the database.")
            print(e)
            db, conn = None, None
        return db,conn

def query(conn, sqlcmd, args=None, df=True):
    result = pd.DataFrame() if df else None
    try:
        if df:
            result = pd.read_sql_query(sqlcmd, conn, params=args)
        else:
            result = conn.execute(text(sqlcmd), args).fetchall()
            result = result[0] if len(result) == 1 else result
    except Exception as e:
        print("Error encountered: ", e, sep='\n')
    return result

'''     SCHEMAS     '''
from sqlalchemy import text
db, conn = pgconnect("Credentials.json")

conn.execute(text("""
DROP TABLE IF EXISTS "Primary";

CREATE TABLE "Primary"(
    "USE_ID" smallint PRIMARY KEY,
    "CATCH_TYPE" varchar(50),
    "USE_DESC" varchar(100),
    "KINDERGART" varchar(1),
    "YEAR1" varchar(1),
    "YEAR2" varchar(1),
    "YEAR3" varchar(1),
    "YEAR4" varchar(1),
    "YEAR5" varchar(1),
    "YEAR6" varchar(1),
    "YEAR7" varchar(1),
    "YEAR8" varchar(1),
    "YEAR9" varchar(1),
    "YEAR10" varchar(1),
    "YEAR11" varchar(1),
    "YEAR12" varchar(1),
    geom GEOMETRY(MULTIPOLYGON, 4326)
);
"""))

conn.execute(text("""
DROP TABLE IF EXISTS Secondary;

CREATE TABLE Secondary (
    "USE_ID" smallint PRIMARY KEY,
    "CATCH_TYPE" varchar(50),
    "USE_DESC" varchar(100),
    "KINDERGART" char(1),
    "YEAR1" char(1),
    "YEAR2" char(1),
    "YEAR3" char(1),
    "YEAR4" char(1),
    "YEAR5" char(1),
    "YEAR6" char(1),
    "YEAR7" char(1),
    "YEAR8" char(1),
    "YEAR9" char(1),
    "YEAR10" char(1),
    "YEAR11" char(1),
    "YEAR12" char(1),
    geom GEOMETRY(MULTIPOLYGON, 4326)
);
"""))

conn.execute(text("""
DROP TABLE IF EXISTS Future;

CREATE TABLE Future (
    "USE_ID" smallint PRIMARY KEY,
    "CATCH_TYPE" varchar(50),
    "USE_DESC" varchar(100),
    "KINDERGART" int,
    "YEAR1" int,
    "YEAR2" int,
    "YEAR3" int,
    "YEAR4" int,
    "YEAR5" int,
    "YEAR6" int,
    "YEAR7" int,
    "YEAR8" int,
    "YEAR9" int,
    "YEAR10" int,
    "YEAR11" int,
    "YEAR12" int,
    geom GEOMETRY(MULTIPOLYGON, 4326)
);
"""))

conn.execute(text("""
DROP TABLE IF EXISTS Schools;

CREATE TABLE Secondary (
    "USE_ID" smallint PRIMARY KEY,
    "CATCH_TYPE" varchar(50),
    "USE_DESC" varchar(100),
    "KINDERGART" char(1),
    "YEAR1" char(1),
    "YEAR2" char(1),
    "YEAR3" char(1),
    "YEAR4" char(1),
    "YEAR5" char(1),
    "YEAR6" char(1),
    "YEAR7" char(1),
    "YEAR8" char(1),
    "YEAR9" char(1),
    "YEAR10" char(1),
    "YEAR11" char(1),
    "YEAR12" char(1),
    "FILE" varchar(12),
    geom GEOMETRY(MULTIPOLYGON, 4326)
);
"""))

primary_df1 = gpd.read_file("catchments_primary.shp")
secondary_df1 = gpd.read_file("catchments_secondary.shp")
future_df1 = gpd.read_file("catchments_future.shp")

'''     POLYGONS        '''
srid = 4326

def create_wkt_element(geom, srid):
    if geom.geom_type == 'Polygon':
        geom = MultiPolygon([geom])
    return WKTElement(geom.wkt, srid)


primary_df1 = primary_df1.drop(columns=['ADD_DATE'])
primary_df1['geom'] = primary_df1['geometry'].apply(lambda x: create_wkt_element(geom=x,srid=srid))
primary_df1 = primary_df1.drop(columns=["geometry", "PRIORITY"])

secondary_df1 = secondary_df1.drop(columns=['ADD_DATE'])
secondary_df1['geom'] = secondary_df1['geometry'].apply(lambda x: create_wkt_element(geom=x,srid=srid))
secondary_df1 = secondary_df1.drop(columns=["geometry", "PRIORITY"])

future_df1['geom'] = future_df1['geometry'].apply(lambda x: create_wkt_element(geom=x,srid=srid))  
future_df1 = future_df1.drop(columns=["geometry", "PRIORITY"])  
columns = ['KINDERGARTEN', 'YEAR1', 'YEAR2', 'YEAR3', 'YEAR4', 'YEAR5', 'YEAR6', 'YEAR7', 'YEAR8', 'YEAR9', 'YEAR10', 'YEAR11', 'YEAR12']
future_df1[columns] = future_df1[columns].applymap(lambda x: 'N' if x == 0 else 'Y')

'''     MERGING     '''
future_df1.to_sql("future_df1", conn, index=False, if_exists="replace")
primary_df1.to_sql("primary_df1", conn, index=False, if_exists="replace")
secondary_df1.to_sql("secondary_df1", conn, index=False, if_exists="replace")

sql = """ SELECT *, 'primary' as FILE FROM "primary_df1"
UNION ALL
SELECT *, 'secondary' as FILE FROM "secondary_df1"
UNION ALL
SELECT *, 'future' as FILE FROM "future_df1";
"""

# results
def query(conn, sql):
    return pd.read_sql_query(sql, conn)

result = query(conn, sql)
#print(result)
#result.to_csv("merged-schools.csv", index=False)

'''     POPULATING TABLE    '''
'''primary_df1 = primary_df1.drop(columns=["PRIORITY"])
primary_df1.to_sql("Primary", con=conn, if_exists='append', index=False, dtype={"geom": Geometry("MULTIPOLYGON", srid=4326)})

secondary_df1 = secondary_df1.drop(columns=["PRIORITY"])
secondary_df1.to_sql("secondary", con=conn, if_exists='append', index=False, dtype={"geom": Geometry("MULTIPOLYGON", srid=4326)})

future_df1.to_sql("Future", con=conn, if_exists='append', index=False, dtype={"geom": Geometry("MULTIPOLYGON", srid=4326)})
'''

school = pd.read_csv("merged-schools.csv")
school.to_sql("Schools", con=conn, if_exists='append', index=False, dtype={"geom": Geometry("MULTIPOLYGON", srid=4326)})