# read_delta.py
from pyspark.sql import SparkSession

#initialize spark session
spark = SparkSession.builder \
    .appName("DeltaReader") \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# reading from lake
print("⏳ Reading from Delta Lake...")
df = spark.read.format("delta").load("//tmp/delta/transactions")

# stats
count = df.count()
print(f"✅ Total Transactions Captured: {count}")

print("📊 Recent Transactions:")
df.orderBy("timestamp", ascending=False).show(5)