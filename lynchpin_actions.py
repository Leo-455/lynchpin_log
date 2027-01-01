import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

BASE_URL = "https://ak.hypergryph.com/"
DATA_DIR = Path("data")
METADATA_FILE = Path("metadata.json")

response = None
for i in range(5):
    try:
        print(f"进行第{i}次请求. . .")
        r = requests.get(f"{BASE_URL}lynchpin/api/meta", timeout=30)
        r.raise_for_status()
        response = r.json()
        print("请求成功")
        break

    except requests.exceptions.RequestException as e:
        if i < 4:
            time.sleep(5)
        print(f"网络连接中断：{e}"
              "正在重试. . .")

if response is None:
    print("请求失败，退出程序")
    sys.exit(1)

number = response["data"]["progress"]  # 提取百分数

# 获取北京时间
BJT = timezone(timedelta(hours=8))
today = datetime.now(BJT).date()
date_str = today.isoformat()

year_file = DATA_DIR / f"{today.year}.json"

if year_file.exists():
    with year_file.open("r", encoding="utf-8") as f:
        year_data = json.load(f)
else:
    year_data = {}

# 判断今天是否已经记录
if date_str in year_data:
    print(f"今日写入已记录过：{number}%")
    sys.exit(0)

year_data[date_str] = {
    "original_msg": response
}

temp_file = year_file.with_suffix(".json.tmp")
with temp_file.open("w", encoding="utf-8") as f:
    json.dump(year_data, f, ensure_ascii=False, indent=4)

os.replace(temp_file, year_file)

# 更新元数据
metadata = {
    "update_time": date_str
}

temp_metadata = METADATA_FILE.with_suffix(".json.tmp")
with temp_metadata.open("w", encoding="utf-8") as f:
    json.dump(metadata, f, ensure_ascii=False, indent=4)

os.replace(temp_metadata, METADATA_FILE)

print(f"写入完成：{number}%")