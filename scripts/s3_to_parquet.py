from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("GHArchive_S3_to_Parquet") \
    .getOrCreate()

df = spark.read.json("s3://sakiladatabasedemo123/")
print("Total records:", df.count())

df.write.mode("overwrite") \
    .parquet("s3://sakiladatabasedemo123/temp/gharchive/")

spark.stop()
