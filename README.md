# aiagent

一个基于 OpenRouter + OpenAI SDK 的命令行 AI 编码助手。模型通过 function calling
自己决定要列目录、读文件、执行 Python 脚本还是写文件，所有文件操作都被限制在
`calculator/` 沙箱目录内。

## 功能

- 工具调用循环：模型反复调用工具直到给出最终回答，最多 20 轮
- 四个内置工具：`get_files_info`、`get_file_content`、`run_python_file`、`write_file`
- 越界路径直接拒绝：只允许访问工作目录内部，`../`、`/bin` 等一律报错
- `--verbose` 模式打印 token 用量、每次工具调用的参数与返回结果

## 快速开始

需要 Python ≥ 3.13 和 [uv](https://docs.astral.sh/uv/)。

```bash
uv sync
cp .env.example .env        # 填入你的 OPENROUTER_API_KEY
uv run main.py "calculator 目录里有什么？" --verbose
```

## 项目结构

| 文件 | 说明 |
| --- | --- |
| `main.py` | CLI 入口与 agent 主循环 |
| `call_function.py` | 工具分发，并注入固定的 `working_directory` |
| `prompts.py` | system prompt |
| `config.py` | 全局常量（单次读取字符上限等） |
| `functions/` | 四个工具的实现与对应的 JSON schema |
| `calculator/` | agent 的沙箱工作目录（一个示例小项目） |
| `test_*.py` | 各工具的测试脚本 |

## 已知限制

- 沙箱只做路径规范化与前缀校验，没有进程级隔离；`run_python_file` 会真实执行代码
- 没有多轮对话记忆，每次运行都是一条独立会话
- 默认模型为 `openrouter/free`，可自行替换成任意 OpenRouter 模型

## 安全说明

API key 只从环境变量读取。`.env` 已被 `.gitignore` 排除，请勿把 key 写进代码或提交历史。
