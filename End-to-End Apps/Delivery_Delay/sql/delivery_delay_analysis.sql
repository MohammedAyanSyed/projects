-- Overall Late Delivery Rate
SELECT late_delivery_risk,ROUND(CAST(COUNT(*) AS NUMERIC)/(SELECT COUNT(product_price) AS late_risk FROM delivery_delay)*100,2) FROM delivery_delay
GROUP BY late_delivery_risk
HAVING late_delivery_risk = 1;

-- Late Delivery Rate by Shipment Mode
SELECT shipping_mode,ROUND(CAST(COUNT(*) AS NUMERIC) / (SELECT COUNT(product_price) 
AS late_risk FROM delivery_delay)*100,2) FROM delivery_delay
WHERE late_delivery_risk = 1
GROUP BY shipping_mode;

-- Late Delivery Rate by Market
SELECT market,ROUND(CAST(COUNT(*) AS NUMERIC)/(SELECT COUNT(*) FROM delivery_delay)*100,2) 
AS late_risk FROM delivery_delay
WHERE late_delivery_risk = 1
GROUP BY market;

-- Late Delivery Rate by Order Region
SELECT order_region,ROUND(CAST(COUNT(*) AS NUMERIC)/(SELECT COUNT(*) FROM delivery_delay)*100,2) 
AS late_risk FROM delivery_delay
WHERE late_delivery_risk = 1
GROUP BY order_region
ORDER BY late_risk DESC LIMIT 10;

-- Monthly Late Delivery Trend
SELECT EXTRACT(MONTH FROM TO_TIMESTAMP("order_date__dateorders",'MM/DD/YYYY HH24:MI')::DATE) AS MONTH,
COUNT(*) AS late_deliveries
FROM delivery_delay
WHERE late_delivery_risk = 1
GROUP BY MONTH
ORDER BY late_deliveries DESC;

-- Late Delivery Rate by Product Category
SELECT category_name,ROUND(CAST (COUNT(*) AS NUMERIC)/(SELECT COUNT(*) FROM delivery_delay)*100,2) 
AS late_deliveries FROM delivery_delay
WHERE late_delivery_risk = 1
GROUP BY category_name
ORDER BY late_deliveries DESC LIMIT 10;

-- Late Delivery Rate by Customer Segment
SELECT customer_segment,ROUND(CAST (COUNT(*) AS NUMERIC)/(SELECT COUNT(*) FROM delivery_delay)*100,2) 
AS late_deliveries FROM delivery_delay
WHERE late_delivery_risk = 1
GROUP BY customer_segment
ORDER BY late_deliveries DESC;

-- Late Delivery Rate by Scheduled Shipping Days
SELECT days_for_shipment__scheduled,ROUND(CAST (COUNT(*) AS NUMERIC)/(SELECT COUNT(*) FROM delivery_delay)*100,2) 
AS late_deliveries FROM delivery_delay
WHERE late_delivery_risk = 1
GROUP by days_for_shipment__scheduled;

-- Late Delivery Rate by Country
SELECT order_country,ROUND(CAST(COUNT(*) AS NUMERIC)/(SELECT COUNT(*) FROM delivery_delay)*100,2)
AS late_deliveries FROM delivery_delay
WHERE late_delivery_risk = 1
GROUP BY order_country
ORDER BY late_deliveries DESC
LIMIT 10;

-- Shipping Volume
SELECT shipping_mode,COUNT(*) AS total_orders,
COUNT(*) FILTER (WHERE late_delivery_risk = 1) AS late_orders,
ROUND((COUNT(*) FILTER(WHERE late_delivery_risk = 1)::NUMERIC)/ COUNT(*)*100,2) AS late_percentage
FROM delivery_delay s
GROUP BY shipping_mode;

-- Market Above Average Late Deliveries
WITH market_late AS (
		SELECT market,ROUND((COUNT(*) FILTER (WHERE late_delivery_risk = 1)::NUMERIC)/(SELECT COUNT(*) FROM delivery_delay)*100,2)
		AS late_delivery
		FROM delivery_delay
		GROUP BY market
	),
	
overall AS (
SELECT ROUND(COUNT(*) FILTER(WHERE late_delivery_risk = 1)::NUMERIC/COUNT(*)*100,2) 
AS overall 
FROM delivery_delay
)

SELECT m.*,o.* FROM overall o
CROSS JOIN market_late m
where m.late_delivery > o.overall;

-- Ranking Top 10 Regions by Late Delivery Rate
WITH region AS (
	SELECT order_region,
	COUNT(*) AS total_orders,
	COUNT(*) FILTER(WHERE late_delivery_risk=1) as late_orders
	FROM delivery_delay
	GROUP BY order_region 
),

rate AS(
	SELECT *,ROUND(CAST(late_orders AS NUMERIC)/total_orders*100,2) AS late_orders_rate
	FROM region
)

SELECT *,DENSE_RANK() OVER(ORDER BY late_orders_rate DESC) FROM rate
LIMIT 10;

-- Categorizing Regions by Delivery Performance
WITH late_region AS(
	SELECT order_region,COUNT(*),
	ROUND(COUNT(*) FILTER(WHERE late_delivery_risk = 1)::NUMERIC/COUNT(*)*100,2)
	AS region_late_rate FROM delivery_delay
	GROUP BY order_region
	)
SELECT *,
CASE WHEN region_late_rate > 55 THEN 'High Delay' 
	 WHEN region_late_rate > 48 THEN 'Medium Delay'
	 ELSE 'Low Delay' END AS Performance FROM late_region;

-- Product Categories with Above Average Late Delivery Rates
WITH late_cat_rate AS (
	SELECT category_name,
	COUNT(*) AS total_orders,
	COUNT(*) FILTER (WHERE late_delivery_risk = 1) AS late_orders,
	(SELECT ROUND(COUNT(*) FILTER(WHERE late_delivery_risk = 1)::NUMERIC/COUNT(*)*100,2) 
	FROM delivery_delay)
	AS overall_late_rate,
	ROUND(COUNT(*) FILTER (WHERE late_delivery_risk = 1)::NUMERIC / COUNT(*)*100,2)
	AS late_category_rate
	FROM delivery_delay
	GROUP BY category_name
)

SELECT * FROM late_cat_rate
WHERE late_category_rate > overall_late_rate;