WITH pagos_unpivot AS (
    SELECT
        d.region_id,
        u.anio,
        u.monto::BIGINT AS monto_pagado
    FROM {{ source('raw_chile', 'pagos_btm_raw') }} r
    JOIN {{ ref('dim_region') }} d
        ON r.region = d.region_original
    CROSS JOIN LATERAL (
        VALUES
            (2015, r.anio_2015),
            (2016, r.anio_2016),
            (2017, r.anio_2017),
            (2018, r.anio_2018)
    ) AS u(anio, monto)
    WHERE u.monto IS NOT NULL
)

SELECT
    ROW_NUMBER() OVER (ORDER BY region_id, anio)::INT AS pago_id,
    region_id,
    anio,
    monto_pagado
FROM pagos_unpivot
