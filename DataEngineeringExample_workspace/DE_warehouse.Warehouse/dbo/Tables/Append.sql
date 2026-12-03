CREATE TABLE [dbo].[Append] (
    [OrderDate]     DATE           NULL,
    [StockDate]     DATE           NULL,
    [OrderNumber]   VARCHAR (8000) NULL,
    [ProductKey]    BIGINT         NULL,
    [CustomerKey]   BIGINT         NULL,
    [TerritoryKey]  BIGINT         NULL,
    [OrderLineItem] BIGINT         NULL,
    [OrderQuantity] BIGINT         NULL
);


GO