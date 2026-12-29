"""Consulta las tablas locales:  python consultar_spark.py "SELECT ..." """
import sys

sys.path.insert(0, "tests")
from local_run import build_spark

build_spark().sql(sys.argv[1]).show(50, truncate=False)
