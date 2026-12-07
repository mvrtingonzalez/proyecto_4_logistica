WITH sla_by_shipment AS (

    SELECT
        s.order_id,
        s.dest_country,
        p.sla_compliance

    FROM {{ ref('stg_shipping_events') }} AS s

    INNER JOIN {{ ref('int_delivery_performance') }} AS p
        ON s.order_id = p.order_id

)

SELECT
    dest_country,

    COUNT(*) FILTER (
        WHERE sla_compliance IN ('Cumplió', 'No cumplió')
    ) AS envios_evaluables,

    COUNT(*) FILTER (
        WHERE sla_compliance = 'Cumplió'
    ) AS envios_cumplen_sla,

    ROUND(
        COUNT(*) FILTER (WHERE sla_compliance = 'Cumplió') * 100.0 /
        NULLIF(
            COUNT(*) FILTER (
                WHERE sla_compliance IN ('Cumplió', 'No cumplió')
            ), 0
        ), 2
    ) AS porcentaje_cumplimiento_sla

FROM sla_by_shipment

GROUP BY dest_country
ORDER BY dest_country