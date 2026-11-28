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

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

# Read Product Categories
df_categories = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load("Files/CopyMultipleFiles_parameters/AdventureWorks_Product_Categories.csv")

# Read Product Subcategories
df_subcategories = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load("Files/CopyMultipleFiles_parameters/AdventureWorks_Product_Subcategories.csv")

display(df_categories)
display(df_subcategories)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import col

# Create aliases
cat = df_categories.alias("cat")
sub = df_subcategories.alias("sub")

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
    .saveAsTable("Merge_Notebook")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_result = spark.table("Merge_Notebook")

display(df_result)

print("Total Records:", df_result.count())
print("Total Columns:", len(df_result.columns))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
