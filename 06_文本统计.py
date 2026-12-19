# 文本统计

# 此处为文本行数、单词与字符数量统计
text = """
Python is interesting.
Python is fun.
I love python.
I will learned python everytime.
""".strip()

lines = text.splitlines()
all_words = text.split()

print("文本行数：共%s行" % len(lines))
print("文本单词数：共%s个单词" % len(all_words))
print("文本字符数（含换行和空格符）：共%s个字符" % len(text))
print("文本字符数（不含换行和空格符）：共%s个字符" % len(text.replace(" ","").replace("\n","")))

# 此处为单词重复数量组合统计并排序
word_dict = {}
words = text.lower().split()

for word in words:
    clean_words = word.strip(" ,.?:!'")
    if clean_words in word_dict:
        word_dict[clean_words] += 1
    else:
        word_dict[clean_words] = 1

sorted_words = sorted(
    word_dict.items(),
    key=lambda x:x[1],
    reverse = True
)
for word,count in sorted_words:
    print(f"{word}:{count}")
# print(sorted_words)


