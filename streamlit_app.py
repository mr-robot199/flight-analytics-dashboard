# Import required libraries

import streamlit as st
import mysql.connector
import pandas as pd


# Configure page settings

st.set_page_config(
    page_title="Flight Analytics Dashboard",
    page_icon="✈️",
    layout="wide"
)


# Create MySQL connection

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_PASSWORD",
        database="flight_analytics"
    )
    return connection


# Sidebar navigation

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a Page",
    [
    "🏠 Home",
    "📊 Statistics & Visualizations",
    "✈️ Flight Explorer",
    "🛫 Airport Details",
    "🏆 Route Leaderboards",
    "📝 SQL Query Dashboard"
    ]
)


# Home Page

if page == "🏠 Home":

    st.title("✈️ Flight Analytics Dashboard")

    connection = get_connection()
    cursor = connection.cursor()

    # Get total flights

    cursor.execute("SELECT COUNT(*) FROM flights")
    total_flights = cursor.fetchone()[0]

    # Get total airports

    cursor.execute("SELECT COUNT(*) FROM airports")
    total_airports = cursor.fetchone()[0]

    # Get total aircraft

    cursor.execute("SELECT COUNT(*) FROM aircraft")
    total_aircraft = cursor.fetchone()[0]

    # Get total delay records

    cursor.execute("SELECT COUNT(*) FROM airport_delays")
    total_delays = cursor.fetchone()[0]

    # KPI cards

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Flights", total_flights)
    col2.metric("Airports", total_airports)
    col3.metric("Aircraft", total_aircraft)
    col4.metric("Delay Records", total_delays)

    st.divider()

    st.subheader("Project Overview")

    st.write("""
    The Flight Analytics Dashboard analyzes flight operations,
    airport activities, aircraft utilization, and flight status information.
    This project uses data stored in a MySQL database and provides insights 
    through SQL analysis and interactive visualizations.
    """)

    st.subheader("Technologies Used")

    st.write("""
    • Python

    • Pandas

    • MySQL

    • SQL

    • Streamlit
    """)

    cursor.close()
    connection.close()

# Statistics & Visualizations Page

elif page == "📊 Statistics & Visualizations":

    st.title("📊 Statistics & Visualizations")

    connection = get_connection()

    # -------------------------------
    # Flight Status Distribution
    # -------------------------------

    st.subheader("✈️ Flight Status Distribution")

    query = """
    SELECT
        status,
        COUNT(*) AS flight_count
    FROM flights
    GROUP BY status
    ORDER BY flight_count DESC;
    """

    status_df = pd.read_sql(query, connection)

    st.bar_chart(
        status_df.set_index("status")
    )

    st.divider()

    # -------------------------------
    # Top Origin Airports
    # -------------------------------

    st.subheader("🛫 Top 10 Origin Airports")

    query = """
    SELECT
        a.airport_name,
        COUNT(*) AS flight_count
    FROM flights f
    JOIN airports a
        ON f.origin_icao = a.icao_code
    GROUP BY a.airport_name
    ORDER BY flight_count DESC
    LIMIT 10;
    """

    origin_df = pd.read_sql(query, connection)

    st.bar_chart(
        origin_df.set_index("airport_name")
    )

    st.divider()

    # -------------------------------
    # Most Used Aircraft Models
    # -------------------------------

    st.subheader("🛩 Top 10 Most Used Aircraft Models")

    query = """
    SELECT
        a.model,
        COUNT(*) AS flight_count
    FROM flights f
    JOIN aircraft a
        ON f.aircraft_registration = a.registration
    GROUP BY a.model
    ORDER BY flight_count DESC
    LIMIT 10;
    """

    aircraft_df = pd.read_sql(query, connection)

    st.bar_chart(
        aircraft_df.set_index("model")
    )

    st.divider()

    # -------------------------------
    # Airport Delay Analysis
    # -------------------------------

    st.subheader("⏱ Top 4 Airports with Highest Departure Delays")

    query = """
    SELECT
        airport_icao,
        MAX(median_departure_delay) AS max_departure_delay
    FROM airport_delays
    GROUP BY airport_icao
    ORDER BY max_departure_delay DESC
    LIMIT 4;
    """

    delay_df = pd.read_sql(query, connection)

    st.dataframe(delay_df)

    connection.close()

# Flight Explorer Page

