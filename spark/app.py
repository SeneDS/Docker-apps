from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
        .appName("test-vscode")
        .master("spark://localhost:7077")
        .getOrCreate()
)

df = spark.range(10)
df.show()
spark.stop()