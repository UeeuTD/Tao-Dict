#!/usr/bin/env python3

import sys
import sqlite3

POS_MAP = {
    "a": "冠词",
    "c": "连词",
    "d": "限定词",
    "i": "感叹词",
    "j": "形容词",
    "m": "数词",
    "n": "名词",
    "p": "介词",
    "r": "副词",
    "t": "不定式标记",
    "u": "助动词",
    "v": "动词",
}

word = sys.argv[1]

conn = sqlite3.connect('dict.db')
cursor = conn.cursor()

cursor.execute("""
    SELECT word, phonetic, pos, translation
    FROM stardict
    WHERE word=?
""", (word,))

result = cursor.fetchone()

if result:
    print(result[0])
    print("/", result[1], "/")

    parts = result[2].split("/")
    for part in parts:
        code, percentage = part.split(":")
        print(POS_MAP[code], percentage + "%")

    print("释义：", result[3])
else:
    print("未找到该单词。")

conn.close()