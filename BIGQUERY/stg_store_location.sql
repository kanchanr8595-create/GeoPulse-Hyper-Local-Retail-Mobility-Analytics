SELECT
    store_id,
    store_name,
    store_status,

    SAFE_CAST(latitude AS FLOAT64) AS latitude,
    SAFE_CAST(longitude AS FLOAT64) AS longitude,

    SAFE_CAST(catchment_radius_m AS FLOAT64)
        AS catchment_radius_m

FROM geopluse-515615.geopluse.store_location
WHERE
    store_id IS NOT NULL