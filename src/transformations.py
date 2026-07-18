from pyspark.sql import DataFrame
from pyspark.sql.functions import col, sum as spark_sum

def clean_data(df: DataFrame) -> DataFrame:
    return df.dropna(subset=["name", "amount"])

def aggregate_sales(df: DataFrame) -> DataFrame:
    return (
        df.groupBy("product")
        .agg(spark_sum("amount").alias("total"))
    )
