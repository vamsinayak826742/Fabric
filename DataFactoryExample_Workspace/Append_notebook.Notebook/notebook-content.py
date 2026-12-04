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

sales2020 = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Sales Data 2020.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Sales Data 2020.csv".
display(sales2020)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

sales2021 = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Sales Data 2021.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Sales Data 2021.csv".
display(sales2021)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Display data
display(sales2020)
display(sales2021)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Append 2016 and 2017 data
df_sales_combined = sales2020.unionByName(
    sales2021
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
    .saveAsTable("Append_Notebook_Sales_2020_2021")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_result = spark.table("Append_Notebook_Sales_2020_2021")

display(df_result)

print("2016 Records:", sales2020.count())
print("2017 Records:", sales2021.count())
print("Combined Records:", df_result.count())

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
