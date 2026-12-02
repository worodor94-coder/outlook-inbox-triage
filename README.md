# Outlook Inbox Triage

Навык для разбора входящих запросов в классическом Outlook на Windows. Он собирает краткую сводку с приоритетами, сроками и рекомендуемыми действиями. В репозитории есть описание навыка и профиль агента Codex.

## Установка в Codex

Понадобятся Codex, Git и классический Outlook с настроенным профилем. Для подключения MCP с нуля нужен Python 3.11+. Пример ниже использует [Outlook COM MCP](https://github.com/Astral0/outlook-com-mcp) и публикует только инструменты чтения.

```powershell
git clone https://github.com/worodor94-coder/outlook-inbox-triage.git
Set-Location outlook-inbox-triage
New-Item -ItemType Directory -Force "$env:USERPROFILE/.codex/skills", "$env:USERPROFILE/.codex/agents" | Out-Null
Copy-Item -Recurse ./skills/outlook-inbox-triage "$env:USERPROFILE/.codex/skills/"
Copy-Item ./agents/outlook-inbox-triage.toml "$env:USERPROFILE/.codex/agents/"
```

Если MCP ещё не зарегистрирован, установите сервер в отдельное окружение из корня клонированного репозитория. При необходимости подставьте абсолютный путь к `python.exe`.

```powershell
python -m venv .venv
$outlookPython = (Resolve-Path ./.venv/Scripts/python.exe).Path
$outlookLauncher = (Resolve-Path ./outlook_read_only.py).Path
& $outlookPython -m pip install "mcp>=1.20,<2" "outlook-com-mcp @ git+https://github.com/Astral0/outlook-com-mcp.git@ca3059a3b35abb9bdb389833e099e8d2309dcef6"
codex mcp add outlook -- $outlookPython $outlookLauncher
codex mcp get outlook
```

В новой сессии попросите использовать `$outlook-inbox-triage` или делегировать обзор агенту `outlook_inbox_triage`.

### ACP и Dots

Для ACP-клиента укажите команду `npx` и аргументы `-y @agentclientprotocol/codex-acp@2.13.0`. Нужен Node.js с npm. Если клиент не находит Codex, укажите абсолютный путь к его исполняемому файлу в переменной `CODEX_PATH`. [Документация адаптера](https://github.com/agentclientprotocol/codex-acp).

Для регулярного запуска через Dots подключите компьютер в профиле своего Dot. Попросите Dot по будням в выбранное время делегировать поручение локальному Codex, использовать этот навык и возвращать сводку в диалог с вами. Проверьте запись в разделе Scheduled. Для локального Outlook компьютер должен быть онлайн, а приложение ChatGPT должно быть открыто. [Справка Dots](https://learn.chatgpt.com/docs/dots/tasks-and-memory).

## Установка в Claude

Понадобятся Claude Code на Windows, Git и классический Outlook с настроенным профилем. Подготовьте Python-окружение и переменные `$outlookPython` и `$outlookLauncher` командами из раздела Codex до вызова `codex mcp add`. Затем выполните:

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE/.claude/skills" | Out-Null
Copy-Item -Recurse ./skills/outlook-inbox-triage "$env:USERPROFILE/.claude/skills/"
claude mcp add --transport stdio --scope user outlook -- $outlookPython $outlookLauncher
claude mcp list
```

Подставьте абсолютные пути своей установки. В новой сессии Claude Code вызовите `/outlook-inbox-triage`. TOML-профиль в `agents/` предназначен для Codex. [Навыки Claude Code](https://code.claude.com/docs/en/skills) · [MCP в Claude Code](https://code.claude.com/docs/en/mcp).
