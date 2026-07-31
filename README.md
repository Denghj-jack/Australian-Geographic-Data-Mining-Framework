Australian Geographic Data Mining Framework

A Greater Sydney geospatial data-engineering and analytics project that combines demographic, business, income, transport, education, and point-of-interest data at the Statistical Area Level 2 (SA2) level.

The project demonstrates a complete spatial-analysis workflow using Python, Jupyter, PostgreSQL, and PostGIS: cleaning heterogeneous source files, loading spatial tables, collecting NSW points of interest, calculating regional metrics, and producing a standardised liveability or service-access score.

Project goals

The framework is designed to answer questions such as:

How do population, businesses, transport stops, schools, income, and points of interest vary across Greater Sydney?

Which SA2 regions have stronger access to services and infrastructure?

How can multiple indicators with different units be normalised and combined into a comparable regional score?

The current analysis focuses on selected Sydney SA4 regions, including:

Sydney — Baulkham Hills and Hawkesbury

Sydney — Parramatta

Sydney — City and Inner South

Data sources represented in the repository

SA2 statistical boundaries

Population by age group

Businesses by industry

Personal income statistics

Public-transport stops

Primary, secondary, and future school catchments

NSW points of interest retrieved from an ArcGIS REST service

Not every original shapefile or DBF source is committed to the repository. Some scripts expect locally downloaded datasets.

Workflow

1. Data cleaning

The Python scripts standardise column names, filter source data, convert DBF records, and export analysis-ready CSV files.

Key files:

clean.py — cleans income, business, and school-catchment data

income-median.py — joins income records to SA2 geography and filters target Sydney regions

merge_schools.py — merges school catchments and uploads spatial data to PostGIS

2. Database and spatial setup

The notebooks create and populate PostgreSQL/PostGIS tables for:

population

businesses

income

SA2 polygons

transport stops

school catchments

points of interest

Spatial columns use EPSG:4326 and are loaded through GeoPandas, Shapely, SQLAlchemy, and GeoAlchemy2.

3. NSW points-of-interest collection

Assignment.ipynb queries the NSW Spatial Services ArcGIS endpoint using the bounding envelope of each SA2 polygon, then stores returned points in the database.

4. Regional metric construction

The SQL workflow calculates indicators such as:

relevant businesses per 1,000 residents

public-transport stops within each SA2

schools relative to the young population

points of interest within each SA2

income-related regional measures

Spatial joins use PostGIS functions such as ST_Intersects.

5. Standardisation and scoring

The draft Task 3 query:

combines regional indicators;

calculates each indicator's mean and standard deviation;

converts indicators to z-scores;

combines the standardised metrics; and

applies a logistic/sigmoid transformation to produce a bounded regional score.

Technology stack

Python

Jupyter Notebook

pandas

GeoPandas

Shapely

SQLAlchemy

psycopg2

GeoAlchemy2

dbfread

PostgreSQL

PostGIS

Matplotlib

NSW ArcGIS REST API

Repository structure

Australian-Geographic-Data-Mining-Framework/
├── Assignment.ipynb                    # Main end-to-end notebook
├── 1_assignment.ipynb                  # Earlier data-loading workflow
├── 2_integrations_&_aggregations.ipynb # Data integration and aggregation
├── 3_visualisations.ipynb              # Visualisation workflow
├── datagroup.ipynb                     # Supporting group notebook
├── clean.py                            # General data-cleaning script
├── income-median.py                    # Income and SA2 preparation
├── merge_schools.py                    # School-catchment/PostGIS loader
├── Task3_preview.txt                   # Draft SQL scoring workflow
├── Task_3_results.csv                  # Saved Task 3 output
├── business.csv                        # Prepared business data
├── population_clean.csv                # Prepared population data
├── sa2_clean.csv                       # Prepared SA2 data
├── stops_clean.csv                     # Prepared transport-stop data
├── primary.csv                         # Primary-school catchments
├── secondary.csv                       # Secondary-school catchments
├── future.csv                          # Future-school catchments
└── Modified part for task2/            # Alternative Task 2 work

Prerequisites

Python 3.10 or newer

PostgreSQL 14 or newer

PostGIS extension

JupyterLab or Jupyter Notebook

Original spatial datasets referenced by the scripts

Create a virtual environment and install the main dependencies:

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install jupyter pandas geopandas shapely sqlalchemy \
  psycopg2-binary geoalchemy2 dbfread matplotlib requests

Database configuration

Several files expect a local Credentials.json file. Create one outside version control:

{
  "host": "localhost",
  "port": 5432,
  "database": "postgres",
  "user": "your_postgres_user",
  "password": "your_postgres_password"
}

Add it to .gitignore:

Credentials.json

The notebooks and scripts currently contain machine-specific paths. Update those paths before running the workflow.

Running the project

Start PostgreSQL and enable PostGIS:

CREATE EXTENSION IF NOT EXISTS postgis;

Place the required source datasets in the paths expected by the scripts, or update the paths.

Run the relevant cleaning scripts:

python clean.py
python income-median.py
python merge_schools.py

Start JupyterLab:

jupyter lab

Open Assignment.ipynb and execute the cells in order.

Review Task_3_results.csv and the visualisation notebooks for saved outputs.

Important implementation notes

The repository is a coursework-style analytical prototype rather than a packaged application.

The notebooks assume a particular local file layout and database schema.

API responses and source-data schemas may change over time.

Running POI collection repeatedly may create duplicate records unless tables are cleared or deduplicated.

Spatial operations should be checked for coordinate-reference-system consistency before distance or area calculations.

Review the draft SQL in Task3_preview.txt before using it in a production database.

Recommended improvements

Move paths and database settings into environment variables or a YAML configuration file.

Add a requirements.txt or pyproject.toml with pinned versions.

Convert notebook cells into reusable ETL modules.

Add schema validation and deduplication.

Record dataset provenance, collection dates, and licences.

Add automated tests for joins, geometry validity, and scoring calculations.

Containerise PostgreSQL/PostGIS with Docker Compose.

Publish interactive maps with Folium, Kepler.gl, or a web GIS framework.
