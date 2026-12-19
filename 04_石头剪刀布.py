# 石头剪刀布
import random
import time
game = ["石头","剪刀","布"]
start_count = 0
win_count = 0
lose_count = 0
tie_count = 0
false_game = 0

while True:
    start_count += 1
    print("石头剪刀布！")
    time.sleep(0.5)
    print("游戏开始！")
    time.sleep(1)
    player = input("---->>>   ").strip()
    if player not in game:
        print(f"你出了{player}，电脑未能理解该行为")
        time.sleep(0.5)
        false_game += 1
        print("判定为无效输出")
        continue
    else:

        computer = random.choice(game)
        print(f"玩家出的是  {player}  !")
        time.sleep(1.5)
        print(f"电脑出的是  {computer}  !")

    if computer == player:
        print("恭喜！旗鼓相当！")
        time.sleep(0.5)
        print("😊")
        tie_count += 1
    elif (player == "石头" and computer == "剪刀") or \
            (player == "剪刀" and computer == "布") or \
            (player == "布" and computer == "石头"):
        win_count += 1
        print("恭喜！玩家胜利！")
        time.sleep(0.5)
        print("👍")
    else:
        lose_count += 1
        print("恭喜！电脑胜利！")
        time.sleep(0.5)
        print("👍")

    time.sleep(0.5)
    print("游戏结束，是否不服？")
    time.sleep(0.5)
    again = input("输入y再战---->>>   ").strip().lower()
    if again != 'y':
        if false_game < 1:
            print(f"游戏结束，你一共进行了{start_count}场游戏，其中，赢局{win_count}次，平局{tie_count}次，输局{lose_count}次")
        else:
            print(f"游戏结束，你一共进行了{start_count}场游戏，其中，赢局{win_count}次，平局{tie_count}次，输局{lose_count}次，"
                  f"无效对局{false_game}次")
        break