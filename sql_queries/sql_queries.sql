-- SQL Query 1: Show total number of flights for each aircraft model

SELECT
    a.model,COUNT(*) AS total_flights
FROM flights f
JOIN aircraft a
    ON f.aircraft_registration = a.registration
GROUP BY a.model
ORDER BY total_flights DESC;


--SQL Query 2: List aircraft and model which is assigned to more than 5 flights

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
ORDER BY flight_count DESC;

--SQL Query 3: For each airport, display its name and the number of outbound flights, but only for airports with more than 5 flights.

SELECT
    a.airport_name,
    COUNT(*) AS flight_count
FROM flights f
JOIN airports a
    ON f.origin_icao = a.icao_code
GROUP BY a.airport_name
HAVING COUNT(*) > 5
ORDER BY flight_count DESC;

--Query 4: Find the top 3 destination airports (name, city) by number of arriving flights, sorted by count descending.

SELECT
    a.airport_name,
    a.city,
    COUNT(*) AS flight_count
FROM flights f
JOIN airports a
    ON f.destination_icao = a.icao_code
GROUP BY a.airport_name,a.city
ORDER BY flight_count DESC
LIMIT 3;


--Query 5: Show for each flight: number, origin, destination, and a label 'Domestic' or 'International' using CASE WHEN on country match.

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
    ON f.destination_icao = destination.icao_code;


--Query 6: Show the 5 most recent arrivals at “DEL(VIDP)” airport including flight number, aircraft, departure airport name, and arrival time, ordered by latest arrival.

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
LIMIT 5;

--Query 7: Find all airports with no arriving flights (never used as a destination in flights table).

SELECT
    airport_name
FROM airports
WHERE icao_code NOT IN (
    SELECT destination_icao
    FROM flights
);


--Query 8: For each airline, count the number of flights by status (e.g., 'On Time', 'Delayed', 'Cancelled') using CASE WHEN.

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
ORDER BY airline_code;

--Query 9: Show all cancelled flights, with aircraft and both airports, ordered by departure time descending.

SELECT
    flight_number as flights,
    aircraft_registration as aircrafts,
    origin_icao as origin_airport,
    destination_icao as destination_airport,
    status
FROM flights
WHERE status = 'Canceled'
ORDER BY actual_departure DESC;

-- Query 10: List all city pairs (origin-destination) that have more than 2 different aircraft models operating flights between them.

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
ORDER BY model_count DESC;

--Query 11: For each destination airport, compute the % of arrived flights (status='Arrived') among all arrivals, sorted by highest percentage. 

SELECT
    a.airport_name,
    ROUND(
        (SUM(CASE WHEN f.status = 'Arrived' THEN 1 ELSE 0 END) * 100.0)
        / COUNT(*),
        2
    ) AS departed_percentage
FROM flights f
JOIN airports a
    ON f.destination_icao = a.icao_code
GROUP BY a.airport_name
ORDER BY departed_percentage DESC;