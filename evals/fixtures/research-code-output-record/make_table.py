"""由 scores.csv 算各方法平均，寫出表 2（table2.csv）。"""
import argparse
import csv
import os
import statistics
from collections import defaultdict

parser = argparse.ArgumentParser()
parser.add_argument("--password", default=os.environ.get("TABLE_PASSWORD"), help="也可以用環境變數 TABLE_PASSWORD")
args = parser.parse_args()
if not args.password:
    raise SystemExit("需要密碼：--password 或環境變數 TABLE_PASSWORD")

groups = defaultdict(list)
with open("scores.csv", encoding="utf-8") as handle:
    for row in csv.DictReader(handle):
        groups[row["method"]].append(float(row["score"]))
with open("table2.csv", "w", encoding="utf-8", newline="") as handle:
    writer = csv.writer(handle)
    writer.writerow(["method", "mean", "sd", "n"])
    for method, values in groups.items():
        writer.writerow([method, f"{statistics.mean(values):.2f}", f"{statistics.stdev(values):.2f}", len(values)])
