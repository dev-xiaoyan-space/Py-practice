# 待办清单
import time
import json
import os

# 定义数据文件名
DATA_FILE = "todo.json"

# 定义读取函数
def load_json():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE,'r',encoding='utf-8') as f:
                return json.load(f)
        except(json.JSONDecodeError,OSError):
            print("清单文件数据读取失败或不存在，已按照空清单启动")
            return []
    return []


# 定义保存函数
def save_json(todo):
    with open(DATA_FILE,'w',encoding='utf-8') as f:
        json.dump(todo,f,ensure_ascii=False,indent=2)

todo = load_json()

choice_todo = None

def choice():
    show_menu()
    global choice_todo
    choice_todo = input("选择你要操作的选项，输入对应整型（如：1/2/3/4/5）"
                      "\n     ---- >>>  ").strip()
    if choice_todo == '1':
        add_todo()
    elif choice_todo == '2':
        saw_todo()
    elif choice_todo == '3':
        search_todo()
    elif choice_todo == '4':
        edit_todo()
    elif choice_todo == '5':
        delete_todo()
    elif choice_todo == '6':
        exit_todo()
        return 'quit'
    else:
        print("没有该选项，请输入 1（添加待办）/ 2（查看待办）/ 3(搜索待办) / 4（修改代办）/ 5（删除待办）/ 6（退出程序）")


def add_todo():
    while True:
        item = input("请在此输入需要添加的代办事项："
                    "\n（若需回到主菜单请输入 < 0 > ） --- > ").strip()

        if item == '0':
            return
        elif not item:
            print("内容不能为空哦")
        else:
            todo.append(item)
            save_json(todo)

def saw_todo():
    if not todo:
        print("还没有待办哦，即将返回主菜单")
        return

    while True:
        for number,item in enumerate(todo,start=1):
            print(f"{number}.{item}\n")
        saw = input("输入 < 0 > 返回主菜单"
              "\n----->>>  ").strip()

        if saw == '0':
            return
        else:
            print("若需回到主菜单请输入 < 0 > ")
            time.sleep(0.5)

def search_todo():
    if not todo:
        print("还没有清单哦，正在返回主菜单")
        return
    search = input("\n（输入< 0 >返回主菜单）"
                   "\n请输入您需要搜索的内容：").strip().lower()
    while True:
        if search == '0':
            print("正在返回主菜单")
            return
        elif not search:
            print("搜索不能为空哦")
            search = input("\n（输入< 0 >返回主菜单）"
                           "\n请输入您需要搜索的内容：").strip().lower()
            continue

        search_results = []
        for i in todo:
            if search in i:
                search_results.append(i)
        if search_results:
            print("以下为搜索结果")
            for number,i in enumerate(search_results,start=1):
                print(f"{number}.{i}")
            search = input("\n（输入< 0 >返回主菜单）"
                           "\n请输入您需要搜索的内容：").strip().lower()
        else:
            print("未查询到结果，请重新输入")
            search = input("\n（输入< 0 >返回主菜单）"
                           "\n请输入您需要搜索的内容：").strip().lower()

def edit_todo():
    if not todo:
        print("还没有待办哦，即将返回主菜单")
        return

    while True:
        for number,item in enumerate(todo,start=1):
            print(f"{number}.{item}\n")

        try:
            index = int(input("(输入< 0 >返回主菜单)"
                              "\n请输入您需要修改的待办事项下标，如：1-10----- >>> ")) - 1
        except ValueError:
            print("请输入数字，如：1-10")
            time.sleep(1)
            continue

        if index + 1 == 0:
            print("取消修改操作中...正在返回主菜单")
            time.sleep(0.5)
            return
        elif index < 0 or index >= len(todo):
            print("\n找不到该代办，请重新输入")
            time.sleep(1)
            continue
        else:
            while True:
                new_content = input("（输入< 0 >可返回主菜单）"
                                    "\n请输入新内容："
                                    "\n ---- >>>  ").strip()

                if new_content == '0':
                    print(f"取消修改待办{index +1}...正在返回主菜单")
                    return
                elif not new_content:
                    print("修改内容不能为空哦")
                else:
                    todo[index] = new_content
                    save_json(todo)
                    print("修改成功\n")
                    time.sleep(0.5)
                    break

def delete_todo():
    if not todo:
        print("还没有待办哦，即将返回主菜单")
        return

    while True:
        try:
            for number,item in enumerate(todo,start=1):
                print(f"{number}.{item}\n")
            index = int(input("（输入< 0 >可返回主菜单）"
                              "\n请输入您需要删除的待办事项下标"
                              "\n----- >>> ")) -1
        except ValueError:
            print("（输入< 0 >可返回主菜单）"
                "\n请输入数字，如：1-10")
            time.sleep(0.5)
            continue

        if index < 0 or index >= len(todo):
            if index + 1 == 0:
                print("删除操作取消中...正在返回主菜单")
                return
            else:
                print("（输入< 0 >可返回主菜单）"
                      "\n请输入正确下标，如：1-10")
                time.sleep(0.5)
                continue
        else:
            todo.pop(index)
            save_json(todo)
            print("删除成功\n")
            if not todo:
                print("没有待办可以删除了哦，即将返回主菜单")
                return
            continue

def exit_todo():
    print("正在退出中...")
    print(f"今日汇总：目前共有{len(todo)}个待办")
    time.sleep(0.1)
    print("朝着目标努力！")
    return


def show_menu():
    time.sleep(0.5)
    print("====== 待办清单 ======")
    print("| 1. 添加待办        |")
    print("| 2. 查看待办        |")
    print("| 3. 搜索待办        |")
    print("| 4. 修改待办        |")
    print("| 5. 删除待办        |")
    print("| 6. 退出程序        |")
    print("====================")



while True:
    result = choice()
    if result == 'quit':
        break


