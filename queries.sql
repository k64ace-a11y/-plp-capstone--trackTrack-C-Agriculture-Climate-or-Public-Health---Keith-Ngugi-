-- 1. Monthly production trend
SELECT strftime('%Y-%m', month) AS month, ROUND(SUM(production_tonnes),1) AS production_tonnes
FROM crop_production GROUP BY strftime('%Y-%m', month) ORDER BY month;

-- 2. JOIN crop production to monthly climate by county and month
SELECT p.county, p.crop, ROUND(AVG(p.yield_t_ha),3) AS avg_yield,
       ROUND(AVG(c.rainfall_mm),1) AS avg_rainfall
FROM crop_production p
JOIN climate c ON p.county=c.county AND p.month=c.month
GROUP BY p.county,p.crop ORDER BY avg_yield DESC;

-- 3. Crop segments with more than 1,000 county-month observations (GROUP BY + HAVING)
SELECT crop, COUNT(*) AS observations, ROUND(AVG(yield_t_ha),3) AS avg_yield
FROM crop_production GROUP BY crop HAVING COUNT(*) > 1000 ORDER BY avg_yield DESC;

-- 4. Rank counties by total production (window function)
WITH county_totals AS (
  SELECT county, SUM(production_tonnes) AS production_tonnes
  FROM crop_production GROUP BY county
)
SELECT county, ROUND(production_tonnes,1) AS production_tonnes,
       RANK() OVER (ORDER BY production_tonnes DESC) AS production_rank
FROM county_totals ORDER BY production_rank;

-- 5. Compare drought and non-drought average yields
SELECT c.drought_flag, p.crop, COUNT(*) AS records,
       ROUND(AVG(p.yield_t_ha),3) AS avg_yield
FROM crop_production p JOIN climate c
 ON p.county=c.county AND p.month=c.month
GROUP BY c.drought_flag,p.crop ORDER BY p.crop,c.drought_flag;

-- 6. Monthly production change using LAG
WITH monthly AS (
 SELECT month, SUM(production_tonnes) AS production
 FROM crop_production GROUP BY month
)
SELECT month, ROUND(production,1) AS production,
       ROUND(production-LAG(production) OVER (ORDER BY month),1) AS change_vs_previous_month
FROM monthly ORDER BY month;
