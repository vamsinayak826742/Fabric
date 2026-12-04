# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "8b100483-0da3-4e9d-98b0-1a56054efdc2",
# META       "default_lakehouse_name": "DF_Lakehouse",
# META       "default_lakehouse_workspace_id": "a45b5a05-c0ba-4c9f-9c79-2d38cea66beb",
# META       "known_lakehouses": [
# META         {
# META           "id": "8b100483-0da3-4e9d-98b0-1a56054efdc2"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

Product_Categories = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Product Categories Lookup.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Product Categories Lookup.csv".
display(Product_Categories)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

Product_Subcategories = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Product Subcategories Lookup.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Product Subcategories Lookup.csv".
display(Product_Subcategories)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import col

# Create aliases
cat = Product_Categories.alias("cat")
sub = Product_Subcategories.alias("sub")

# Join using ProductCategoryKey
df_merged = cat.join(
    sub,
    col("cat.ProductCategoryKey") == col("sub.ProductCategoryKey"),
    "left"
)

# Select columns and remove duplicate key
df_merged = df_merged.select(
    *[col(f"cat.{c}") for c in df_categories.columns],
    *[
        col(f"sub.{c}")
        for c in df_subcategories.columns
        if c != "ProductCategoryKey"
    ]
)

display(df_merged)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_merged.write \
    .format("delta") \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable("Merge_Notebook_Sales_2020_2021")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_result = spark.table("Merge_Notebook_Sales_2020_2021")

display(df_result)

print("Total Records:", df_result.count())
print("Total Columns:", len(df_result.columns))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
