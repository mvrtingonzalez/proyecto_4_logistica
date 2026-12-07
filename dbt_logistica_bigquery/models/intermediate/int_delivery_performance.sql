SELECT
    order_id,
    carrier,
    service_type,
    shipment_created_at,
    is_delivered,
    delivery_attempts_count,
    transit_time_hours,
    transit_time_hours / 60.0 AS transit_time_hours_corrected,
    sla_hours_limit,
    first_delivery_attempt_at,
    route_distance_km,
    has_delay_flag,
    has_exception_flag,
    has_customs_issue,
    has_bad_address,
    has_lost_flag,
    CASE
        WHEN has_delay_flag IS NULL THEN 'Sin información'
        WHEN has_delay_flag = 1 THEN 'Con retraso'
        ELSE 'Sin retraso'
    END AS delay_status,
        
    CASE 
        WHEN is_delivered = FALSE THEN 'No entregado'
        WHEN transit_time_hours IS NULL OR sla_hours_limit IS NULL THEN 'Sin información'
        WHEN (transit_time_hours / 60.0) > sla_hours_limit THEN 'No cumplió'
        ELSE 'Cumplió'
    END AS sla_compliance,

    CASE   
        WHEN has_exception_flag = 1 OR has_customs_issue = 1 OR has_bad_address = 1 OR has_lost_flag = 1 THEN 'Con incidencia'
        ELSE 'Sin incidencia'
    END AS incident_status

FROM {{ ref('stg_shipping_events') }}

