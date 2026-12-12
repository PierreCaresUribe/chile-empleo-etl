DROP TABLE IF EXISTS fact_pagos_btm CASCADE;
DROP TABLE IF EXISTS dim_region CASCADE;

CREATE TABLE dim_region (
    region_id SERIAL PRIMARY KEY,
    codigo_region VARCHAR(10) NOT NULL,
    nombre_region VARCHAR(100) NOT NULL,
    region_original TEXT UNIQUE NOT NULL
);

CREATE TABLE fact_pagos_btm (
    pago_id SERIAL PRIMARY KEY,
    region_id INT NOT NULL REFERENCES dim_region(region_id),
    anio INT NOT NULL,
    monto_pagado BIGINT NOT NULL,
    UNIQUE (region_id, anio)
);

INSERT INTO dim_region (codigo_region, nombre_region, region_original)
SELECT DISTINCT
    CASE
        WHEN region LIKE '% - %' THEN split_part(region, ' - ', 1)
        ELSE '0'
    END AS codigo_region,
    CASE
        WHEN region LIKE '% - %' THEN split_part(region, ' - ', 2)
        ELSE region
    END AS nombre_region,
    region AS region_original
FROM pagos_btm_raw
ORDER BY codigo_region;

INSERT INTO fact_pagos_btm (region_id, anio, monto_pagado)
SELECT
    d.region_id,
    u.anio,
    u.monto::BIGINT AS monto_pagado
FROM pagos_btm_raw r
JOIN dim_region d ON r.region = d.region_original
CROSS JOIN LATERAL (
    VALUES
        (2015, r.anio_2015),
        (2016, r.anio_2016),
        (2017, r.anio_2017),
        (2018, r.anio_2018)
) AS u(anio, monto)
WHERE u.monto IS NOT NULL;
