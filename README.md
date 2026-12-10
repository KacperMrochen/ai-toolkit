# ai-toolkit

Skills for AI chatbots and agents (Claude, ChatGPT, Gemini CLI and others).

## What's inside

```
skills/
  README.md         list of all skills
  <skill>/          the skill: SKILL.md, scripts, references
  <skill>.zip       the same skill, ready to upload
```

See [skills/README.md](skills/README.md) for the list.

## Install

| Where you use it | How |
|---|---|
| **Claude** (web, desktop, phone) | Download `<skill>.zip` → **Customize → Skills → + → Upload a skill**. Turn on code execution in **Settings → Capabilities**. |
| **ChatGPT** (Business, Enterprise, Edu) | Download `<skill>.zip` → **Skills → Add → Upload from your computer**. |
| **Claude Code** | Copy `skills/<skill>/` to `~/.claude/skills/` |
| **Gemini CLI** | Copy `skills/<skill>/` to `~/.gemini/skills/` |
| **Other agents** | Copy `skills/<skill>/` to the agent's skills folder (often `~/.agents/skills/`) |

To copy a folder, clone the repo first: `git clone https://github.com/KacperMrochen/ai-toolkit`

A skill can run scripts. Read it before you install it.
