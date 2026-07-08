# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。


# 存储所有学生，列表嵌套字典
student_list = []

def add_student():
    """录入学生成绩"""
    name = input("请输入学生姓名：")
    sid = input("请输入学生学号：")
    math = float(input("请输入数学成绩："))
    english = float(input("请输入英语成绩："))
    python = float(input("请输入Python成绩："))
    student = {
        "姓名": name,
        "学号": sid,
        "各科成绩": [math, english, python]
    }
    student_list.append(student)
    print(f"学生{name}信息录入成功！\n")

def search_student():
    """根据姓名查询学生信息"""
    search_name = input("输入要查询的学生姓名：")
    flag = False
    for stu in student_list:
        if stu["姓名"] == search_name:
            flag = True
            print("====学生信息====")
            print(f"姓名：{stu['姓名']}")
            print(f"学号：{stu['学号']}")
            scores = stu["各科成绩"]
            print(f"数学：{scores[0]} 英语：{scores[1]} Python：{scores[2]}")
            avg = sum(scores) / len(scores)
            print(f"平均分：{avg:.2f}")
            print("==============\n")
            break
    if not flag:
        print("未找到该学生！\n")

def stat_all():
    """全局成绩统计：平均分、最高分、最低分"""
    if len(student_list) == 0:
        print("暂无学生数据！\n")
        return
    all_scores = []
    for stu in student_list:
        all_scores.extend(stu["各科成绩"])
    avg_total = sum(all_scores) / len(all_scores)
    max_score = max(all_scores)
    min_score = min(all_scores)
    print("====全局成绩统计====")
    print(f"全部科目平均分：{avg_total:.2f}")
    print(f"所有成绩最高分：{max_score}")
    print(f"所有成绩最低分：{min_score}")
    print("===================\n")

def show_menu():
    """打印操作菜单"""
    print("====学生成绩管理系统====")
    print("1.录入学生成绩")
    print("2.查询学生信息")
    print("3.全局成绩统计")
    print("0.退出系统")
    print("=======================")

# 主循环界面
while True:
    show_menu()
    choice = input("请输入功能序号：")
    if choice == "1":
        add_student()
    elif choice == "2":
        search_student()
    elif choice == "3":
        stat_all()
    elif choice == "0":
        print("系统退出，再见！")
        break
    else:
        print("输入错误，请选择0-3的数字！\n")

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
