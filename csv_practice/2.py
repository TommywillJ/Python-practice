import csv

# ====================== 1. 字典方式写入 & 读取 score_dict.csv ======================
headers = ["姓名", "科目", "分数"]
with open("score_dict.csv", "w", newline="", encoding="utf-8") as fp:
    writer = csv.DictWriter(fp, headers)  # 字典写入器
    writer.writeheader()  # 自动写入表头
    writer.writerow({"姓名": "小明", "科目": "英语", "分数": 96})  # 写入一行字典数据

# 读取刚才生成的字典CSV
with open("score_dict.csv", 'r', newline='', encoding='utf-8') as fp:
    reader = csv.DictReader(fp)
    print("=== 字典读取结果 ===")
    for row in reader:
        print("姓名:", row["姓名"], "科目:", row["科目"], "分数:", row["分数"])

# ====================== 2. 统计学生成绩 + 筛选高分 ======================
count = 0
print("\n=== 成绩统计与筛选 ===")
with open("student_score.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)  # 跳过表头
    for row in reader:
        count += 1
        # 筛选：语文 且 分数>90
        if row[1] == "语文" and int(row[2]) > 90:
            print("高分语文学生：", row)
print("学生总条数：", count)

# ====================== 3. 批量修改分数 + 生成新文件 ======================
all_data = []
with open("student_score.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)
    all_data.append(header)  # 保存表头

    for row in reader:
        if row[1] == "语文":
            row[2] = str(int(row[2]) + 2)  # 语文分数 +2
        all_data.append(row)

# 写入新文件 new_student_score.csv
with open("new_student_score.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(all_data)

print("\n=== 已生成新文件：new_student_score.csv（语文分数+2）===")