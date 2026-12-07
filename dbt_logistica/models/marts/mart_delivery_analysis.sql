
SELECT
    COUNT(order_id) AS total_envios,

    COUNT(*) FILTER (
        WHERE is_delivered = TRUE
    ) AS envios_entregados,

    COUNT(*) FILTER (
        WHERE is_delivered = FALSE
    ) AS envios_no_entregados,

    ROUND(
        COUNT(*) FILTER (WHERE is_delivered = TRUE) * 100.0
        / NULLIF(COUNT(order_id), 0), 2
    ) AS porcentaje_entregas,

    COUNT(*) FILTER (
        WHERE has_delay_flag = 1
    ) AS envios_con_retraso,

    ROUND(
        COUNT(*) FILTER (WHERE has_delay_flag = 1) * 100.0
        / NULLIF(COUNT(order_id), 0), 2
    ) AS porcentaje_retrasos,

    AVG(delivery_attempts_count) AS promedio_intentos,

    AVG(transit_time_hours_corrected)
        AS promedio_tiempo_transito_horas,

    COUNT(*) FILTER (
        WHERE sla_compliance = 'Cumplió'
    ) AS envios_cumplieron_sla,

    COUNT(*) FILTER (
        WHERE sla_compliance IN ('Cumplió', 'No cumplió')
    ) AS envios_evaluables_sla,

    ROUND(
        COUNT(*) FILTER (WHERE sla_compliance = 'Cumplió') * 100.0
        / NULLIF(
            COUNT(*) FILTER (
                WHERE sla_compliance IN ('Cumplió', 'No cumplió')
            ), 0
        ), 2
    ) AS porcentaje_cumplimiento_sla,

    COUNT(*) FILTER (
        WHERE incident_status = 'Con incidencia'
    ) AS envios_con_incidencia,

    COUNT(*) FILTER (
        WHERE has_lost_flag = 1
    ) AS envios_perdidos

FROM {{ ref('int_carrier_performance') }}
