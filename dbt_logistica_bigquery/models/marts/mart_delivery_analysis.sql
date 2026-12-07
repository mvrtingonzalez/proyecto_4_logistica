
SELECT
    COUNT(order_id) AS total_envios,

    COUNTIF(is_delivered = TRUE
    ) AS envios_entregados,

    COUNTIF(is_delivered = FALSE
    ) AS envios_no_entregados,

    ROUND(
        COUNTIF(is_delivered = TRUE) * 100.0
        / NULLIF(COUNT(order_id), 0), 2
    ) AS porcentaje_entregas,

    COUNTIF(has_delay_flag = 1
    ) AS envios_con_retraso,

    ROUND(
        COUNTIF(has_delay_flag = 1) * 100.0
        / NULLIF(COUNT(order_id), 0), 2
    ) AS porcentaje_retrasos,

    AVG(delivery_attempts_count) AS promedio_intentos,

    AVG(transit_time_hours_corrected)
        AS promedio_tiempo_transito_horas,

    COUNTIF(sla_compliance = 'Cumplió'
    ) AS envios_cumplieron_sla,

    COUNTIF(sla_compliance IN ('Cumplió', 'No cumplió')
    ) AS envios_evaluables_sla,

    ROUND(
        COUNTIF(sla_compliance = 'Cumplió') * 100.0
        / NULLIF(
            COUNTIF(sla_compliance IN ('Cumplió', 'No cumplió')
            ), 0
        ), 2
    ) AS porcentaje_cumplimiento_sla,

    COUNTIF(incident_status = 'Con incidencia'
    ) AS envios_con_incidencia,

    COUNTIF(has_lost_flag = 1
    ) AS envios_perdidos

FROM {{ ref('int_carrier_performance') }}
