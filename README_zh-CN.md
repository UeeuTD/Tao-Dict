# Tao-dict

一个运行在命令行中的英汉词典。

基于 [ECDICT](https://github.com/skywind3000/ECDICT) SQLite 数据库。

**Lauguage:** [English](README.md) | 简体中文

## Features

- 命令行查询英文单词
- 显示音标
- 显示词性及词性比例
- 显示中文释义
- 本地运行，不需要翻译 API
- 基于 SQLite，查询速度快

## Installation

```bash
git clone https://github.com/UeeuTD/Tao-dict.git
cd cli-dict
pip install -e .
```

## Usage
例如：
```Bash
dict profound
```
输出：
```text
profound            #查询的原词汇
/prә'faund/         #音标
形容词 100%          #词性及其该词性出现的比例
a. 极深的, 深厚的, 深刻的, 渊博的    #具体中文释义
```


## Database
本项目使用 [ECDICT](https://github.com/skywind3000/ECDICT/) 作为英汉词典数据库。

数据库文件默认应该被放置于：
```
~/.local/share/cli-dict/dict.db
```
请先准备 ECDICT SQLite 数据库。