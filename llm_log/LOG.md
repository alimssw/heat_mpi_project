# LLM interaction log

Project: Parallel 2D Heat Diffusion with MPI over Tailscale. Team: Ali, Yves, Rael.

## How we used LLMs

We worked with one main conversation on claude.ai, opened from Ali's account and shared by the three of us.
We chose one shared conversation instead of three separate ones so that the assistant kept the full context
of the project (cluster state, code, results) and we did not have to explain it again each time. The prompts
in that conversation therefore come from all three team members. A second, shorter conversation on the same
account produced the written solutions to the background notes.

Claude Code was also run three times from Ali's Windows host as a read-only reviewer of the repository on
heat-ali, during the first two days of the project (21 and 22 November). It changed no file. Its reports were pasted into the main conversation
and appear there in full.

## Files

Complete prompts and responses, one file per conversation and day, in `chats/`:

| File | Conversation | Prompts | Responses |
|---|---|---|---|
| `chats/2026-11-22_main.md` | Main project conversation | 59 | 59 |
| `chats/2026-11-22_background-notes.md` | Background-notes tasks | 13 | 13 |
| `chats/2026-11-23_main.md` | Main project conversation | 42 | 42 |
| `chats/2026-11-25_main.md` | Main project conversation | 6 | 6 |
| `chats/2026-11-26_main.md` | Main project conversation | 3 | 3 |
| `chats/2026-11-27_main.md` | Main project conversation | 5 | 6 |
| `chats/2026-11-28_main.md` | Main project conversation | 19 | 19 |

The files were produced from the claude.ai data export of 28 November 2026 with `export_llm_log.py`
(in this folder). The main conversation is logged up to the moment of the export (28 November, 11:54).

## What the files contain, and what they do not

- Every prompt and every response, complete and unedited, with date and time (UTC+02:00).
- The complete input of every tool call the assistant made (commands, scripts, document edits).
- The output of tool calls (file contents, command output, web pages), shortened to 1500 characters each.
- Not included: the assistant's internal reasoning (it is not part of the export) and the content of
  uploaded files (they appear by name).
- The export does not record which files in this repository each response led to. Code and scripts
  proposed in the conversation were pasted into the VM by us and committed; the commit history shows
  the resulting changes.
