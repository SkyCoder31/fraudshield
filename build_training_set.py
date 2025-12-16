from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, lit

spark = SparkSession.builder \
    .appName("BuildTrainingSet") \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

# read transactions
transactions_df = spark.read.format("delta").load("/tmp/delta/transactions")

# read features
features_df = spark.read.format("delta").load("/tmp/delta/user_features")

# joining transactions with features
print("🔗 Joining Transactions with User Features...")
training_df = transactions_df.join(features_df, "user_id", "left")

# generating synthetic labels
# in real life, this comes from customer support.
# here, we simulate: If amount > $4000, it's fraud (1). Else normal (0).
print("Generating Synthetic Labels...")
training_df = training_df.withColumn("is_fraud", 
    when(col("amount") > 4000, 1).otherwise(0)
)

# final training set preview
print("📊 Final Training Set Preview:")
training_df.select("transaction_id", "user_id", "amount", "avg_spend", "is_fraud").show(5)

# saving final training set
print("💾 Saving Final Table to /tmp/delta/final_features...")
training_df.write \
    .format("delta") \
    .mode("overwrite") \
    .save("/tmp/delta/final_features")