# AiCode Enterprise

AiCode Enterprise 是一个本地优先的 Python AI 编程助手，按 Claude Code 风格实现本地代理范式：在项目目录中运行，通过受控工具读写文件、执行命令、查看 Git 变更，并把权限决策、工具调用和会话历史保存到本地。

## 首版能力

- CLI：`aicode chat`、`aicode run`、`aicode init`、`aicode doctor`
- TUI：`aicode tui`
- 本地 Web：`aicode web`
- 桌面壳：`aicode desktop`，优先复用本地 Web UI
- Provider：Anthropic Claude API + OpenAI-compatible
- 权限：`safe`、`balanced`、`auto`
- 工具：文件读取/写入/编辑、搜索、glob、命令执行、Git 状态/diff、测试命令
- 存储：用户级与项目级配置、SQLite 会话、审计日志

## 快速开始

```bash
cd aicode
python -m unittest discover -s tests
python -m aicode doctor
python -m aicode init
python -m aicode run "总结当前项目" --mock
```

可选安装外部模型 SDK：

```bash
python -m pip install -e ".[anthropic,openai,desktop]"
```

## 配置

用户级配置默认位于 `~/.aicode/config.toml`，项目级配置位于当前项目 `.aicode/project.toml`。

Anthropic 默认模型为 `claude-opus-4-8`。OpenAI-compatible Provider 需要配置 `base_url`、`api_key` 和 `model`。
