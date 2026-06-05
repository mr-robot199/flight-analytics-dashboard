# Flight Analytics Dashboard

## Project Overview

The Flight Analytics Dashboard is a data analytics project developed using Python, MySQL, SQL, Pandas, and Streamlit. The project analyzes flight operations, airport activities, aircraft utilization, and airport delay information using multiple datasets stored in a MySQL database.

The dashboard provides interactive visualizations, airport insights, route leaderboards, flight search capabilities, and SQL query analysis through a user-friendly Streamlit interface.

---

## Technologies Used

* Python
* MySQL
* SQL
* Pandas
* Streamlit

---

## Datasets Used

The project uses the following datasets:

* Flights Data
* Airports Data
* Aircraft Data
* Airport Delays Data

All datasets are available in the `datasets` folder.

---

## Project Features

### Home Dashboard

* Project overview
* Key metrics

  * Total Flights
  * Total Airports
  * Total Aircraft
  * Total Delay Records

### Statistics & Visualizations

* Flight Status Distribution
* Top Origin Airports
* Most Used Aircraft Models
* Airport Delay Analysis

### Flight Explorer

* Search flights by airline
* Filter flights by origin airport

### Airport Details Viewer

* Airport information
* Location details
* Timezone information
* Flight activity statistics
* Airport location map
* Linked flights

### Route Leaderboards

* Most Active Airport
* Top 10 Busiest Routes

### SQL Query Dashboard

* Interactive execution of SQL analysis queries
* Display query descriptions
* Display query results

---

## SQL Analysis

The project includes 11 SQL analytical queries covering:

* Aircraft utilization
* Airport traffic analysis
* Destination airport analysis
* Domestic vs International classification
* Flight status analysis
* Cancelled flights
* Airport activity
* Arrival percentage calculations
* Route analysis

SQL scripts are available in:

```text
sql_queries/sql_queries.sql
```

Documentation is available in:

```text
docs/SQL_Queries.docx
```

---

## Database Setup

### Option 1: Import Database Dump

Import the provided database dump:

```text
flight_analytics.sql
```

into MySQL.

### Option 2: Recreate Database

Use:

```text
notebooks/database_setup.ipynb
```

to create tables and load data from the CSV files.

---

## Installation

Install required packages:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Run the Streamlit dashboard:

```bash
streamlit run streamlit_app.py
```

---

## Project Structure

```text
FLIGHT_ANALYTICS
│
├── datasets
├── docs
├── notebooks
├── sql_queries
├── flight_analytics.sql
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Important Note

Before running the application, update the MySQL database credentials in:

```text
streamlit_app.py
```

according to your local MySQL configuration.
