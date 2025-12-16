from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, avg, sum, stddev

#initialize spark session
spark = SparkSession.builder \
    .appName("FeatureEngineering") \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# read raw data from lake
print("⏳ Reading Raw Data from Lake...")
bronze_df = spark.read.format("delta").load("/tmp/delta/transactions")

# grouping by UserId to calculate features
print("⚙️ Calculating User Features...")
features_df = bronze_df.groupBy("user_id").agg(
    count("transaction_id").alias("total_transactions"),
    avg("amount").alias("avg_spend"),
    sum("amount").alias("total_spent"),
    stddev("amount").alias("spend_stddev")
).na.fill(0)

#results
print("📊 Generated Features Preview:")
features_df.orderBy("total_spent", ascending=False).show(5)

# writing to lake , and overwriting existing features
print("💾 Saving to Feature Store (/tmp/delta/user_features)...")
features_df.write \
    .format("delta") \
    .mode("overwrite") \
    .save("/tmp/delta/user_features")

print("✅ Feature Engineering Complete!")