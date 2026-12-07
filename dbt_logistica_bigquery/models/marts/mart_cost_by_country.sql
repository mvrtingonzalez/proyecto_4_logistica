SELECT
    dest_country,

    COUNT(order_id) AS total_envios,

    SUM(shipping_cost) AS costo_total,

    AVG(shipping_cost) AS costo_promedio,

    AVG(route_distance_km) AS distancia_promedio_km,

    AVG(costo_por_km) AS costo_promedio_km

FROM {{ ref('int_shipping_costs') }}

GROUP BY dest_country