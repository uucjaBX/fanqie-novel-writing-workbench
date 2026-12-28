# -*- coding: utf-8 -*-
"""风格校对与设定一致性检查（纯标准库，规则来自 config/prompt_rules.json）。"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def check(text, rules=None):
    rules = rules or json.load(open(os.path.join(ROOT, "config", "prompt_rules.json"), encoding="utf-8"))
    c = rules["style_constraints"]
    issues = []
    for w in c["forbidden_words"]:
        if w in text:
            issues.append("命中禁用词「%s」，建议替换为具体动作或细节" % w)
    for idx, p in enumerate([x.strip() for x in text.splitlines() if x.strip()], 1):
        if len(p) > c["max_paragraph_chars"]:
            issues.append("第 %d 段超过 %d 字，建议拆分以控制节奏" % (idx, c["max_paragraph_chars"]))
    if "我" in text and c["person"] == "第三人称":
        # 排除引号内对白后检查叙述人称
        narr = re.sub(r"[“\"][^”\"]*[”\"]", "", text)
        if "我" in narr:
            issues.append("叙述部分出现第一人称，与「第三人称」约束不一致（对白除外）")
    return issues

if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "examples", "sample_chapter.md")
    issues = check(open(path, encoding="utf-8").read())
    print("风格校对：%s" % ("通过" if not issues else "发现 %d 项提醒" % len(issues)))
    for i in issues:
        print("  ! " + i)
