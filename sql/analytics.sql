SELECT COUNT(*) AS total_rows
FROM bikepoint_history;

SELECT COUNT(DISTINCT ingested_at) AS total_snapshots
FROM bikepoint_history;

SELECT
    ingested_at,
    COUNT(*) AS stations_in_snapshot
FROM bikepoint_history
GROUP BY ingested_at
ORDER BY ingested_at DESC;

SELECT
    station_name,
    nb_bikes,
    nb_docks,
    nb_empty_docks,
    nb_standard_bikes,
    nb_ebikes,
    ingested_at
FROM bikepoint_history
ORDER BY nb_bikes ASC
LIMIT 10;

SELECT
    station_name,
    nb_bikes,
    nb_docks,
    nb_empty_docks,
    nb_standard_bikes,
    nb_ebikes,
    ingested_at
FROM bikepoint_history
ORDER BY nb_bikes DESC
LIMIT 10;

SELECT
    AVG(nb_bikes) AS avg_bikes,
    AVG(nb_docks) AS avg_docks,
    AVG(nb_empty_docks) AS avg_empty_docks,
    AVG(nb_standard_bikes) AS avg_standard_bikes,
    AVG(nb_ebikes) AS avg_ebikes
FROM bikepoint_history;
