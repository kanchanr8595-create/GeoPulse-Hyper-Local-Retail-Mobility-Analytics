SELECT
    g.nearest_store_id AS store_id,

    s.store_name,

    DATE(g.timestamp) AS visit_date,

    TIMESTAMP_TRUNC(
        g.timestamp,
        HOUR
    ) AS visit_hour,

    COUNT(DISTINCT g.device_id)
        AS unique_visitors

FROM `geopluse.gps_pings` AS g

INNER JOIN geopluse.store_location  AS s
    ON g.nearest_store_id = s.store_id

WHERE
    g.within_500m_of_nearest_store = TRUE
    AND g.nearest_store_id IS NOT NULL

GROUP BY
    store_id,
    store_name,
    visit_date,
    visit_hour