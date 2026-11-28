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

spark.sql("""
MERGE INTO Employee AS target
USING Employee_Stage AS source
ON target.EmployeeID = source.EmployeeID

WHEN MATCHED THEN UPDATE SET
    target.EmployeeName = source.EmployeeName,
    target.Department = source.Department,
    target.Salary = source.Salary,
    target.LastModifiedDate = source.LastModifiedDate

WHEN NOT MATCHED THEN INSERT (
    EmployeeID,
    EmployeeName,
    Department,
    Salary,
    LastModifiedDate
)
VALUES (
    source.EmployeeID,
    source.EmployeeName,
    source.Department,
    source.Salary,
    source.LastModifiedDate
)
""")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

spark.sql("SHOW TABLES").show(truncate=False)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
