# 通讯录管理系统

# 导入re模块（用途：正则表达式）
import re
# 导入JSON数据模块
import json
# 导入os模块
import os

# 定义数据文件名
DATA_FILE = 'contacts.json'

# 定义读取函数
def load_contacts():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE,'r',encoding='UTF-8') as f:
                return json.load(f)
        except(json.JSONDecodeError,OSError):
            print("联系人数据文件损坏或读取失败，已按空通讯录启动")
            return []
    return []

# 定义保存函数
def save_contacts(contact_list):
    with open(DATA_FILE,'w',encoding='UTF-8') as f:
        json.dump(contact_list,f,ensure_ascii=False,indent=2)

contact_list = load_contacts()

# 定义主菜单函数
def menu():
    print("\n======通讯录======")
    print("| 1.添加联系人    |")
    print("| 2.查看所有联系人 |")
    print("| 3.查询联系人    |")
    print("| 4.修改联系人    |")
    print("| 5.删除联系人    |")
    print("| 6.退出         |")
    print("=================")

# 定义添加联系人函数
def add_contact():
    while True:
        print("\n  ---  添加联系人  ---")
        name = input("输入< 0 >返回主菜单"
                     "\n请添加新联系人昵称：\n").strip()
        if name == '0':
            print("\n正在返回主菜单\n")
            return
        elif not name:
            print("\n内容不能为空哦\n")
            continue
        else:
            tel = add_tel()
            global contact_list
            if tel is not None:
                print(f"\n====================="
                      f"\n【新联系人】"
                      f"\n[姓名]：{name}"
                      f"\n[联系方式]：{tel}"
                      f"\n=====================\n")
                contact_list.append((name,tel))
                # 保存文件
                save_contacts(contact_list)
                add_end = input("\n添加完成"
                      "\n是否继续添加（确认添加请输入随机字符，返回主菜单请输入< 0 > ）"
                      "\n  -----  >>>  ")
                if add_end == '0':
                    return
                continue
            else:
                return


# 定义查看联系人函数
def view_contact():
    print("\n  ---  查看所有联系人  ---")
    print(f"共{len(contact_list)}位联系人\n")
    if not contact_list:
        print("还没有联系人哦，正在返回主菜单")
        return
    else:
        load_contacts()
        for number,(name,tel) in enumerate(contact_list, start=1):
            print(f"{number}.[姓名]：{name} \n  [联系方式]：{tel}")
        while True:
            back = input("\n输入< 0 >返回主菜单：\n").strip()
            if back == '0':
                print("\n取消继续添加操作，正在返回主菜单")
                return
            else:
                print("\n输入错误\n")
                continue

# 定义搜索联系人函数
def search_contact():
    print("\n  ---  查询联系人  ---")
    if not contact_list:
        print("还没有联系人哦"
              "\n正在返回主菜单")
        return
    search = input("\n（输入< 0 >返回主菜单)"
                   "\n请在此处输入姓名或电话号码进行查找：").strip().lower()
    while True:
        if search == '0':
            print("\n正在返回主菜单")
            return
        elif not search:
            print("\n搜索不能为空哦")
            search = input("\n（输入< 0 >返回主菜单)"
                           "\n请在此处输入姓名或电话号码进行查找：").strip().lower()
            continue

        search_results = []
        for name,tel in contact_list:
            if search in name or search in tel:
                search_results.append((name,tel))

        if search_results:
            print("\n[以下为搜索结果]")
            for number,(name,tel) in enumerate(search_results,start=1):
                print(f"{number}.[姓名]：{name} \n  [联系方式]：{tel}")
            print("[已显示全部搜索结果]")
            search = input("\n（输入< 0 >返回主菜单)"
                           "\n请在此处输入姓名或电话号码进行查找：").strip().lower()
        else:
            print("\n该联系人不存在，请重新输入")
            search = input("\n（输入< 0 >返回主菜单)"
                           "\n请在此处输入姓名或电话号码进行查找：").strip().lower()