elif page == "✈️ Flight Explorer":

    st.title("✈️ Flight Explorer")

    connection = get_connection()

    # ============================
    # Search Flights
    # ============================

    st.subheader("🔍 Search Flights")

    airline_query = """
    SELECT DISTINCT airline_code
    FROM flights
    ORDER BY airline_code;
    """

    airline_df = pd.read_sql(airline_query, connection)

    airline_options = ["All"] + airline_df["airline_code"].tolist()

    selected_airline = st.selectbox(
        "Search by Airline",
        airline_options
    )

    search_query = """
    SELECT
        flight_number,
        airline_code,
        origin_icao,
        destination_icao,
        status
    FROM flights
    """

    if selected_airline != "All":
        search_query += (
            f" WHERE airline_code = '{selected_airline}'"
        )

    search_results = pd.read_sql(
        search_query,
        connection
    )

    st.dataframe(
        search_results,
        use_container_width=True
    )

    st.divider()

    # ============================
    # Filter Flights
    # ============================

    st.subheader("🎯 Filter Flights")

    origin_query = """
    SELECT DISTINCT
        f.origin_icao,
        a.airport_name
    FROM flights f
    JOIN airports a
        ON f.origin_icao = a.icao_code
    ORDER BY f.origin_icao;
    """

    origin_df = pd.read_sql(
        origin_query,
        connection
    )

    origin_options = ["All"]

    airport_mapping = {}

    for _, row in origin_df.iterrows():

        airport_display = (
            f"{row['origin_icao']} - "
            f"{row['airport_name']}"
        )

        origin_options.append(airport_display)

        airport_mapping[airport_display] = (
            row["origin_icao"]
        )

    selected_origin = st.selectbox(
        "Filter by Origin Airport",
        origin_options
    )

    filter_query = """
    SELECT
        flight_number,
        airline_code,
        origin_icao,
        destination_icao,
        status
    FROM flights
    """

    if selected_origin != "All":

        selected_code = airport_mapping[
            selected_origin
        ]

        filter_query += (
            f" WHERE origin_icao = '{selected_code}'"
        )

    filter_results = pd.read_sql(
        filter_query,
        connection
    )

    st.dataframe(
        filter_results,
        use_container_width=True
    )

    connection.close()


    # Airport Details Page

elif page == "🛫 Airport Details":

    st.title("🛫 Airport Details")

    connection = get_connection()

    # ==================================
    # Airport Selection
    # ==================================

    airport_query = """
    SELECT
        icao_code,
        airport_name
    FROM airports
    ORDER BY airport_name;
    """

    airport_df = pd.read_sql(
        airport_query,
        connection
    )

    airport_options = []

    airport_mapping = {}

    for _, row in airport_df.iterrows():

        display_name = (
            f"{row['airport_name']} "
            f"({row['icao_code']})"
        )

        airport_options.append(display_name)

        airport_mapping[display_name] = row["icao_code"]

    selected_airport = st.selectbox(
        "Select Airport",
        airport_options
    )

    selected_icao = airport_mapping[selected_airport]

    # ==================================
    # Airport Details
    # ==================================

    details_query = f"""
    SELECT *
    FROM airports
    WHERE icao_code = '{selected_icao}';
    """

    airport_details = pd.read_sql(
        details_query,
        connection
    )

    airport = airport_details.iloc[0]

    st.subheader("📍 Airport Information")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "ICAO Code",
        airport["icao_code"]
    )

    col2.metric(
        "IATA Code",
        airport["iata_code"]
    )

    col3.metric(
        "Timezone",
        airport["timezone"]
    )

    st.write(
        f"**Airport Name:** {airport['airport_name']}"
    )

    st.write(
        f"**City:** {airport['city']}"
    )

    st.write(
        f"**Country:** {airport['country']}"
    )

    st.write(
        f"**Continent:** {airport['continent']}"
    )

    st.divider()

    # ==================================
    # Airport Location Map
    # ==================================

    st.subheader("🗺 Airport Location")

    map_df = pd.DataFrame({
        "lat": [airport["latitude"]],
        "lon": [airport["longitude"]]
    })

    st.map(map_df)

    st.write(
        f"Latitude: {airport['latitude']}"
    )

    st.write(
        f"Longitude: {airport['longitude']}"
    )

    st.divider()

    # ==================================
    # Flight Activity
    # ==================================

    origin_query = f"""
    SELECT COUNT(*) AS total_origin_flights
    FROM flights
    WHERE origin_icao = '{selected_icao}';
    """

    destination_query = f"""
    SELECT COUNT(*) AS total_destination_flights
    FROM flights
    WHERE destination_icao = '{selected_icao}';
    """

    origin_count = pd.read_sql(
        origin_query,
        connection
    ).iloc[0]["total_origin_flights"]

    destination_count = pd.read_sql(
        destination_query,
        connection
    ).iloc[0]["total_destination_flights"]

    st.subheader("✈️ Flight Activity")

    col4, col5 = st.columns(2)

    col4.metric(
        "Origin Flights",
        origin_count
    )

    col5.metric(
        "Destination Flights",
        destination_count
    )

    st.divider()

    # ==================================
    # Linked Flights
    # ==================================

    st.subheader("🔗 Linked Flights")

    linked_query = f"""
    SELECT
        flight_number,
        airline_code,
        origin_icao,
        destination_icao,
        status
    FROM flights
    WHERE origin_icao = '{selected_icao}'
       OR destination_icao = '{selected_icao}'
    LIMIT 20;
    """

    linked_flights = pd.read_sql(
        linked_query,
        connection
    )

    st.dataframe(
        linked_flights,
        use_container_width=True
    )

    connection.close()

