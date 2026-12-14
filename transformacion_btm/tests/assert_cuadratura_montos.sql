WITH total_raw AS (
    SELECT SUM(
        COALESCE(anio_2015, 0) +
        COALESCE(anio_2016, 0) +
        COALESCE(anio_2017, 0) +
        COALESCE(anio_2018, 0)
    )::BIGINT AS monto_raw
    FROM {{ source('raw_chile', 'pagos_btm_raw') }}
),
total_fact AS (
    SELECT SUM(monto_pagado)::BIGINT AS monto_fact
    FROM {{ ref('fact_pagos_btm') }}
)

SELECT
    r.monto_raw,
    f.monto_fact
FROM total_raw r
CROSS JOIN total_fact f
WHERE r.monto_raw <> f.monto_fact
