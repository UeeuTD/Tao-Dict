# Tao-dict

A command-line dictionary for the terminal.

基于 [ECDICT](https://github.com/skywind3000/ECDICT) SQLite 数据库。

**Lauguage:** English | [简体中文]((README_zh-CN.md))

## Features

- Look up English word from command line
- Display phonetic transcriptions
- Display parts of speech and their proportion
- Display Chinese definition
- Runs locally without requiring a translation API
- Built on SQLite for fast lookup

## Installation

```bash
git clone https://github.com/UeeuTD/Tao-dict.git
cd cli-dict
pip install -e .
```

## Usage
Example：
```Bash
dict profound
```
Output：
```text
profound            #Origin word to look up
/prә'faund/         #Phonetic transcriptions
形容词 100%          #Parts of speech and their proportion
a. 极深的, 深厚的, 深刻的, 渊博的       #Chinese definition
```

## Database
Tao-Dict uses [ECDICT](https://github.com/skywind3000/ECDICT/) as its English-Chinese database.

The database file should be located at：
```
~/.local/share/cli-dict/dict.db
```
Please prepare ECDICT SQLite first.