# Route Leaderboards Page

elif page == "🏆 Route Leaderboards":

    st.title("🏆 Route Leaderboards")

    connection = get_connection()

    # ==================================
    # Most Active Airport
    # ==================================

    active_airport_query = """
    SELECT
        a.airport_name,
        COUNT(*) AS flight_count
    FROM flights f
    JOIN airports a
        ON f.origin_icao = a.icao_code
    GROUP BY a.airport_name
    ORDER BY flight_count DESC
    LIMIT 1;
    """

    active_airport_df = pd.read_sql(
        active_airport_query,
        connection
    )

    airport_name = active_airport_df.iloc[0]["airport_name"]
    airport_flights = active_airport_df.iloc[0]["flight_count"]

    st.metric(
        label="🏆 Most Active Airport",
        value=airport_name,
        delta=f"{airport_flights} flights"
    )

    st.divider()

    # ==================================
    # Top 10 Busiest Routes
    # ==================================

    st.subheader("✈️ Top 10 Busiest Routes")

    busiest_routes_query = """
    SELECT
        origin.airport_name AS origin_airport,
        destination.airport_name AS destination_airport,
        COUNT(*) AS flight_count
    FROM flights f

    JOIN airports origin
        ON f.origin_icao = origin.icao_code

    JOIN airports destination
        ON f.destination_icao = destination.icao_code

    GROUP BY
        origin.airport_name,
        destination.airport_name

    ORDER BY flight_count DESC

    LIMIT 10;
    """

    busiest_routes_df = pd.read_sql(
        busiest_routes_query,
        connection
    )

    st.dataframe(
        busiest_routes_df,
        use_container_width=True
    )

    connection.close()

# SQL Query Dashboard

