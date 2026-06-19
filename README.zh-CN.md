# Hanpass

Hanpass 是基于 [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
的品牌化自托管 AI Agent 运行底座。核心能力保持 Hermes Agent 不变，用户可见的产品名、
终端命令、默认配置目录、终端皮肤和 Dashboard 标题改为 Hanpass。

## 快速启动

```bash
uv venv .venv --python 3.12
uv pip install -e ".[all,dev]"
hanpass setup
hanpass
```

常用命令：

```bash
hanpass              # 启动终端 Agent
hanpass model        # 配置模型供应商和模型
hanpass setup        # 运行首次配置向导
hanpass gateway      # 启动消息网关
hanpass dashboard    # 启动本地 Web Dashboard
hanpass doctor       # 检查本地环境
hanpass update       # 从 Hanpass Git 仓库更新
```

## 配置约定

- 默认本地目录：Linux/macOS 为 `~/.hanpass`，Windows 为 `%LOCALAPPDATA%\hanpass`
- 优先使用环境变量：`HANPASS_*`
- 兼容旧变量：`HERMES_*`
- Dashboard 新 header：`X-Hanpass-Session-Token`
- 兼容旧 header：`X-Hermes-Session-Token`

客户现场部署时不要把真实 API Key、OAuth token、客户配置提交进 Git。公开仓库只保留
`.env.example`、`cli-config.yaml.example` 和部署说明，真实配置在现场通过环境变量或本地
配置文件注入。

## 授权说明

Hanpass 派生自 MIT License 的 Hermes Agent。详见 [LICENSE](LICENSE)、
[NOTICE](NOTICE) 和 [UPSTREAM.md](UPSTREAM.md)。
