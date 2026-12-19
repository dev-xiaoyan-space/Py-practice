# 单词小测验
import time
word_list = [
    ("apple","苹果"),
    ("banana","香蕉"),
    ("cat","猫"),
    ("book","书"),
    ("global","全局的"),
    ("local","局部的")
]
score = 0
wrong = 0
tell = 0
def practice():
    global tell,score,wrong
    tell = 0
    score = 0
    wrong = 0
    for English,Chinese in word_list:
        while True:
            num1 = input(f"\n"
                         f"\n{English}"
                         f"\n"
                         "\n姐姐酱：有想好答案吗？"
                         "\nos：拜托一定不要让姐姐酱小看我。"
                         "\n 告诉姐姐酱答案吧！ ----->>>  ")
            tell += 1
            if num1 == Chinese:
                print("姐姐酱：（露出笑容）是的。"
                      "\n紧紧盯着姐姐酱的笑颜。")
                score += 1
                break
            else:
                print("姐姐酱：（低眸思考）嗯...不对哦。"
                      "\nos：糟糕！回答错了！盯着姐姐太入神了！"
                      )
                wrong += 1
                break
        if tell == 6:
            last_score()
            break

def last_score():
    print(f"一共答对了{score}道。")
    if score == 6:
        print("姐姐酱：")
        print("全 ")
        time.sleep(0.5),
        print("部 ")
        time.sleep(0.5),
        print("正 ")
        time.sleep(0.5),
        print("确")
        time.sleep(0.5)
        print("\n所以...你考试的时候在控制分数吗？"
              "\n我还奇怪为什么英语能考3分呢。"
              "\n姐姐的笑容收了起来。"
              "\nos：糟糕！被发现了...")
    elif 6 > score >= 4:
        print("姐姐酱：（惊讶）看来妹妹最近也有在用工学习。"
              "\n姐姐酱：是我把问题想的太复杂了。"
              "\nos：嘿嘿，狠狠地在姐姐酱面前装了一把。")
    elif 4 > score >= 1:
        print("\n姐姐酱：你的基础不差的，别担心我们一起加油。"
              "\nos：嘿嘿~目的达成~要享受和姐姐的二人辅导时光啦~")
    elif score == 0:
        print("姐姐酱：（出乎意料的平静）倒是和想象中的差不多。"
              "\nos：可恶...好像被姐姐吐槽了。"
              "\nos：有点好奇究竟考了多少分，只写了选择题，并且都是随便填的，按我的运气来说，应该不会太差")
        time.sleep(1)
        print("...吧？")
        print("妹妹：姐姐酱，我英语考了多少分呀？")
        time.sleep(1)
        print("\n姐姐酱：不用在意分数多少啦，其实我已经能看出你很努力了。"
              "\nos：虽然很感动...但是不知道分数下次考试不好控分啊...")
    if wrong >= 4:
        print("姐姐酱：（垂眸）这些题目确实有些难，如果是我也不一定能完全答对。"
              "\nos：嘿嘿，好喜欢看姐姐给我找补的样子。"
              "\nos：但是...总觉得有些丢人，呜。")


not_answer = 0
print("姐姐酱：妹妹，英语老师最近找我谈过你的成绩了。"
      "\n姐姐酱：嗯...似乎不是很理想。"
      "\n姐姐酱：可以的话...我们练习一下英语单词吧？")
answer = input("妹妹:......"
               "\n该如何回答姐姐呢？"
               "\n(注意：y为同意，n为不同意)"
               "\n输入y或者n   ----->>> ")
while True:
    if answer == 'y':
        print("姐姐酱：（展开笑颜）我会帮你的，我们一起加油。")
        practice()
        break
    elif answer == 'n':
        print("姐姐酱：（似乎有些低落）"
              "\n姐姐酱：没关系的，妹妹确实该好好休息一下了。"
              "\n妹妹:姐姐失望了！怎么会...我怎么会拒绝姐姐！"
              "\n妹妹:不该是这样的！姐姐我不想这样...")
        break
    else:
        if not_answer == 5:
            print("姐姐酱：你自己学习一会儿吧，我有事先出去了。"
                  "\nos：姐姐好像生气了...")
            break
        else:
            print("姐姐酱：...嗯？")
            not_answer += 1
            answer = input("姐姐没理解你的话，再重新说一遍吧。"
                           "\n   ----->>> ")

