CREATE TABLE [Gold].[Dim_productcategory] (
    [ProductSubcategoryKey] BIGINT         NULL,
    [SubcategoryName]       VARCHAR (8000) NULL,
    [ProductCategoryKey]    BIGINT         NULL,
    [ProductCategoryKey.1]  BIGINT         NULL,
    [CategoryName]          VARCHAR (8000) NULL
);


GO