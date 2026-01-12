from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Parquet_to_Redshift") \
    .getOrCreate()

df = spark.read.parquet("s3://sakiladatabasedemo123/temp/gharchive/")

final_df = df.select(
    df["type"].alias("event_type"),
    df["actor.login"].alias("actor_login"),
    df["repo.name"].alias("repo_name"),
    df["created_at"].cast("timestamp")
)

final_df.write \
    .format("jdbc") \
    .option("url", "jdbc:redshift://<endpoint>:5439/dev") \
    .option("dbtable", "public.gharchive_events") \
    .option("user", "admin") \
    .option("password", "*****") \
    .option("driver", "com.amazon.redshift.jdbc42.Driver") \
    .mode("append") \
    .save()

spark.stop()
