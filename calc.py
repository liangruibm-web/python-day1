import math

# 1.加法函数
def add(a, b):
    return a + b

# 2.减法函数
def sub(a, b):
    return a - b

# 3.乘除运算函数
def mul_div(a, b, op):
    if op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError("除数不能为0")
        return a / b

# 4.幂运算与开方函数
def power_sqrt(a, num):
    if num == "pow":
        n = float(input("输入次方数："))
        return a ** n
    elif num == "sqrt":
        if a < 0:
            raise ValueError("负数无法开平方")
        return math.sqrt(a)

# 5.写入计算历史到文件
def write_history(text):
    with open("calc_record.txt", "a", encoding="utf-8") as f:
        f.write(text + "\n")

# 6.读取历史记录
def read_history():
    try:
        with open("calc_record.txt", "r", encoding="utf-8") as f:
            data = f.read()
        print("====历史计算记录====")
        print(data)
    except FileNotFoundError:
        print("暂无计算历史文件！")

# 计算器主逻辑
def calculator():
    print("====多功能计算器====")
    print("支持：+ - * / pow(幂) sqrt(开方) history(查看历史) exit(退出)")
    while True:
        try:
            op = input("请输入运算符号：")
            if op == "exit":
                print("计算器关闭")
                break
            if op == "history":
                read_history()
                continue
            if op not in ["+", "-", "*", "/", "pow", "sqrt"]:
                print("运算符输入错误！")
                continue

            num1 = float(input("输入第一个数字："))
            if op == "sqrt":
                res = power_sqrt(num1, "sqrt")
                record = f"sqrt({num1}) = {res}"
            elif op == "pow":
                res = power_sqrt(num1, "pow")
                record = f"{num1} ** n = {res}"
            else:
                num2 = float(input("输入第二个数字："))
                if op == "+":
                    res = add(num1, num2)
                elif op == "-":
                    res = sub(num1, num2)
                else:
                    res = mul_div(num1, num2, op)
                record = f"{num1} {op} {num2} = {res}"

            print("计算结果：", res)
            write_history(record)
        except ValueError as e:
            print(f"输入错误：{e}")
        except ZeroDivisionError as e:
            print(f"计算错误：{e}")
        except Exception as e:
            print(f"未知错误：{e}")

# 启动计算器
if __name__ == "__main__":
    calculator()