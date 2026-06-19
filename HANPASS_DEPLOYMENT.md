# Hanpass 本地与远端部署操作手册

本文用于 Hanpass 的本地调试、GitHub 远端发布、客户现场部署和后续更新。Hanpass 是基于 Hermes Agent 的品牌化开源 fork，终端入口统一使用 `hanpass`。

## 1. 当前仓库信息

- GitHub 仓库：`https://github.com/lp7743951-star/taiqing-diguanyingxiao.git`
- 当前功能分支：`codex/hanpass-hermes-fork`
- 合并后主分支：`main`
- 本地工作目录示例：`F:\360MoveData\Users\Administrator\Documents\hanpass-hermes-fork`
- 默认用户数据目录：
  - Windows：`%LOCALAPPDATA%\hanpass`
  - Linux/macOS：`~/.hanpass`
- 主命令：
  - `hanpass`
  - `hanpass setup`
  - `hanpass model`
  - `hanpass doctor`
  - `hanpass gateway`
  - `hanpass dashboard`

## 2. 环境要求

必须安装：

- Git
- Python 3.11、3.12 或 3.13，推荐 3.12
- uv
- Node.js 20 或以上，推荐 22 或以上

可选安装：

- GitHub CLI：`gh`，用于创建 PR、查看 CI、管理远端仓库
- Docker，用于容器化部署

Windows 检查命令：

```powershell
git --version
python --version
uv --version
node --version
npm --version
gh --version
```

Linux/macOS 检查命令：

```bash
git --version
python3 --version
uv --version
node --version
npm --version
gh --version
```

## 3. 本地开发/调试流程

进入本地项目目录：

```powershell
cd "F:\360MoveData\Users\Administrator\Documents\hanpass-hermes-fork"
```

如果是第一次安装，创建虚拟环境并安装依赖：

```powershell
uv venv .venv --python 3.12
uv pip install -e ".[all,dev]"
```

验证命令入口：

```powershell
.\.venv\Scripts\hanpass.exe --help
.\.venv\Scripts\hanpass.exe doctor
.\.venv\Scripts\hanpass.exe config
.\.venv\Scripts\hanpass.exe model --help
.\.venv\Scripts\hanpass.exe gateway --help
```

本地直接启动：

```powershell
.\.venv\Scripts\hanpass.exe
```

启动 TUI：

```powershell
.\.venv\Scripts\hanpass.exe --tui
```

开发模式启动 TUI：

```powershell
.\.venv\Scripts\hanpass.exe --tui --dev
```

启动 Dashboard：

```powershell
.\.venv\Scripts\hanpass.exe dashboard
```

查看帮助：

```powershell
.\.venv\Scripts\hanpass.exe <command> --help
```

## 4. 模型与密钥配置

交互式配置：

```powershell
.\.venv\Scripts\hanpass.exe setup
.\.venv\Scripts\hanpass.exe model
```

推荐使用 Hanpass 环境变量：

```powershell
$env:HANPASS_HOME="$env:LOCALAPPDATA\hanpass"
$env:OPENROUTER_API_KEY="你的 OpenRouter key"
$env:ANTHROPIC_API_KEY="你的 Anthropic key"
$env:OPENAI_API_KEY="你的 OpenAI key"
```

也可以写入：

```text
%LOCALAPPDATA%\hanpass\.env
```

示例：

```dotenv
OPENROUTER_API_KEY=sk-or-xxx
ANTHROPIC_API_KEY=sk-ant-xxx
OPENAI_API_KEY=sk-xxx
HANPASS_INFERENCE_MODEL=anthropic/claude-opus-4.6
```

配置文件位置：

```text
%LOCALAPPDATA%\hanpass\config.yaml
```

Hanpass 优先读取 `HANPASS_*`。旧的 `HERMES_*` 变量仍兼容，但新部署建议全部使用 `HANPASS_*`。

## 5. 远端 GitHub 发布流程

### 5.1 推送当前分支

```powershell
cd "F:\360MoveData\Users\Administrator\Documents\hanpass-hermes-fork"
git status -sb
git push origin codex/hanpass-hermes-fork
```

### 5.2 创建或查看 PR

网页方式：

```text
https://github.com/lp7743951-star/taiqing-diguanyingxiao/pull/new/codex/hanpass-hermes-fork
```

GitHub CLI 方式：

```powershell
gh auth login --web
gh pr create --draft --base main --head codex/hanpass-hermes-fork --title "[codex] Hanpass branded Hermes fork"
```

### 5.3 合并 PR

1. 打开 PR 页面。
2. 等 `Hanpass Smoke` 检查通过。
3. 如果是 Draft，点击 `Ready for review`。
4. 点击 `Merge pull request`。
5. 合并后，客户部署默认使用 `main` 分支。

## 6. 客户现场部署流程

### 6.1 Windows 现场部署

进入客户服务器或客户电脑，克隆仓库：

```powershell
git clone https://github.com/lp7743951-star/taiqing-diguanyingxiao.git
cd taiqing-diguanyingxiao
```

