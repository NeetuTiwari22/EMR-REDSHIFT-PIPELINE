An AWS EMR cluster is created to run Apache Spark jobs.
EMR master node is connected using SSH.
GHArchive dataset (JSON.gz) is downloaded using wget.
Raw data is uploaded to Amazon S3.
Spark reads JSON data from S3.
spark converts JSON into optimized Parquet format.
Parquet data is stored in an S3 temp folder.
Required columns are transformed using Spark.
Final data is written to Amazon Redshift using JDBC.
Data is validated using SQL queries in Redshift.
