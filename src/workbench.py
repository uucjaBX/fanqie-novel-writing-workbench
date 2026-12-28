# -*- coding: utf-8 -*-
"""番茄小说写作工作台：设定库 / 人物状态 / 章节状态回流与一致性检查。"""
import argparse
import json


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def cmd_list(data):
    print("作品：%s | 题材：%s" % (data["title"], data["genre"]))
    print("人物（%d）：" % len(data["characters"]))
    for c in data["characters"]:
        print("  - %s [%s] 位置=%s 状态=%s" % (c["name"], c["role"], c["location"], c["status"]))
    print("章节（%d）：" % len(data["chapters"]))
    for ch in data["chapters"]:
        print("  第%02d章 %s：%s" % (ch["no"], ch["title"], ch["summary"]))
    print("待回收伏笔（%d）：" % sum(1 for f in data["foreshadows"] if f["status"] == "待回收"))
    for f in data["foreshadows"]:
        print("  - %s %s（埋于第%d章，%s）" % (f["id"], f["desc"], f["planted_at"], f["status"]))


def cmd_chapter(data, no, title, summary, resolve=None):
    data["chapters"] = [c for c in data["chapters"] if c["no"] != no]
    data["chapters"].append({"no": no, "title": title, "summary": summary})
    data["chapters"].sort(key=lambda c: c["no"])
    if resolve:
        for f in data["foreshadows"]:
            if f["id"] == resolve:
                f["status"] = "已回收"
                f["resolved_at"] = no
    return data


def cmd_check(data):
    issues = []
    nos = [c["no"] for c in data["chapters"]]
    if nos != list(range(1, max(nos, default=0) + 1)):
        issues.append("章节编号不连续，请核对是否有缺章")
    latest = max(nos, default=0)
    for f in data["foreshadows"]:
        if f["status"] == "待回收" and latest - f["planted_at"] >= 3:
            issues.append("伏笔 %s（%s）埋设已超过 3 章未回收" % (f["id"], f["desc"]))
    names = {c["name"] for c in data["characters"]}
    if len(names) != len(data["characters"]):
        issues.append("人物档案存在重名，请核对身份区分")
    print("一致性检查：%s" % ("通过，无待处理提醒" if not issues else "发现 %d 项提醒" % len(issues)))
    for i in issues:
        print("  ! " + i)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="番茄小说写作工作台状态回流 CLI")
    ap.add_argument("--project", required=True)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    sub.add_parser("check")
    c = sub.add_parser("chapter")
    c.add_argument("--no", type=int, required=True)
    c.add_argument("--title", required=True)
    c.add_argument("--summary", required=True)
    c.add_argument("--resolve", help="本章回收的伏笔 ID")
    a = ap.parse_args()
    d = load(a.project)
    if a.cmd == "list":
        cmd_list(d)
    elif a.cmd == "check":
        cmd_check(d)
    elif a.cmd == "chapter":
        cmd_chapter(d, a.no, a.title, a.summary, a.resolve)
        save(a.project, d)
        print("已写入第%02d章并更新状态回流" % a.no)
