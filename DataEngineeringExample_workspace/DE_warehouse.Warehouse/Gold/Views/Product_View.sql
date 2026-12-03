CREATE VIEW [Gold].[Product_View] AS select [_].[ProductKey] as [ProductKey],
    [_].[ProductSubcategoryKey] as [ProductSubcategoryKey],
    [_].[ProductSKU] as [ProductSKU],
    upper([_].[ProductName]) as [ProductName],
    [_].[ModelName] as [ModelName],
    [_].[ProductDescription] as [ProductDescription],
    [_].[ProductColor] as [ProductColor],
    [_].[ProductSize] as [ProductSize],
    [_].[ProductStyle] as [ProductStyle],
    [_].[ProductCost] as [ProductCost],
    [_].[ProductPrice] as [ProductPrice],
    [_].[ProductSKUCategory] as [ProductSKUCategory]
from [DE_warehouse].[Gold].[Dim_product] as [_]

GO