# natural-chinese-communication

让 AI 助手在工作场景里读懂中文用户的言外之意，先给判断和建议，用自然的中文或英文写作，并且不编造文献和事实。
尤其适用于GPT
适用：对话回复、进度汇报、方案建议、邮件、文档、论文、申报书、审稿回复。
不适用：口播稿、自媒体文案等创作文本，以及纯代码任务。

## 安装

把整个目录放到你的 Agent 能读取的 Skills 目录，例如：

- Codex CLI：`~/.agents/skills/` 或项目内 `.agents/skills/`
- 其他支持 SKILL.md 的工具：按其文档放置

使用时在提示里写 `$natural-chinese-communication`，或让工具按描述自动选用。

## 目录

```text
SKILL.md                      主规则
references/
  pragmatics-zh.md            中文言外之意
  ai-patterns-zh.md           中文 AI 腔模式
  ai-patterns-en.md           英文 AI 腔模式
  stance-and-hedging.md       判断稳定与学术限定语
  scenarios.md                分场景写法（含申报书、审稿回复）
  factual-integrity.md        事实与文献核实流程
  examples.md                 改写对照
scripts/
  verify_refs.py              参考文献批量核对（Crossref + arXiv）
agents/openai.yaml            界面显示信息
```

## 文献核对脚本

只需要 Python 3，不需要安装依赖，也不需要 API 密钥。

```bash
python3 scripts/verify_refs.py refs.txt     # 每行一条参考文献
python3 scripts/verify_refs.py refs.json    # [{"title","authors","year","doi"}]
```

输出 FOUND、MISMATCH、NOT_FOUND 或 ERROR，并附匹配到的记录。中文文献大多不在 Crossref 中，查不到时请用知网、万方等中文库核对。

## 接入你自己的检索工具

Skill 会优先使用环境里已配置的学术检索工具。如果你有需要密钥的学术数据库服务（例如某个学术检索 MCP），在自己的 AGENTS.md 或全局配置里写明“检索文献优先用某某工具”，不要把密钥写进本 Skill。

## 依据

- 中文 AI 腔模式改编自 holygeek00/humanizer-zh-cn（MIT），其上游为 blader/humanizer（MIT）与 Wikipedia “Signs of AI writing”。
- 防御性写作的自查问题参考 Adkid-Zephyr/anti-defensive-writing-Skill（MIT）。
- 文献编造的数据见 references/factual-integrity.md 中的引用。
