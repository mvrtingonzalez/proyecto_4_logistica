SELECT
    ROW_NUMBER() OVER (
        ORDER BY
            origin_country,
            origin_city,
            dest_country,
            dest_city
    )::INTEGER AS route_id,

    origin_city,
    origin_country,
    dest_city,
    dest_country

FROM (
    SELECT DISTINCT
        origin_city,
        origin_country,
        dest_city,
        dest_country
    FROM {{ ref('int_shipping_costs') }}
    WHERE
        origin_city IS NOT NULL
        AND origin_country IS NOT NULL
        AND dest_city IS NOT NULL
        AND dest_country IS NOT NULL
) AS rutas