elif page == "📝 SQL Query Dashboard":

    st.title("📝 SQL Query Dashboard")

    connection = get_connection()

    queries = {

        "Query 1": {
            "description": "Show total number of flights for each aircraft model.",
            "sql": """
            SELECT
                a.model,
                COUNT(*) AS total_flights
            FROM flights f
            JOIN aircraft a
                ON f.aircraft_registration = a.registration
            GROUP BY a.model
            ORDER BY total_flights DESC
            """
        },

        "Query 2": {
            "description": "List aircraft and model assigned to more than 5 flights.",
            "sql": """
            SELECT
                a.registration,
                a.model,
                COUNT(*) AS flight_count
            FROM flights f
            JOIN aircraft a
                ON f.aircraft_registration = a.registration
            WHERE f.aircraft_registration <> 'Unknown'
            GROUP BY a.registration, a.model
            HAVING COUNT(*) > 5
            ORDER BY flight_count DESC
            """
        },

        "Query 3": {
            "description": "Display airports with more than 5 outbound flights.",
            "sql": """
            SELECT
                a.airport_name,
                COUNT(*) AS flight_count
            FROM flights f
            JOIN airports a
                ON f.origin_icao = a.icao_code
            GROUP BY a.airport_name
            HAVING COUNT(*) > 5
            ORDER BY flight_count DESC
            """
        },

        "Query 4": {
            "description": "Find the top 3 destination airports by number of arriving flights.",
            "sql": """
            SELECT
                a.airport_name,
                a.city,
                COUNT(*) AS flight_count
            FROM flights f
            JOIN airports a
                ON f.destination_icao = a.icao_code
            GROUP BY a.airport_name, a.city
            ORDER BY flight_count DESC
            LIMIT 3
            """
        },

        "Query 5": {
            "description": "Classify flights as Domestic or International using CASE WHEN.",
            "sql": """
            SELECT
                f.flight_number,
                origin.airport_name AS origin_airport,
                destination.airport_name AS destination_airport,
                CASE
                    WHEN origin.country = destination.country
                    THEN 'Domestic'
                    ELSE 'International'
                END AS flight_type
            FROM flights f
            JOIN airports origin
                ON f.origin_icao = origin.icao_code
            JOIN airports destination
                ON f.destination_icao = destination.icao_code
            """
        },

        "Query 6": {
            "description": "Show the 5 most recent arrivals at DEL (VIDP).",
            "sql": """
            SELECT
                f.flight_number,
                f.aircraft_registration,
                a.airport_name AS departure_airport,
                f.actual_arrival AS arrival_time
            FROM flights f
            JOIN airports a
                ON f.origin_icao = a.icao_code
            WHERE f.destination_icao = 'VIDP'
            ORDER BY f.actual_arrival DESC
            LIMIT 5
            """
        },

        "Query 7": {
            "description": "Find airports with no arriving flights.",
            "sql": """
            SELECT
                airport_name
            FROM airports
            WHERE icao_code NOT IN (
                SELECT destination_icao
                FROM flights
            )
            """
        },

        "Query 8": {
            "description": "Count flights by status for each airline using CASE WHEN.",
            "sql": """
            SELECT
                airline_code,
                SUM(CASE WHEN status = 'Arrived' THEN 1 ELSE 0 END) AS arrived_count,
                SUM(CASE WHEN status = 'Departed' THEN 1 ELSE 0 END) AS departed_count,
                SUM(CASE WHEN status = 'Expected' THEN 1 ELSE 0 END) AS expected_count,
                SUM(CASE WHEN status = 'Canceled' THEN 1 ELSE 0 END) AS cancelled_count,
                SUM(CASE WHEN status = 'CanceledUncertain' THEN 1 ELSE 0 END) AS cancelled_uncertain_count,
                SUM(CASE WHEN status = 'Unknown' THEN 1 ELSE 0 END) AS unknown_count
            FROM flights
            GROUP BY airline_code
            ORDER BY airline_code
            """
        },

        "Query 9": {
            "description": "Show all cancelled flights ordered by departure time.",
            "sql": """
            SELECT
                flight_number AS flights,
                aircraft_registration AS aircrafts,
                origin_icao AS origin_airport,
                destination_icao AS destination_airport,
                status
            FROM flights
            WHERE status = 'Canceled'
            ORDER BY actual_departure DESC
            """
        },

        "Query 10": {
            "description": "List city pairs with more than 2 different aircraft models.",
            "sql": """
            SELECT
                origin.city AS origin_city,
                destination.city AS destination_city,
                COUNT(DISTINCT a.model) AS model_count
            FROM flights f
            JOIN aircraft a
                ON f.aircraft_registration = a.registration
            JOIN airports origin
                ON f.origin_icao = origin.icao_code
            JOIN airports destination
                ON f.destination_icao = destination.icao_code
            GROUP BY origin.city, destination.city
            HAVING COUNT(DISTINCT a.model) > 2
            ORDER BY model_count DESC
            """
        },

        "Query 11": {
            "description": "Calculate percentage of arrived flights at each destination airport.",
            "sql": """
            SELECT
                a.airport_name,
                ROUND(
                    (SUM(CASE WHEN f.status = 'Arrived' THEN 1 ELSE 0 END) * 100.0)
                    / COUNT(*),
                    2
                ) AS arrived_percentage
            FROM flights f
            JOIN airports a
                ON f.destination_icao = a.icao_code
            GROUP BY a.airport_name
            ORDER BY arrived_percentage DESC
            """
        }
    }

    selected_query = st.selectbox(
        "Select Query",
        list(queries.keys())
    )

    st.subheader("📖 Description")
    st.write(
        queries[selected_query]["description"]
    )

    st.subheader("📝 SQL Statement")
    st.code(
        queries[selected_query]["sql"],
        language="sql"
    )

    result_df = pd.read_sql(
        queries[selected_query]["sql"],
        connection
    )

    st.subheader("📊 Query Results")

    st.dataframe(
        result_df,
        use_container_width=True
    )

    connection.close()