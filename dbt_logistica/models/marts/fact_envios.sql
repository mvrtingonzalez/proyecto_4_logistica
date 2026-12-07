
SELECT
    -- Claves foraneas
    dt.carrier_id,
    ds.service_id,
    dco.country_id AS origin_country_id,
    dcd.country_id AS dest_country_id,
    dr.route_id,

    -- Identificacion del envio
    cp.order_id,

    -- Transportista y servicio
    cp.carrier,
    cp.service_type,

    -- Ubicacion
    sc.origin_city,
    sc.origin_country,
    sc.dest_city,
    sc.dest_country,

    -- Informacion de entrega
    cp.is_delivered,
    cp.delivery_attempts_count,
    cp.shipment_created_at,
    cp.first_delivery_attempt_at,

    -- Tiempos y SLA
    cp.transit_time_hours_corrected,
    cp.sla_hours_limit,
    cp.delay_status,
    cp.sla_compliance,

    -- Costos y distancia
    cp.shipping_cost,
    cp.shipping_currency,
    cp.route_distance_km,
    cp.costo_por_km,

    -- Incidencias
    cp.incident_status,
    cp.has_delay_flag,
    cp.has_exception_flag,
    cp.has_customs_issue,
    cp.has_bad_address,
    cp.has_lost_flag

FROM {{ ref('int_carrier_performance') }} AS cp

INNER JOIN {{ ref('int_shipping_costs') }} AS sc
    ON cp.order_id = sc.order_id

LEFT JOIN {{ ref('dim_transportista') }} AS dt
    ON cp.carrier = dt.carrier

LEFT JOIN {{ ref('dim_servicio') }} AS ds
    ON cp.service_type = ds.service_type

LEFT JOIN {{ ref('dim_pais') }} AS dco
    ON sc.origin_country = dco.country_code

LEFT JOIN {{ ref('dim_pais') }} AS dcd
    ON sc.dest_country = dcd.country_code

LEFT JOIN {{ ref('dim_ruta') }} AS dr
    ON sc.origin_city = dr.origin_city
    AND sc.origin_country = dr.origin_country
    AND sc.dest_city = dr.dest_city
    AND sc.dest_country = dr.dest_country

