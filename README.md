<div align="center">

# 🚀 PyHost

### Deploy. Monitor. Manage. All from a Telegram chat.

**A production-grade Telegram bot that turns any chat into a full Python-app hosting panel — powered by isolated Docker containers.**

[![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![python-telegram-bot](https://img.shields.io/badge/python--telegram--bot-22.7-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://python-telegram-bot.org)
[![Docker](https://img.shields.io/badge/Docker-Isolated%20Containers-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![MongoDB](https://img.shields.io/badge/MongoDB-Motor%20Async-47A248?style=for-the-badge&logo=mongodb&logoColor=white)](https://www.mongodb.com)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](#-license)

---

</div>

## 📖 What is PyHost?

PyHost is a **self-hosted PaaS (Platform-as-a-Service)** that lives entirely inside Telegram. Send it a ZIP, a `.py` file, or a GitHub link — public or private — and within seconds it's running in its own sandboxed Docker container, with live monitoring, crash reporting, encrypted env vars, and a full control panel, all controlled with taps on inline buttons.

No SSH. No dashboard to log into. No servers to babysit. Just chat.

<br>

## ✨ Features

<table>
<tr><td width="50%" valign="top">

### 🆕 Deploy Anywhere
- 📦 Upload a **ZIP**
- 🐍 Upload a single **`.py`** file
- 🌐 Clone a **public GitHub repo**
- 🔒 Clone a **private repo** via PAT — token used once, then permanently wiped

### 🐳 True Isolation
- One dedicated Docker container per project
- `python:3.10` → `3.13-slim` images
- Hard RAM & CPU caps per plan
- No privileges, no dropped capabilities, no host access

### 🛡️ Security First
- **7-step scanner** before every deploy
- Blocks `eval`, `exec`, `os.system`, reverse shells, fork bombs & more
- Hard-fails on `subprocess.*`, `ctypes`, raw sockets
- Run-command injection guard (`;`, `|`, `&&`, `` ` ``, …)

</td><td width="50%" valign="top">

### 📊 Live Ops
- Real-time **RAM / CPU / uptime** dashboard
- 7-day **analytics** with peak-day & crash stats
- 🚨 **Auto crash reports** — traceback + smart fix hint, sent instantly
- Auto-restart with exponential backoff & attempt caps

### 🔐 Secrets & Files
- ENV manager — manual entry or `.env` upload
- **AES-256 (Fernet)** encryption at rest for every value
- File manager — browse & download any project file
- One-tap **ZIP backup & restore**

### ⚙️ Automation & Growth
- ⏰ Daily **scheduler** — auto-restart, log clear, stats digest
- 🌐 **Webhook/public URL** hosting (Premium) via auto-generated Nginx config
- 🛡️ Full **admin panel** — broadcasts, bans, upgrades, container ops
- 🔒 Force-join gate + Redis-backed rate limiting

</td></tr>
</table>

<br>

## 🖥️ What it looks like

```
🚀 𝐏𝐲𝐇𝐨𝐬𝐭 — 𝐂𝐥𝐨𝐮𝐝 𝐏𝐚𝐧𝐞𝐥

👋 Welcome back! Your dashboard is ready.

👤 Plan — Free
📦 Projects — 1 / 3 used
⚡ RAM / App — 256 MB
🛡️ Crash Log — Auto-notify ✅

 [ 🆕 New Project ]   [ 📂 My Projects ]
 [ 📊 Dashboard   ]   [ ❓ Help         ]
```

<br>

## 🏗️ Architecture

```
┌──────────────┐      ┌──────────────────┐      ┌────────────────────┐
│   Telegram    │◄────►│   PyHost Bot      │◄────►│   Docker Engine     │
│   (chat UI)   │      │  (PTB + asyncio)  │      │ (sibling containers)│
└──────────────┘      └─────────┬────────┘      └────────────────────┘
                                  │
                    ┌─────────────┼─────────────┐
                    ▼             ▼             ▼
              ┌──────────┐  ┌───────────┐  ┌──────────┐
              │ MongoDB  │  │  Redis     │  │  Nginx    │
              │ (Motor)  │  │ (rate-lim) │  │ (webhooks)│
              └──────────┘  └───────────┘  └──────────┘
```

Every user project = **one isolated container**, resource-capped and labelled, managed as a Docker *sibling* via the mounted host socket.

<br>

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Bot Framework | `python-telegram-bot` 22.7 (async) |
| Containers | Docker SDK for Python |
| Database | MongoDB via `motor` (async) |
| Cache / Rate-limit | Redis-compatible store |
| Encryption | `cryptography` (Fernet / AES-256) |
| Scheduling | `APScheduler` |
| Git Ops | `GitPython` |
| Templating | `Jinja2` (Nginx configs) |
| System Metrics | `psutil` |

<br>

## ⚡ Quick Start

```bash
git clone <your-fork-url> pyhost && cd pyhost

cp .env.example .env
# fill in BOT_TOKEN, ADMIN_IDS, FORCE_JOIN_CHANNEL, MONGO_URI, ENCRYPTION_KEY

# generate a Fernet encryption key:
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

# run with Docker (recommended):
docker compose up --build -d
docker compose logs -f bot
```

**Without Docker:**

```bash
pip install -r requirements.txt
python main.py
```

> ⚠️ PyHost needs access to the **host Docker socket** to spin up sibling containers per project. `docker-compose.yml` mounts `/var/run/docker.sock` automatically.

<br>

### 🔑 Required Environment Variables

| Variable | Description |
|---|---|
| `BOT_TOKEN` | Your Telegram bot token from [@BotFather](https://t.me/BotFather) |
| `ADMIN_IDS` | Comma-separated Telegram user IDs with admin access |
| `FORCE_JOIN_CHANNEL` | Channel username users must join to use the bot |
| `MONGO_URI` / `MONGO_DB_NAME` | MongoDB connection string & database name |
| `ENCRYPTION_KEY` | Fernet key used to encrypt stored ENV variables |
| `PUBLIC_DOMAIN` *(optional)* | Base domain for Premium webhook hosting |

<br>

## 📁 Project Layout

```
PyHost/
├── main.py                  # Bot entrypoint & handler registration
├── config.py                 # Central configuration & constants
├── core/                     # Business logic
│   ├── docker_manager.py     #  → container lifecycle
│   ├── process_manager.py    #  → start/stop/restart orchestration
│   ├── security.py           #  → 7-step deploy scanner
│   ├── deployer.py           #  → ZIP/GitHub → running container
│   ├── monitor.py            #  → resource polling & alerts
│   ├── crypto.py             #  → Fernet encryption helpers
│   └── ...
├── handlers/                  # Telegram command / callback handlers
│   ├── new_project.py, admin.py, backup.py, scheduler.py, ...
├── database/                  # Mongo models + connection + in-memory cache
├── utils/                     # Keyboards, message templates, fonts, helpers
│   ├── messages.py            #  → all user-facing text templates
│   ├── fonts.py                #  → bold Unicode text styling
│   └── keyboards.py            #  → inline keyboard builders
├── templates/                  # Jinja2 templates (Nginx site configs)
├── user_data/                   # Per-user projects, backups, logs (runtime)
├── Dockerfile
└── docker-compose.yml
```

<br>

## 🛡️ Security Model

- Every uploaded project passes a **7-stage scan** — file-type allow-list, malware signatures, dangerous-call detection, run-command injection checks, secret-leak detection, and structural validation — *before* it ever touches a container.
- Containers run **without privileges**, with **all Linux capabilities dropped**, and hard RAM/CPU limits enforced by Docker itself.
- ENV secrets are **never stored in plaintext** — every value is Fernet/AES-256 encrypted at rest and only decrypted transiently when injected into a container.
- Private GitHub tokens are used exactly **once** for the clone, then wiped from memory and disk — never persisted.

<br>

## 💎 Plans

| | Free | Premium |
|---|:---:|:---:|
| Projects | 1 | 5 |
| RAM / App | 256 MB | 512 MB |
| CPU / App | 0.5 | 1.0 |
| Public Webhook URL | ❌ | ✅ |
| Priority Support | ❌ | ✅ |

<br>

## 🤝 Contributing

Issues and PRs are welcome. Please keep new modules **async, type-hinted, and documented** to match the existing codebase style.

## 📄 License

Released under the **MIT License** — adapt, fork, and deploy freely.

<div align="center">

---

Made for people who'd rather deploy from their phone than from a terminal. 📱🐍

</div>
