"""E2: nhu cầu trung bình theo giờ ngày làm việc, đối chiếu độc lập CSV."""
import csv
import json
from collections import defaultdict
from common import ROOT, spark_session
from pyspark.sql import functions as F

spark = spark_session('Lab1-E2-Workingday-Hours')
try:
    df = spark.read.csv(str(ROOT / 'data/raw/hour.csv'), header=True, inferSchema=True)
    rows = (df.filter(F.col('workingday') == 1).groupBy('hr')
            .agg(F.count('*').alias('count'), F.avg('cnt').alias('mean_cnt'))
            .orderBy('hr').collect())
    independent = defaultdict(list)
    with (ROOT / 'data/raw/hour.csv').open(encoding='utf-8', newline='') as source:
        for row in csv.DictReader(source):
            if int(row['workingday']) == 1 and int(row['hr']) in (8, 18):
                independent[int(row['hr'])].append(int(row['cnt']))
    results = [r.asDict() for r in rows]
    checks = []
    for hour, values in sorted(independent.items()):
        actual = next(row for row in results if row['hr'] == hour)
        expected = sum(values) / len(values)
        assert actual['count'] == len(values) and abs(actual['mean_cnt'] - expected) < 1e-9
        checks.append({'hour': hour, 'count': len(values), 'sum_cnt': sum(values),
                       'python_mean': expected, 'spark_mean': actual['mean_cnt']})
    output = {'description': 'Trung bình cnt theo giờ, workingday = 1',
              'results': results, 'independent_checks': checks}
    path = ROOT / 'reports/lab1/e2_query.json'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(output, ensure_ascii=False, indent=2))
finally:
    spark.stop()
