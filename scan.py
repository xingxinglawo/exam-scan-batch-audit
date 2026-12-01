"""按考场名单与扫描页号生成漏扫、重扫和额外页面清单。"""
from collections import Counter

def compare(expected, scanned):
    counts=Counter(scanned)
    return sorted(expected-counts.keys()), sorted(key for key,count in counts.items() if count>1), sorted(counts.keys()-expected)


# Entry function: compare
def evaluate(case):
    return list(compare(set(case["expectedPages"]),case["scans"]))

"""Run a small imported project on the bundled sample JSON."""
import json
from pathlib import Path

def sample():
    return json.loads(Path(__file__).with_name("样例数据.json").read_text(encoding="utf-8"))

def evaluate_demo():
    return evaluate(sample())

if __name__=="__main__":
    print(json.dumps(evaluate_demo(),ensure_ascii=False,indent=2))
