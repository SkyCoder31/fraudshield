# export_data.py
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("ExportToCSV") \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# read final training data
print("⏳ Reading Final Training Data...")
df = spark.read.format("delta").load("/tmp/delta/final_features")

# Save as Single CSV
# coalesce(1) forces all data into 1 file (easier to download)
print("💾 Exporting to CSV...")
df.coalesce(1).write \
    .option("header", "true") \
    .mode("overwrite") \
    .csv("/tmp/fraud_dataset_csv")

print("✅ Export Complete! Check /tmp/fraud_dataset_csv inside container.")