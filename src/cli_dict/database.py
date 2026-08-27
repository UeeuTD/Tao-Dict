from pathlib import Path
import sqlite3

DATA_DIR = Path.home() / ".local" / "share" / "cli-dict"
DATABASE_PATH = DATA_DIR / "dict.db"

def lookup_word(word):
    """从 ECDICT 数据库中查询单词。"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT word, phonetic, pos, translation 
        FROM stardict 
        WHERE word = ?
    """, (word,))

    result = cursor.fetchone()

    conn.close()
    return result