如果 PR 尚未合并，切到功能分支：

```powershell
git checkout codex/hanpass-hermes-fork
```

如果 PR 已经合并到 `main`，不需要 checkout。

安装：

```powershell
uv venv .venv --python 3.12
uv pip install -e ".[all,dev]"
```

初始化：

```powershell
.\.venv\Scripts\hanpass.exe setup
.\.venv\Scripts\hanpass.exe model
.\.venv\Scripts\hanpass.exe doctor
```

启动：

```powershell
.\.venv\Scripts\hanpass.exe
```

Dashboard：

```powershell
.\.venv\Scripts\hanpass.exe dashboard
```

Gateway：

```powershell
.\.venv\Scripts\hanpass.exe gateway setup
.\.venv\Scripts\hanpass.exe gateway run
```

### 6.2 Linux 现场部署

克隆：

```bash
git clone https://github.com/lp7743951-star/taiqing-diguanyingxiao.git
cd taiqing-diguanyingxiao
```

如果 PR 尚未合并：

```bash
git checkout codex/hanpass-hermes-fork
```

安装：

```bash
uv venv .venv --python 3.12
uv pip install -e ".[all,dev]"
```

初始化：

```bash
.venv/bin/hanpass setup
.venv/bin/hanpass model
.venv/bin/hanpass doctor
```

启动：

```bash
.venv/bin/hanpass
```

Dashboard：

```bash
.venv/bin/hanpass dashboard --host 0.0.0.0 --port 9119
```

Gateway：

```bash
.venv/bin/hanpass gateway setup
.venv/bin/hanpass gateway run
```

## 7. 一键验证清单

Windows：

```powershell
.\.venv\Scripts\hanpass.exe --help
.\.venv\Scripts\hanpass.exe doctor
.\.venv\Scripts\hanpass.exe config
.\.venv\Scripts\hanpass.exe model --help
.\.venv\Scripts\hanpass.exe gateway --help
```

Linux/macOS：

```bash
.venv/bin/hanpass --help
.venv/bin/hanpass doctor
.venv/bin/hanpass config
.venv/bin/hanpass model --help
.venv/bin/hanpass gateway --help
```

如果 `doctor` 提示 `.env` 缺失或 API key 未配置，这是正常初始化提醒，执行：

```bash
hanpass setup
hanpass model
```

## 8. 更新流程

### 8.1 客户机器更新

进入项目目录：

```powershell
cd path\to\taiqing-diguanyingxiao
git pull
uv pip install -e ".[all,dev]"
.\.venv\Scripts\hanpass.exe doctor
```

Linux：

```bash
cd /path/to/taiqing-diguanyingxiao
git pull
uv pip install -e ".[all,dev]"
.venv/bin/hanpass doctor
```

### 8.2 本地继续开发后发布

```powershell
git status -sb
git add <changed-files>
git commit -m "your change message"
git push
```

## 9. 常见问题

### 9.1 `hanpass` 命令找不到

Windows 使用虚拟环境内命令：

```powershell
.\.venv\Scripts\hanpass.exe
```

Linux/macOS：

```bash
.venv/bin/hanpass
```

或者激活虚拟环境：

```powershell
.\.venv\Scripts\Activate.ps1
hanpass --help
```

### 9.2 GitHub Actions 有旧红叉

旧红叉来自曾经导入的 Hermes 上游 workflow。当前 Hanpass 分支已经替换为轻量 `Hanpass Smoke`。看 PR 最新 commit 的检查结果即可。

### 9.3 `gh auth login` 授权失败

这是 GitHub CLI 与 GitHub API 的网络回调问题，不影响 `git push`。如果代码已经推上去，可以直接用网页创建 PR：

```text
https://github.com/lp7743951-star/taiqing-diguanyingxiao/pull/new/codex/hanpass-hermes-fork
```

### 9.4 `doctor` 显示没有 API key

正常。执行：

```powershell
.\.venv\Scripts\hanpass.exe setup
.\.venv\Scripts\hanpass.exe model
```

### 9.5 客户现场不能联网

推荐提前在可联网机器完成：

```powershell
uv venv .venv --python 3.12
uv pip install -e ".[all,dev]"
```

然后将整个项目目录和 `.venv` 一起打包带到现场。注意不要把自己的 `.env`、API key 或客户私密配置混入交付包。

## 10. 交付注意事项

- 不提交 `.env`、API key、OAuth token、客户配置。
- 客户独立配置自己的 `%LOCALAPPDATA%\hanpass\.env` 或 `~/.hanpass/.env`。
- 新部署统一使用 `HANPASS_*` 环境变量。
- 旧 `HERMES_*` 只作为兼容层保留。
- 上游 Hermes / Nous Research 只在 `LICENSE`、`NOTICE`、`UPSTREAM.md` 和兼容说明里保留归属。
- 如果要做生产常驻服务，优先在目标系统上使用 systemd、Windows 服务管理器或进程守护工具托管 `hanpass gateway run` / `hanpass dashboard`。
