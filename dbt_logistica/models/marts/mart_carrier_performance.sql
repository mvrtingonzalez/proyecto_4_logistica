
SELECT carrier,
    COUNT(order_id) AS total_envios,
    COUNT(*) FILTER (WHERE is_delivered = TRUE) AS envios_entregados,
    COUNT(*) FILTER (WHERE is_delivered = FALSE) AS envios_no_entregados,
    AVG(delivery_attempts_count) AS promedio_intentos,
    AVG(transit_time_hours_corrected) AS promedio_tiempo_transito_horas,
    COUNT(*) FILTER (WHERE has_delay_flag = 1) AS envios_con_retraso,
    COUNT(*) FILTER (WHERE has_delay_flag = 0) AS envios_sin_retraso,
    
    (
        COUNT(*) FILTER (WHERE is_delivered = TRUE) * 100.0
        / NULLIF(COUNT(order_id), 0)
    ) AS porcentaje_entregas,

    COUNT(*) FILTER (WHERE incident_status = 'Con incidencia') AS envios_con_incidencia,
    COUNT(*) FILTER (WHERE sla_compliance = 'Cumplió') AS envios_cumplieron_sla,
    COUNT(*) FILTER (WHERE sla_compliance IN ('Cumplió', 'No cumplió')) AS envios_evaluables_sla,
    
    (
        COUNT(*) FILTER (WHERE sla_compliance = 'Cumplió') * 100.0 / NULLIF(
            COUNT(*) FILTER (
                WHERE sla_compliance IN ('Cumplió', 'No cumplió')
            ), 0
        )) AS porcentaje_cumplimiento_sla,

    COUNT(*) FILTER (WHERE has_customs_issue = 1) AS envios_con_problemas_aduaneros,
    COUNT(*) FILTER (WHERE has_bad_address = 1) AS envios_con_direccion_incorrecta,
    COUNT(*) FILTER (WHERE has_lost_flag = 1) AS envios_perdidos,

    (
        COUNT(*) FILTER (WHERE has_customs_issue = 1) * 100.0
        /NULLIF(COUNT(order_id), 0)
    ) AS porcentaje_problemas_aduaneros,

     (
        COUNT(*) FILTER (WHERE has_bad_address = 1) * 100.0
        /NULLIF(COUNT(order_id), 0)
    ) AS porcentaje_direcciones_incorrectas,

     (
        COUNT(*) FILTER (WHERE has_lost_flag = 1) * 100.0
        /NULLIF(COUNT(order_id), 0)
    ) AS porcentaje_envios_perdidos,

     (
        COUNT(*) FILTER (WHERE has_delay_flag = 1) * 100.0
        /NULLIF(COUNT(order_id), 0)
    ) AS porcentaje_retrasos

FROM {{ ref('int_carrier_performance') }}
GROUP BY carrier
