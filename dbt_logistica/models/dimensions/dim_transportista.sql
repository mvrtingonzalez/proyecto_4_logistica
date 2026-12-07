SELECT
    ROW_NUMBER() OVER (ORDER BY carrier)::INTEGER AS carrier_id,
    carrier
FROM (
    SELECT DISTINCT carrier
    FROM {{ ref('int_carrier_performance') }}
    WHERE carrier IS NOT NULL
) AS transportistas
