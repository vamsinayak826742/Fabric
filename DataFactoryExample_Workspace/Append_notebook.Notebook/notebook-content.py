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

# Read Sales 2016
df_sales_2016 = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load("Files/CopyMultipleFiles_parameters/AdventureWorks_Sales_2016.csv")

# Read Sales 2017
df_sales_2017 = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load("Files/CopyMultipleFiles_parameters/AdventureWorks_Sales_2017.csv")

# Display data
display(df_sales_2016)
display(df_sales_2017)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Append 2016 and 2017 data
df_sales_combined = df_sales_2016.unionByName(
    df_sales_2017
)

display(df_sales_combined)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_sales_combined.write \
    .format("delta") \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable("Append_Notebook")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_result = spark.table("Append_Notebook")

display(df_result)

print("2016 Records:", df_sales_2016.count())
print("2017 Records:", df_sales_2017.count())
print("Combined Records:", df_result.count())

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
