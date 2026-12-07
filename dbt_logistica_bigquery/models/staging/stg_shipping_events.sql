
SELECT
    -- Identificación
    order_id,
    customer_id,

    -- Transportistas
    carrier,
    service_type,

    -- Fechas
    shipment_created_at,
    first_in_transit_at,
    first_delivery_attempt_at,

    -- Ubicaciones
    origin_city,
    origin_country,
    dest_city,
    dest_country,

    -- Entregas
    is_delivered,
    delivery_attempts_count,

    -- Tiempos
    transit_time_hours,
    sla_hours_limit,

    -- Costos
    shipping_cost,
    shipping_currency,

    -- Rutas
    route_distance_km,

    -- Incidencias
    has_delay_flag,
    has_exception_flag,
    has_customs_issue,
    has_bad_address,
    has_lost_flag

FROM {{ source('logistics', 'shipping_events') }}
