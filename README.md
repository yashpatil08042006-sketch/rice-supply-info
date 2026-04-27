# Rice Supply Intelligence Pipeline

An end-to-end Data Engineering pipeline that scrapes, cleans, and stores rice product data from TradeIndia into a structured SQLite database for supply-chain intelligence and analytics.

# Project Overview

The Rice Supply Intelligence Pipeline is a modular data engineering project that extracts rice product listings from TradeIndia and converts them into a structured dataset.
This project demonstrates real-world data engineering concepts:

.Web scraping using BeautifulSoup

.Data cleaning using Pandas

.Database storage using SQLite

.Modular pipeline architecture

.Automation support

.ETL workflow implementation
 
 The pipeline follows the structure:
Extract → Transform → Load (ETL)

# Problem Statement

India is one of the world's largest rice producers, but supplier and pricing data is scattered across multiple B2B portals like TradeIndia.
Because of this:

.Buyers cannot easily compare suppliers

.Analysts cannot track price trends

.Businesses cannot make fast procurement decisions

.No structured dataset exists for rice supplier intelligence

.This project solves that problem by creating a structured database automatically.

# Business Value

Stakeholders benefit in the following ways:
Procurement Teams
→ Identify competitive suppliers quickly

Market Analysts
→ Track pricing trends across locations

Agri-tech Startups
→ Build recommendation systems using structured supplier data

Data Scientists
→ Use dataset for machine learning or forecasting

Policy Researchers
→ Analyze regional supply chain distribution

This pipeline converts manual research work into a reusable automated dataset.

 # Pipeline Workflow
Step 1 — Extract (scraper.py)The scraper module:Sends HTTP requests to TradeIndiaCollects rice product listing pagesExtracts structured data fields:

.Product Name

.Price

.Supplier Name

.Location

.Minimum Order Quantity

.Contact Availability

Output:Raw dataset stored as Pandas DataFrame



Step 2 — Transform (cleaner.py)The cleaner module improves data quality:

.Removes duplicate records

.Handles missing values

.Normalizes text formatting

.Converts price columns into numeric format

.Removes invalid price entries

.Validates required fields

Output:Clean structured dataset



Step 3 — Load (database.py)
The database module

.Creates SQLite database if not available

.Creates table:rice_products

.Inserts cleaned records

.Prevents duplicates using INSERT OR IGNORE

.Allows query access using Pandas

Output:Structured relational database ready for analytics



Step 4 — Orchestrate (main.py)
Main module controls full pipeline execution:

.Runs scraper

.Runs cleaner

.Loads database

.Handles errors

.Generates execution logs
Prints pipeline summary:
.Rows scraped

.Rows cleaned

.Rows inserted


# Automation loop (runs every 60 seconds)
while True:
    csv_to_database()
    print("Waiting for next update...\n")
    time.sleep(60)
