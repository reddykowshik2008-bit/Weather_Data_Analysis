-- 1. Total number of weather records
SELECT COUNT(*) AS total_records FROM weather_records;

-- 2. Average temperature by city
SELECT city, ROUND(AVG(temperature_2m_mean), 2) AS average_temperature
FROM weather_records
GROUP BY city
ORDER BY average_temperature DESC;

-- 3. City with the highest average temperature
SELECT city, ROUND(AVG(temperature_2m_mean), 2) AS average_temperature
FROM weather_records
GROUP BY city
ORDER BY average_temperature DESC
LIMIT 1;

-- 4. Total rainfall by month
SELECT month, month_name, ROUND(SUM(precipitation_sum), 2) AS total_rainfall
FROM weather_records
GROUP BY month, month_name
ORDER BY month;

-- 5. Average humidity by season
SELECT season, ROUND(AVG(relative_humidity_2m_mean), 2) AS average_humidity
FROM weather_records
GROUP BY season
ORDER BY average_humidity DESC;

-- 6. Highest rainfall record
SELECT date, city, precipitation_sum
FROM weather_records
ORDER BY precipitation_sum DESC
LIMIT 1;

-- 7. City-wise total rainfall
SELECT city, ROUND(SUM(precipitation_sum), 2) AS total_rainfall
FROM weather_records
GROUP BY city
ORDER BY total_rainfall DESC;
