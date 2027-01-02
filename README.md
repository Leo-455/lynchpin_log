# lynchpin_log


明日方舟[pv4解谜](https://github.com/Leo-455/Arknights-PV4-ARG-Docs)中[lynchpin网站](https://ak.hypergryph.com/lynchpin)的循环百分数记录。

百分数以 `15 24 33 34 35 35 0 4 12` 的顺序循环

> [!NOTE]
> 该循环的顺序只是因为第一天打开网站时的百分数是 15  
> 具体介绍可[见此](https://leo-455.github.io/Arknights-PV4-ARG-Docs/zh_CN/stage2/#lynchpin-网站)

## 数据来源

最新数据来自：`https://ak.hypergryph.com/lynchpin/api/meta` 每天自动更新。

历史数据中，2024-10-21日前的记录整理自 [NGA帖子](https://ngabbs.com/read.php?tid=40003975)
以及 [共享文档](https://docs.qq.com/sheet/DUkVRbllrTmxqSkdw?tab=BB08J2)。


## 如何使用

2027-01-01 开始，数据记录在`/data`中相应年份的`year.Json`文件中。

示例：
```json
"2027-01-02": {
    "request_time": "2027-01-02T17:29:05.432151+08:00",
    "original_msg": {
        "code": 0,
        "data": {
            "progress": 12
        },
        "msg": ""
    }
}
```

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| 日期（如 `2027-01-02`） | Str | 记录对应的日期（北京时间）|
| `request_time`     | Str | 发起 API 请求时的时间，若不存在为空字符串|
| `original_msg`     | Object | API 返回的原始响应 |
| `progress`         |  | lynchpin 页面显示的百分比 |

---
旧数据存档在 `lynchpin.json` 中，尚未完成迁移

其中空的部分以及2024-07-10到2024-10-20之间的记录缺失。


感谢所有人的付出！

