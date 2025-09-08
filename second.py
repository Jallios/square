from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lit
from pyspark.sql.types import StructType, StructField, StringType

spark = SparkSession.builder \
    .appName("ProductCategoryJoin") \
    .getOrCreate()

product_schema = StructType([
    StructField("product_id", StringType(), True),
    StructField("product_name", StringType(), True)
])

category_schema = StructType([
    StructField("category_id", StringType(), True),
    StructField("category_name", StringType(), True)
])

relation_schema = StructType([
    StructField("product_id", StringType(), True),
    StructField("category_id", StringType(), True)
])

products = spark.createDataFrame([
    ("P1", "Продукт 1"),
    ("P2", "Продукт 2"),
    ("P3", "Продукт 3"),  
    ("P4", "Продукт 4")
], product_schema)

categories = spark.createDataFrame([
    ("C1", "Категория 1"),
    ("C2", "Категория 2"),
    ("C3", "Категория 3")
], category_schema)

relations = spark.createDataFrame([
    ("P1", "C1"),
    ("P1", "C2"),
    ("P2", "C1"),
    ("P4", "C3")
], relation_schema)

def get_product_category_pairs(products_df, categories_df, relations_df):
    product_category_pairs = relations_df \
        .join(products_df, on="product_id") \
        .join(categories_df, on="category_id") \
        .select(
            col("product_name").alias("product"),
            col("category_name").alias("category")
        )
    
    products_without_categories = products_df \
        .join(relations_df, on="product_id", how="left_anti") \
        .select(
            col("product_name").alias("product"),
            lit(None).alias("category")
        )
    
    result = product_category_pairs.union(products_without_categories)
    return result

result_df = get_product_category_pairs(products, categories, relations)

result_df.show(truncate=False)
