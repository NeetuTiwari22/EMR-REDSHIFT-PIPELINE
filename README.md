1. An AWS EMR cluster is created to run Apache Spark jobs.
2. EMR master node is connected using SSH.
3. GHArchive dataset (JSON.gz) is downloaded using wget.
4. Raw data is uploaded to Amazon S3.
5. Spark reads JSON data from S3.
6. Spark converts JSON into optimized Parquet format.
7. Parquet data is stored in an S3 temp folder.
8. Required columns are transformed using Spark.
9. Final data is written to Amazon Redshift using JDBC.
10. Data is validated using SQL queries in Redshift.
