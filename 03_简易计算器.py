# 简易计算器
def again():
    print("是否继续计算？")
    print(" x 为拒绝，输入其他默认继续")
    game = input("在此处输入---->>>  ").strip()
    if game.lower() == 'x':
        return False
    return True

count = 0
wrong_count = 0
while True:
    count += 1
    try:
        num1 = float(input("请输入第一个数字："))
        op = input("请输入运算符：").strip()
        num2 = float(input("请输入第二个数字："))
    except ValueError:
        print("目前只支持输入整型(int)及浮点数(float)")
        print("请重新输入...")
        wrong_count += 1
        continue
    if op == '+':
        result = num1 + num2
        print(f"{num1}+{num2}={result}")
    elif op == '-':
        result = num1 - num2
        print(f"{num1}-{num2}={result}")
    elif op == '*':
        result = num1 * num2
        print(f"{num1}*{num2}={result}")
    elif op in ('/','%'):
        try:
            if op == '/':
                result = num1 / num2
            elif op == '%':
                result = num1 % num2
        except ZeroDivisionError:
            print("错误计算方式，不支持 / 或 % 0")
            print("请重新输入...")
            wrong_count += 1
            continue

        print(f"{num1}{op}{num2}={result}")
    elif op == '**':
        result = num1 ** num2
        print(f"{num1}**{num2}={result}")
    else:
        print("未知运算符，请重新输入")
        wrong_count += 1
        continue
    if not again():
        count_result = count - wrong_count
        print(f"计算结束，共计算{count}次，其中{wrong_count}次为错误计算,{count_result}次为正常计算数量。")
        break

