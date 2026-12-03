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

# MARKDOWN ********************

# # **Star Schema Preparation**

# CELL ********************

from pyspark.sql.functions import col, lit, concat, split

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Calendar Table**

# CELL ********************

Calendar = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Calendar Lookup.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Calendar Lookup.csv".
display(Calendar)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

Calendar=(Calendar.write
    .format("delta")
    .mode("append")
    .saveAsTable("Star_Schema.Calendar"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Read customers from a DF_Lakehouse**

# CELL ********************

Customer = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Customer Lookup.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Customer Lookup.csv".
display(Customer)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Transformation 1 – Create Full Name**

# CELL ********************

Customer = Customer.withColumn(
    "Full_Name",
    concat(
        col("prefix"),
        lit(" "),
        col("firstname"),
        lit(" "),
        col("lastname")
    )
)
display(Customer)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Transformation 2 – Extract email domain**

# CELL ********************

Customer = Customer.withColumn(
    "domain",
    split(col("emailaddress"), "@")[1]
)
display(Customer)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Writing the transformed DataFrame into Tables**

# CELL ********************

Customer=(Customer.write
    .format("delta")
    .mode("append")
    .saveAsTable("Star_Schema.Customer"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Transformation 4 – Extract product category from Product SKU**

# CELL ********************

Product = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Product Lookup.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Product Lookup.csv".
display(Product)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

product = Product.withColumn(
    "ProductSKU",
    split(col("ProductSKU"), "")[0]
)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import substring
product = product.withColumn(
    "ProductSKUCategory",
    substring(col("ProductSKU"), 1, 2)
)
display(product)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

Product=(product.write
    .format("delta")
    .mode("append")
    .saveAsTable("Star_Schema.Product"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Product Category**

# CELL ********************

Product_Categories = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Product Categories Lookup.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Product Categories Lookup.csv".
display(Product_Categories)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Product Subcategory**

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

Product_Cate_Subcate = Product_Categories.join(
    Product_Subcategories,
    on="ProductCategoryKey",
    how="inner"
)

display(Product_Cate_Subcate)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

Product_Category=(Product_Cate_Subcate.write
    .format("delta")
    .mode("append")
    .saveAsTable("Star_Schema.Product_Cate_Subcate"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Returns Table**

# CELL ********************

Returns = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Returns Data.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Returns Data.csv".
display(Returns)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

Returns=(Returns.write
    .format("delta")
    .mode("append")
    .saveAsTable("Star_Schema.Returns_star"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Union Sales 2020 and Sales 2021**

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

sales2022 = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Sales Data 2022.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Sales Data 2022.csv".
display(sales2022)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

sales_all = sales2020.union(sales2021).union(sales2022)

display(sales_all)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

sales=(sales_all.write
    .format("delta")
    .mode("append")
    .saveAsTable("Star_Schema.Sales"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# **Territory Table**

# CELL ********************

Territory = spark.read.format("csv").option("header","true").load("Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Territory Lookup.csv")
# df now is a Spark DataFrame containing CSV data from "Files/AdventureWorks Files/AdventureWorks Raw Data/AdventureWorks Territory Lookup.csv".
display(Territory)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

Territory=(Territory.write
    .format("delta")
    .mode("append")
    .saveAsTable("Star_Schema.Territory"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
