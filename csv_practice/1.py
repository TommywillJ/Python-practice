import csv

with open('student_score.csv', 'w', newline='', encoding='utf-8') as fp:
    writer = csv.writer(fp)
    writer.writerow(["姓名", "科目", "分数"])
    writer.writerows([["张三", "语文", 90], ["李四", "语文", 100], ["王五", "语文", 95]])

# a 模式追加写入
with open("student_score.csv", "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows([["赵六", "数学", 88], ["钱七", "数学", 92]])

with open('student_score.csv', 'r', newline='', encoding='utf-8') as fp:
    reader = csv.reader(fp)
    next(reader)
    for row in reader:
        print(row)
        if row[0] == "李四":
            print("李四分数：", row[2])




