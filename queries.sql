-- name: By Contract
SELECT Contract AS segment, COUNT(*) AS customers, SUM(Churn='Yes') AS churned FROM customers GROUP BY Contract ORDER BY 1;
-- name: By Internet
SELECT InternetService AS segment, COUNT(*) AS customers, SUM(Churn='Yes') AS churned FROM customers GROUP BY InternetService ORDER BY 1;
-- name: By Tenure
SELECT CASE WHEN tenure<=12 THEN '1: 0-12 months' WHEN tenure<=36 THEN '2: 13-36 months' ELSE '3: 37+ months' END AS segment,
COUNT(*) AS customers, SUM(Churn='Yes') AS churned FROM customers GROUP BY segment ORDER BY 1;
-- name: By Payment
SELECT PaymentMethod AS segment, COUNT(*) AS customers, SUM(Churn='Yes') AS churned FROM customers GROUP BY PaymentMethod ORDER BY 1;