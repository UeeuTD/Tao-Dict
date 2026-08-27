import sys
from Tao_Dict.database import lookup_word
from Tao_Dict.pos import parse_pos

def main():
    if len(sys.argv) < 2:
        print("请提供一个单词作为参数。")
        return

    word = sys.argv[1]

    result = lookup_word(word)
    if result:
        print(result[0])  # 单词
        if result[1]:
            print(f"/{result[1]}/")  # 音标
        if result[2]:
            for pos in parse_pos(result[2]):
                print(pos)  # 词性及其百分比
        if result[3]:
            print(result[3])  # 翻译
    else:
        print(f"未找到单词: {word}")

if __name__ == "__main__":
    main()