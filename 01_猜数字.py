# 猜数字
import random
big = ["人家怎么可能考这么低嘛！", "真的是...有点太小看我了吧...", "可恶，被看扁了。"]
small = ["哎呀，比你说的低一点点啦...", "啊...倒没有这么高啦...", "如果我的真实分数没有这么高，姐姐会对我失望吗..."]
print("姐姐酱~期末成绩出来啦！满分100分哦~猜猜我考了多少分吧~")
game_running = True
while True:
    random_number = random.randint(0, 100)
    count = 0
    while True:
        score = int(input("在这里写下分数哦--->>> "))
        count += 1
        if score < 0:
            print("姐姐酱是笨蛋吗！怎么可能考出这样的分数！（气哭）")
        elif score > 100:
            print("都超过满分了呢...姐姐是在开玩笑吗？是认为我根本不可能获得好成绩吗...\n我就知道...我没有办法达到你的期待...")
        if score < random_number:
            print(random.choice(big))
        elif 100 >= score > random_number:
            print(random.choice(small))
        elif score == random_number:
            print(f"姐姐你猜对啦！是{random_number}分，居然猜了{count}次嘛? 好厉害~~~ QwQ ")
            if 0 <= random_number <= 59:
                print("姐姐酱...抱歉让你失望了TvT...总之，我会下次努力的。")
                print("（抱着摸摸头后，妹妹的精神明显恢复了，恢复了兴致勃勃的样子。）")
            elif 60 <= random_number <= 79:
                print("成绩勉强合格吧！下次我会加油的，这可不是我真正的实力，哼哼。")
            elif 80 <= random_number <= 94:
                print("好耶~这次考的确实不错！我是天才少女~~~")
            else:
                print("嘿嘿~多亏了姐姐的指导哦~")
            again = input("不过，姐姐酱~ 还要再猜猜别的科目嘛？❤️\n你说yes我们就继续哦~\n不想猜的话也可以啦~姐姐酱的想法最重要！\n--->>> ")
            if again not in ('yes','Yes','y','YES','yes!','yes~'):
                print("那我们就学习一会儿吧~~~我会永远陪着姐姐酱哒~")
                game_running = False
            break
    if game_running == False:
        break








