WITH regiones_unicas AS (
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
    FROM {{ source('raw_chile', 'pagos_btm_raw') }}
)

SELECT
    ROW_NUMBER() OVER (ORDER BY codigo_region)::INT AS region_id,
    codigo_region,
    nombre_region,
    region_original
FROM regiones_unicas
ORDER BY codigo_region
