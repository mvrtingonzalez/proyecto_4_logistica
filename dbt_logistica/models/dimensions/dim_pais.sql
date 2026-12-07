SELECT
    ROW_NUMBER() OVER (ORDER BY pais)::INTEGER AS country_id,
    pais AS country_code
FROM (
    SELECT origin_country AS pais
    FROM {{ ref('int_shipping_costs') }}
    WHERE origin_country IS NOT NULL

    UNION

    SELECT dest_country AS pais
    FROM {{ ref('int_shipping_costs') }}
    WHERE dest_country IS NOT NULL
) AS paises
