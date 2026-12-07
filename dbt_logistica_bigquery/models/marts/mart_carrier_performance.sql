
SELECT carrier,
    COUNT(order_id) AS total_envios,
    COUNTIF(is_delivered = TRUE) AS envios_entregados,
    COUNTIF(is_delivered = FALSE) AS envios_no_entregados,
    AVG(delivery_attempts_count) AS promedio_intentos,
    AVG(transit_time_hours_corrected) AS promedio_tiempo_transito_horas,
    COUNTIF(has_delay_flag = 1) AS envios_con_retraso,
    COUNTIF(has_delay_flag = 0) AS envios_sin_retraso,
    
    (
        COUNTIF(is_delivered = TRUE) * 100.0
        / NULLIF(COUNT(order_id), 0)
    ) AS porcentaje_entregas,

    COUNTIF(incident_status = 'Con incidencia') AS envios_con_incidencia,
    COUNTIF(sla_compliance = 'Cumplió') AS envios_cumplieron_sla,
    COUNTIF(sla_compliance IN ('Cumplió', 'No cumplió')) AS envios_evaluables_sla,
    
    (
        COUNTIF(sla_compliance = 'Cumplió') * 100.0 / NULLIF(
            COUNTIF(sla_compliance IN ('Cumplió', 'No cumplió')
            ), 0
        )) AS porcentaje_cumplimiento_sla,

    COUNTIF(has_customs_issue = 1) AS envios_con_problemas_aduaneros,
    COUNTIF(has_bad_address = 1) AS envios_con_direccion_incorrecta,
    COUNTIF(has_lost_flag = 1) AS envios_perdidos,

    (
        COUNTIF(has_customs_issue = 1) * 100.0
        /NULLIF(COUNT(order_id), 0)
    ) AS porcentaje_problemas_aduaneros,

     (
        COUNTIF(has_bad_address = 1) * 100.0
        /NULLIF(COUNT(order_id), 0)
    ) AS porcentaje_direcciones_incorrectas,

     (
        COUNTIF(has_lost_flag = 1) * 100.0
        /NULLIF(COUNT(order_id), 0)
    ) AS porcentaje_envios_perdidos,

     (
        COUNTIF(has_delay_flag = 1) * 100.0
        /NULLIF(COUNT(order_id), 0)
    ) AS porcentaje_retrasos

FROM {{ ref('int_carrier_performance') }}
GROUP BY carrier
