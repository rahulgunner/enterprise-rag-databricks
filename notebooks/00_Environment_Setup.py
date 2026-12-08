# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///

import sys
import pyspark
import mlflow
from importlib.metadata import version, PackageNotFoundError

print("Python:", sys.version)
print("PySpark:", pyspark.__version__)
print("MLflow:", mlflow.__version__)

packages = [
    "langchain",
    "langgraph",
    "databricks-langchain",
    "databricks-vectorsearch",
    "psycopg"
]

for package in packages:
    try:
        print(f"{package}: {version(package)}")
    except PackageNotFoundError:
        print(f"{package}: Not installed")


# COMMAND ----------

# MAGIC
# MAGIC %pip install \
# MAGIC     langchain==1.5.2 \
# MAGIC     langgraph==1.2.25 \
# MAGIC     databricks-langchain==0.23.0 \
# MAGIC     databricks-ai-search
# MAGIC

# COMMAND ----------

dbutils.library.restartPython()

# COMMAND ----------


from importlib.metadata import version, PackageNotFoundError

packages = [
    "langchain",
    "langchain-core",
    "langgraph",
    "databricks-langchain",
    "databricks-ai-search",
    "mlflow"
]

for package in packages:
    try:
        print(f"{package}: {version(package)}")
    except PackageNotFoundError:
        print(f"{package}: NOT INSTALLED")


# COMMAND ----------


import langchain
import langgraph
import databricks_langchain
import mlflow

print("Core imports successful!")


# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC CREATE VOLUME IF NOT EXISTS genai_catalog.rag.documents
# MAGIC COMMENT 'Stores raw and processed documents for the Enterprise RAG application';
# MAGIC

# COMMAND ----------


base_path = "/Volumes/genai_catalog/rag/documents"

folders = [
    "raw",
    "processed",
    "archived"
]

for folder in folders:
    path = f"{base_path}/{folder}"
    dbutils.fs.mkdirs(path)
    print(f"Created/verified: {path}")

print("Document directory setup completed!")
