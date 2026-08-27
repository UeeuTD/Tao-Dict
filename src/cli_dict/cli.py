import sys
from cli_dict.database import lookup_word
from cli_dict.pos import parse_pos

def main():
    word = sys.argv[1]

    result = lookup_word(word)
    if result:
        print(result[0])  # 单词
        print(f"/{result[1]}/")  # 音标

        for pos in parse_pos(result[2]):
            print(pos)  # 词性及其百分比

        print(result[3])  # 翻译
    else:
        print(f"未找到单词: {word}")

if __name__ == "__main__":
    main()