# tests/unit/test_transformations.py
import pytest
from pyspark.sql import SparkSession
from src.transformations import clean_data, aggregate_sales

@pytest.fixture(scope="session")
def spark():
    return SparkSession.builder \
        .master("local[*]") \
        .appName("unit-tests") \
        .getOrCreate()

def test_clean_data_removes_nulls(spark):
    data = [(1, "A", 100), (2, None, 50), (3, "B", None)]
    df = spark.createDataFrame(data, ["id", "name", "amount"])
    
    result = clean_data(df)
    
    assert result.count() == 1
    assert result.first()["id"] == 1

def test_aggregate_sales(spark):
    data = [
        ("2026-07-01", "A", 100),
        ("2026-07-01", "A", 150),
        ("2026-07-02", "B", 200)
    ]
    df = spark.createDataFrame(data, ["date", "product", "amount"])
    
    result = aggregate_sales(df)
    
    assert result.count() == 2
    assert result.filter("product = 'A'").first()["total"] == 250
