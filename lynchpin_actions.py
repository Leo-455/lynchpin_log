import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

BASE_URL = "https://ak.hypergryph.com/"
DATA_DIR = Path("data")
BJT = timezone(timedelta(hours=8))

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
        print(f"网络连接中断：{e}")
        if i < 4:
            time.sleep(5)
            print("正在重试. . .")

# 获取北京时间
bjt_time = datetime.now(BJT)
print(f"当前 BJT 时间是：{bjt_time.isoformat()}")
today = bjt_time.date()
date_str = today.isoformat()

if response is None:
    print("请求失败，退出程序")
    sys.exit(1)

number = None
try:
    number = response["data"]["progress"]  # 提取百分数
    print(f"当前百分数是：{number}")
except (KeyError, TypeError):
    print(f"API 响应格式异常：\n{response}")

# 创建或找到目录
DATA_DIR.mkdir(parents=True, exist_ok=True)
year_file = DATA_DIR / f"{today.year}.json"

if year_file.exists():
    with year_file.open("r", encoding="utf-8") as f:
        year_data = json.load(f)
else:
    year_data = {}

# 判断今天是否已经记录
if date_str in year_data:
    record:dict = year_data[date_str]
    print(f"今日百分数已记录过，最新写入时间是：{record.get("request_time")}")
    sys.exit(0)

year_data[date_str] = {
    "request_time": bjt_time.isoformat(),
    "original_msg": response
}

# 写入临时文件
temp_file = year_file.with_suffix(".json.tmp")
with temp_file.open("w", encoding="utf-8") as f:
    json.dump(year_data, f, ensure_ascii=False, indent=4)

os.replace(temp_file, year_file)

print(f"写入完成：{number}%")