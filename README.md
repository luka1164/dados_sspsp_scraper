SSP-SP Crime Data Pipeline

An automated ETL (Extract, Transform, Load) pipeline designed to scrape, process, and spatialize monthly crime statistics from the São Paulo State Public Security Secretariat (SSP-SP).
Overview

This project automates the collection of public security data that is typically restricted to complex nested dropdown menus and individual Excel reports. The pipeline performs the following actions:

    Extraction: Selenium automation navigates 645+ municipalities to download monthly crime reports.

    Transformation: Cleans messy Excel formatting, handles Portuguese date encoding, and converts data into a "Long Format" (Tidy Data) panel.

    Spatialization: Merges tabular data with IBGE shapefiles using GeoPandas to create GeoJSON layers for spatial analysis.

Project Structure

The project is modularized to follow software engineering best practices:

    scraper.py: Selenium automation script with dynamic wait times and download management.

    processor.py: Data cleaning engine that maps crime categories and handles temporal formatting.

    mapping.py: GIS script to dissolve municipal boundaries into regional polygons.

    requirements.txt: List of necessary Python libraries.

Installation and Usage
1. Prerequisites

    Python 3.10 or higher.

    Firefox Browser installed.

    Geckodriver placed in the project root directory.

2. Setup

Clone the repository and install the necessary libraries:
Bash

git clone https://github.com/your-username/ssp-sp-scraper.git
cd ssp-sp-scraper
pip install -r requirements.txt

3. Execution

The scripts use dynamic paths, automatically creating the necessary folders (/data, /output) based on your current working directory.
Bash

# Step 1: Download raw data from the portal
python scraper.py

# Step 2: Process and merge files into a clean dataset
python processor.py

# Step 3: Generate Map files (GeoJSON)
python mapping.py

Data Transformation Logic

The processor addresses several complex data issues inherent in the government portal:

    Normalization: Converts wide-format monthly columns into a single "Date" column.

    Categorization: Groups over 50 specific crime types into macro-categories such as Homicides, Robberies, and Thefts.

    Cleaning: Removes footnotes, standardizes city names, and handles null values (marked as "..." in the original reports).

GIS Capabilities

The pipeline includes a dissolve operation that merges municipal boundaries into their respective Administrative Regions. This simplifies the geometry to ensure high performance in web-based visualizations or Power BI dashboards.
