SELECT
    stg.order_id,
    stg.carrier,
    stg.service_type, 
    stg.is_delivered,
    stg.delivery_attempts_count,
    stg.shipment_created_at,
    stg.first_delivery_attempt_at,
    stg.sla_hours_limit,
    stg.has_delay_flag,
    stg.has_exception_flag,
    stg.has_customs_issue,
    stg.has_bad_address,
    stg.has_lost_flag,
    dp.delay_status,
    dp.sla_compliance,
    dp.incident_status,
    dp.transit_time_hours_corrected,
    sc.shipping_cost,
    sc.shipping_currency,
    sc.route_distance_km,
    sc.costo_por_km
FROM {{ ref('stg_shipping_events') }} AS stg
INNER JOIN {{ ref('int_delivery_performance')}} AS dp on stg.order_id = dp.order_id
INNER JOIN {{ ref('int_shipping_costs')}} AS sc on stg.order_id = sc.order_id
