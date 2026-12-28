# 番茄小说写作工作台

面向网文连载的长期更新与长篇一致性管理需求，基于大模型搭建写作工作台，串联「题材与设定库—人物与卷纲规划—章节起草—风格校对—局部修文—状态回流」整本生产工作流，辅助稳定更新节奏、人物与伏笔连续性及表达风格统一，保留人工最终修改权。

## 整本生产工作流

```
题材设定库 → 人物档案 → 卷纲与章节规划 → 章节起草
                 ↑                          ↓
              状态回流 ← 局部修文 ← 风格校对 / 一致性检查
```

- **设定库**：世界观、金手指、势力与规则，作为所有章节的约束基线。
- **人物档案**：身份、性格、关系网、当前状态，防止长篇写作中的设定漂移。
- **卷纲规划**：按卷拆分目标、冲突与关键伏笔，保证连载节奏。
- **风格校对与状态回流**：每章完成后回写人物位置、道具归属与伏笔状态，供下一章承接。

## 快速运行（离线状态管理示例）

仓库提供纯标准库的状态回流 CLI，用于维护设定、人物与章节状态：

```bash
python src/workbench.py --project examples/sample_project.json list
python src/workbench.py --project examples/sample_project.json chapter 12 --title "夜谈" --summary "确认伏笔已回收"
python src/workbench.py --project examples/sample_project.json check
```

`check` 会输出待回收伏笔、章节衔接与一致性提醒。

## 目录结构

```
.
├── src/
│   └── workbench.py          # 设定库 / 人物状态 / 章节状态回流与一致性检查
├── templates/
│   ├── world.md              # 世界观设定模板
│   ├── character.md          # 人物档案模板
│   └── chapter.md            # 章节规划与起草模板
├── examples/
│   └── sample_project.json   # 脱敏样例项目
└── README.md
```

## 人工把关原则

工作台负责设定约束、节奏提醒与一致性校验，最终情节取舍、人物对白与定稿修改由作者决定；生成—检查—修订闭环中每一步都保留人工修订入口。
