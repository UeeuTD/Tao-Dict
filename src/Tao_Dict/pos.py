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

def parse_pos(pos):
    """将 ECDICT 的 POS 字符串转换成人类可读形式。"""
    if not pos:
        return []
    
    result = []

    parts = pos.split("/")

    for part in parts:
        code, percentage = part.split(":")
        result.append(f"{POS_MAP[code]} {percentage}%")
    return result