create VIEW Gold.View_analysis as
WITH CTE_1 AS (
SELECT F.*,
    P.ProductName,
    P.ModelName,
    P.ProductPrice
FROM
    Gold.fact_sales F 
LEFT JOIN
    Gold.Dim_product P 
ON
    F.ProductKey = P.ProductKey )

SELECT CTE_1.ModelName, COUNT(Distinct(CTE_1.CustomerKey)) as TotalCustomer, COUNT(Distinct(CTE_1.TerritoryKey)) as TotalTerritory
FROM CTE_1 GROUP BY(CTE_1.ModelName) HAVING COUNT(Distinct(CTE_1.CustomerKey))>1000

GO