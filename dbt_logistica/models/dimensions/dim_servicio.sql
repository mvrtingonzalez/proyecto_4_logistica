SELECT
    ROW_NUMBER() OVER (ORDER BY service_type)::INTEGER AS service_id,
    service_type
FROM (
    SELECT DISTINCT service_type
    FROM {{ ref('int_carrier_performance') }}
    WHERE service_type IS NOT NULL
) AS servicios
