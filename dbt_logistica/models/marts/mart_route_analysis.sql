
SELECT
    sc.origin_country,
    sc.origin_city,
    sc.dest_country,
    sc.dest_city,

    COUNT(dp.order_id) AS total_envios,

    AVG(dp.transit_time_hours_corrected) AS promedio_tiempo_transito_horas,

    COUNT(*) FILTER (WHERE dp.has_delay_flag = 1)
        AS envios_con_retraso,

    (
        COUNT(*) FILTER (WHERE dp.has_delay_flag = 1) * 100.0
        / NULLIF(COUNT(dp.order_id), 0)
    ) AS porcentaje_retrasos,

    COUNT(*) FILTER (WHERE dp.incident_status = 'Con incidencia')
        AS envios_con_incidencia,

    COUNT(*) FILTER (WHERE dp.has_lost_flag = 1)
        AS envios_perdidos,

    AVG(sc.route_distance_km) AS distancia_promedio_km,

    AVG(sc.shipping_cost) AS costo_promedio

FROM {{ ref('int_delivery_performance') }} AS dp

INNER JOIN {{ ref('int_shipping_costs') }} AS sc
    ON dp.order_id = sc.order_id

GROUP BY
    sc.origin_country,
    sc.origin_city,
    sc.dest_country,
    sc.dest_city
