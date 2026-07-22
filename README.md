# 🔍 GitHub AI Manager Helper

> 🟢 ACTIVE — Part of the [WelshDog Toolbox](https://github.com/welshDog/HyperFocus-Zone-Portal#-everyday-toolbox) | [HyperFocus Zone](https://github.com/welshDog/HyperFocus-Zone-Portal)

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![GitHub API](https://img.shields.io/badge/GitHub%20API-REST%20v3-black)](https://docs.github.com/en/rest)
[![Security](https://img.shields.io/badge/security-secrets%20scanning-red)]()
[![Built in Wales](https://img.shields.io/badge/Built%20in-Wales%20🏴-red)](https://github.com/welshDog)

> *AI-powered GitHub security scanner, secret detector, and repo health manager — built for devs who run a lot of repos.*

---

## 🥔 Who this is for

**You, if any of these are true:**
- You maintain 10+ GitHub repos and can’t manually audit all of them for secrets or stale issues
- You’ve accidentally committed an API key or token and want a fast way to find it before anyone else does
- You want an AI-assisted overview of your GitHub org health — open issues, stale PRs, secret leaks
- You want to automate your GitHub maintenance so your ADHD brain doesn’t have to manually track it

This tool wraps GitHub’s API and security scanning tools into an AI-assisted workflow, so you can manage your whole GitHub presence from one place.

---

## ⚡ One-Command Run

```bash
# Clone and install
git clone https://github.com/welshDog/github-ai-mangaer-helper.git
cd github-ai-mangaer-helper
pip install -r requirements.txt

# Configure
cp .env.example .env
nano .env  # Add: GITHUB_TOKEN=your_personal_access_token

# Scan a specific repo for secrets
python main.py --scan-secrets --repo welshDog/HyperCode-V2.4

# Get a health report across all your repos
python main.py --health-report --org welshDog
```

---

## 🖥️ What you see when it works

```
🔍 Scanning welshDog/HyperCode-V2.4 for secrets...
✔️ No leaked secrets found in last 50 commits.

📊 Repo Health Report: welshDog (14 repos)
——————————————————————————————
✔️ HyperCode-V2.4         ACTIVE   138 open issues    healthy
⚠️  HyperfocusZone-V8.5    STALE    0 commits in 90d   archive?
❌ BROski-Bot             SECRETS  1 potential leak    review!
——————————————————————————————
Summary: 14 repos | 1 secret risk | 3 stale candidates
```

---

## 🔧 Features

- **Secret scanning** — detects API keys, tokens, credentials in commits and files
- **Repo health audit** — checks all repos for stale commits, dead issues, unreviewed PRs
- **AI assistant** — uses Claude/LLM to summarise findings and suggest actions
- **GitHub Actions integration** — run on every PR to catch secrets before merge
- **Bulk repo management** — add labels, close stale issues, archive inactive repos in bulk
- **Lifecycle labelling** — auto-suggest ACTIVE / STALE / ARCHIVE status per repo

---

## 🔗 How it connects to Hyperfocus Zone

| Connection | Detail |
|---|---|
| 🤖 HyperCode-V2.4 | Feeds repo health data into the 32-agent swarm observability layer |
| 📊 Mission Control | Repo health reports pipe into [WelshDog-Mission-Control](https://github.com/welshDog/WelshDog-Mission-Control) dashboard |
| 💜 GitHub Agent crew | Works alongside [GitHub-Hyper-Agent-BROski](https://github.com/welshDog/GitHub-Hyper-Agent-BROski) and [gh-wizard](https://github.com/welshDog/gh-wizard) |
| 🏠 Ecosystem | Part of the WelshDog Toolbox — [HyperFocus Zone Portal](https://github.com/welshDog/HyperFocus-Zone-Portal) |

---

## 🔐 Security Notes

- Store your `GITHUB_TOKEN` in `.env` only — never commit it
- Use a fine-grained PAT with minimum required scopes (`repo`, `read:org`)
- All secret scanning is local — nothing is sent to external servers

---

<div align="center">

**Part of the WelshDog Toolbox — Built with 🧠 + ❤️ in Llanelli, Wales 🏴󠁧󠁢󠁷󠁬󠁳󠁥**

*by [@welshDog](https://github.com/welshDog) — Lyndz Williams*

[🊪 Back to HyperFocus Zone Portal](https://github.com/welshDog/HyperFocus-Zone-Portal) · [💙 Sponsor](https://github.com/sponsors/welshDog) · [🛒 Shop](https://welshdog.shop)

</div>
