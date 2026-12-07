SELECT order_id, carrier, service_type, origin_city, dest_city, shipping_cost, shipping_currency, route_distance_km, origin_country, dest_country, 
CASE
    WHEN route_distance_km IS NULL OR route_distance_km = 0 THEN NULL
    ELSE shipping_cost / route_distance_km
END AS costo_por_km,
AVG(shipping_cost) OVER() AS avg_shipping_cost
FROM {{ ref('stg_shipping_events')}}


