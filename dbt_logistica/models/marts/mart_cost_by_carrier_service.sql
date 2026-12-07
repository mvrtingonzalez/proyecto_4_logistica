SELECT
    carrier, service_type,
    COUNT(order_id) AS total_envios,
    SUM(shipping_cost) AS costo_total,
    AVG(shipping_cost) AS costo_promedio,
    AVG(costo_por_km) AS costo_promedio_km

FROM {{ ref('int_shipping_costs') }}

GROUP BY carrier, service_type
ORDER BY carrier ASC, service_type ASC