"""E1: so sánh local[1]/local[2], giữ hai partition và workload cố định."""
import json
import platform
import statistics
import time
from common import ROOT
from pyspark.sql import SparkSession, functions as F

results = []
for workers in (1, 2):
    spark = (SparkSession.builder.appName('Lab1-E1-Benchmark')
             .master(f'local[{workers}]')
             .config('spark.sql.shuffle.partitions', '4')
             .config('spark.default.parallelism', '2')
             .config('spark.driver.memory', '2g')
             .config('spark.sql.session.timeZone', 'UTC').getOrCreate())
    try:
        def workload():
            df = spark.range(0, 2000000, 1, 2).withColumn('group_id', F.col('id') % 10)
            return df.groupBy('group_id').agg(F.sum('id').alias('total')).orderBy('group_id').collect()
        workload()  # Làm nóng JVM trước khi đo.
        durations = []
        for _ in range(3):
            start = time.perf_counter()
            rows = workload()
            durations.append(time.perf_counter() - start)
            assert len(rows) == 10 and sum(r['total'] for r in rows) == 1999999000000
        results.append({'master': f'local[{workers}]', 'partitions': 2,
                        'seconds': durations, 'median_seconds': statistics.median(durations)})
    finally:
        spark.stop()
output = {'workload': 'range 2 triệu dòng, groupBy modulo 10 và sum(id)',
          'warmup_runs_per_configuration': 1, 'measured_runs_per_configuration': 3,
          'platform': platform.platform(), 'results': results}
path = ROOT / 'reports/lab1/e1_benchmark.json'
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(output, ensure_ascii=False, indent=2))