# 定义修改联系人函数
def edit_contact():
    print("  ---  修改联系人  ---  ")
    global contact_list
    if not contact_list:
        print("没有联系人，无法进行修改操作")
        print("正在返回主菜单\n")
        return

    while True:
        for number, (name, tel) in enumerate(contact_list, start=1):
            print(f"{number}.[姓名]：{name} \n  [联系方式]：{tel}\n")
        try:
            index = int(input("请选择需要修改的序号，如：1/2/3"
                          "\n输入< 0 >返回主菜单"
                          "\n ----- >>> ")) - 1
        except ValueError:
            print("\n请输入数字，如：1/2/3")
            continue
        if index + 1 == 0:
            print("修改操作已取消，正在返回主菜单\n")
            return
        elif index < 0 or index >= len(contact_list):
            print("\n找不到该序号的联系人，请重新输入\n")
            continue
        else:
            while True:
                print(contact_list[index])
                print("\n正在进行修改操作")
                name = input("输入< 0 >返回主菜单"
                             "\n请修改联系人昵称：\n").strip()
                if name == '0':
                    print("\n正在返回主菜单\n")
                    return
                elif not name:
                    print("\n内容不能为空哦\n")
                    continue
                else:
                    old_name,old_tel = contact_list[index]
                    tel = edit_tel(name)
                    if tel is None:
                        print("\n已取消修改，正在返回主菜单")
                        return
                    if tel == '':
                        tel = old_tel
                    if tel is not None:
                        contact_list[index] = (name,tel)
                        # 保存文件
                        save_contacts(contact_list)
                        print(f"\n====================="
                              f"\n【修改后联系人】"
                              f"\n[姓名]：{name}"
                              f"\n[联系方式]：{tel}"
                              f"\n=====================\n")
                        break
                    else:
                        return

# 定义删除联系人函数
def delete_contact():
    print("\n  ---  删除联系人  ---  ")
    if not contact_list:
        print("没有联系人，无法进行删除操作")
        print("正在返回主菜单\n")
        return
    while True:
        for number,(name,tel) in enumerate(contact_list,start=1):
            print(f"{number}.[姓名]：{name}\n  [联系方式]：{tel}\n")
        try:
            index = int(input("（返回主菜单请输入< 0 >）"
                        "\n请选择您要删除的联系人序号，如：1"
                        "\n  ----- >>>  ")) - 1
        except ValueError:
            print("\n只能输入数字哦，如：1/2/3\n")
            continue
        if index +1 == 0:
            print("\n取消删除操作"
                  "\n正在返回主菜单")
            return
        elif index < 0 or index >= len(contact_list):
            print("\n找不到该联系人的序号哦"
                  "\n请重新输入\n")
            continue
        else:
            contact_list.pop(index)
            # 文件保存
            save_contacts(contact_list)
            print("\n删除成功"
                  f"\n当前剩余{len(contact_list)}位联系人\n")
            if not contact_list:
                print("\n没有联系人可以删除了哦"
                      "\n正在返回主菜单")
                return
            continue



# 定义退出函数
def exit_menu():
    print("\n已退出通讯录系统\n")
    print(f"汇总：目前共有{len(contact_list)}位联系人")
    return 'quit'

# 定义菜单操作函数
def choice_menu():
    menu()
    choice = input("\n请输入您想要进行的操作:"
                       "（如：1/2/3）----- >>> \n").strip()
    if choice == '1':
        # 调用添加联系人函数
        add_contact()
    elif choice == '2':
        # 调用查看所有联系人函数
        view_contact()
    elif choice == '3':
        # 调用搜寻联系人函数
        search_contact()
    elif choice == '4':
        # 调用修改联系人函数
        edit_contact()
    elif choice == '5':
        # 调用删除联系人函数
        delete_contact()
    elif choice == '6':
        # 调用退出函数
        exit_menu()
        return 'quit'
    else:
        print("\n请输入正确的数字以便进行操作："
              "(如1/2/3)\n")

# 定义添加联系方式函数
def add_tel():
    while True:
        tel = input("请输入该联系人的联系方式："
                    "\n输入< 0 >返回主菜单 ").strip()
        if tel == '0':
            tel2 = input("\n*注：未添加联系方式的联系人将无法保存，请确认是否返回主菜单"
                  "\n[再次输入< 0 >确认返回主菜单，输入其他则继续添加联系方式]"
                  "\n ----- >>>  ").strip()
            if tel2 == '0':
                print("\n取消联系人操作"
                      "\n正在返回主菜单\n")
                return
            else:
                print("\n返回添加联系方式中")
                continue
        else:
            res = re.fullmatch(r'1[3-9]\d{9}',tel)
            if res == None:
                print("\n输入错误"
                        "\n联系方式必须为11位纯数字\n")
                continue
            else:
                print("\n添加成功")
                return tel

# 定义修改联系方式函数
def edit_tel(name=''):
    while True:
        tel = input("请输入该联系人的联系方式："
                    "\n输入< 0 >返回并保存 ").strip()
        if tel == '0':
            edit = input("\n*注：确认是否只修改联系人姓名，输入其他则继续修改联系方式"
                         "\n[再次输入< 0 >将保存联系人姓名并返回修改联系人界面]"
                         "\n  ----- >>>  ")
            if edit == '0':
                print("\n保存联系人姓名成功")
                return ''
            else:
                print("\n返回修改联系方式中")
                continue
        else:
            res = re.fullmatch(r'1[3-9]\d{9}',tel)
            if res is None:
                print("\n输入错误"
                        "\n联系方式必须为11位纯数字\n")
                continue
            else:
                print("\n修改成功")
                return tel


# 调用主菜单函数
while True:
    result = choice_menu()
    if result == 'quit':
        break





