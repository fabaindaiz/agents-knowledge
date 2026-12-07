---
name: prefs
description: "Use when the user asks to see or change their preferences, the language to speak, ask or write records in, in any language, states one (\"talk to me in Spanish\"), or types /prefs; also when the session start says none is stored."
release_description: "Use when the user asks to see or change their language preferences, states one (\"talk to me in Spanish\"), or types /prefs, or the session start says none is stored."
allowed-tools: Bash, AskUserQuestion
---

# Prefs

The owner's language preferences are asked once, stored, and changed with one command, so no session has to guess
them and no instruction file has to name a language (`d-5ed7e8-3e4701`, `d-5ed7e8-ddf99b`).

| Key | What | Stored |
|---|---|---|
| `conversation` | the language the agent speaks in | this machine, outside every repository |
| `questions` | the language of questions put to the owner; follows `conversation` unless set | this machine |
| `records` | the language of what is written into this repository | this repository's `.agents/carrier.toml` |

## Show

Run `python3 .agents/tools/bundle.py prefs show` (in a carrier on the thin layout, the plugin's copy) and print what
it says, as it says it.

## Change

- **The owner stated a change** ("talk to me in English", "write the records in Spanish"): run
  `bundle.py prefs set KEY VALUE` with the language's tag (`en`, `es`, `pt-BR`) or name, say in one line what was
  saved, and use it from the next sentence. A stated change needs no question.
- **The owner asked to change without saying what** (or typed `/prefs`): show them, then one question with the
  assistant's question tool, one option per key to change and *done*; then a second question with the likely
  languages for that key. Save each answer with `prefs set`.
- **The session start said none is stored:** ask once, with the next batch of questions, never mid-task: the
  conversation's language, and the records' language when this repository has no `[language]` in its carrier file.

A repository's own rule on its records' language (its root instruction file) wins over the stored preference;
say so when they differ, and do not change either.
