#!/usr/bin/env python3
"""Turn the project conversations of a claude.ai data export into markdown files for llm_log/chats/.

usage: python3 export_llm_log.py conversations.json OUTDIR
Only the conversations listed in KEEP are written; every other conversation in the export is ignored.
"""
import json, sys, os, re
from datetime import datetime, timedelta, timezone
from collections import defaultdict

KEEP = {"43fa06c8": ("main", "Main project conversation (cluster, solver, parallel versions, measurements, report)"),
        "3a87ab4f": ("background-notes", "Background-notes tasks (written solutions)")}
TZ = timezone(timedelta(hours=2)); RESULT_CAP = 1500
F = "`````"

def when(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(TZ)

def block(text):
    return f"{F}\n{text.rstrip()}\n{F}\n"

def result_text(b):
    c = b.get("content")
    if isinstance(c, str): return c
    out = []
    for x in c or []:
        if isinstance(x, dict): out.append(x.get("text") or f"[{x.get('type', 'item')}]")
        else: out.append(str(x))
    return "\n".join(out)

def render(m, n):
    t = when(m["created_at"])
    who = "Team (prompt)" if m["sender"] == "human" else "Claude (response)"
    out = [f"\n---\n\n## {n}. {t:%Y-%m-%d %H:%M} (UTC+02:00) | {who}\n"]
    if m["sender"] == "human":
        out.append(m["text"].rstrip() + "\n" if m["text"].strip() else "_(no text, attachments only)_\n")
        for a in m.get("attachments") or []:
            name = a.get("file_name") or "pasted text"
            out.append(f"\n**Attached text: {name}** ({len(a.get('extracted_content') or '')} characters)\n\n" + block(a.get("extracted_content") or ""))
        names = [f.get("file_name") for f in m.get("files") or [] if f.get("file_name")]
        if names: out.append("\n**Attached files (content not included in the export):** " + ", ".join(names) + "\n")
    else:
        for b in m["content"]:
            ty = b.get("type")
            if ty == "text" and (b.get("text") or "").strip():
                out.append(b["text"].rstrip() + "\n")
            elif ty == "tool_use":
                out.append(f"\n**Tool call: `{b.get('name')}`**\n\n" + block(json.dumps(b.get("input"), ensure_ascii=False, indent=1)))
            elif ty == "tool_result":
                r = result_text(b)
                cut = r[:RESULT_CAP] + (f"\n[... tool output shortened: {len(r)} characters in total]" if len(r) > RESULT_CAP else "")
                out.append(f"\n**Tool output{' (error)' if b.get('is_error') else ''}:**\n\n" + block(cut))
    return "\n".join(out)

def main(src, outdir):
    data = json.load(open(src, encoding="utf-8"))
    os.makedirs(outdir, exist_ok=True)
    index = []
    for c in data:
        key = c["uuid"][:8]
        if key not in KEEP: continue
        slug, label = KEEP[key]
        days = defaultdict(list)
        for n, m in enumerate(c["chat_messages"], 1):
            days[when(m["created_at"]).date()].append((n, m))
        for day, items in sorted(days.items()):
            name = f"{day}_{slug}.md"
            head = (f"# LLM log: {label}\n\n"
                    f"- Conversation: \"{c.get('name')}\" on claude.ai (conversation id {c['uuid']})\n"
                    f"- Day: {day} (times in UTC+02:00, Beirut). Messages {items[0][0]} to {items[-1][0]} of {len(c['chat_messages'])}.\n"
                    f"- Team members: Ali, Yves and Rael together. The conversation was opened from Ali's account and shared by the whole team, so that the assistant kept the full context of the project.\n"
                    f"- Tool and model: Claude (claude.ai). The export does not record the model for each message; the model was Claude Fable 5.2 when the log was exported.\n"
                    f"- Source: claude.ai data export of 2026-11-28, converted by `llm_log/export_llm_log.py`. Prompts and responses are complete and unedited. "
                    f"Inputs of tool calls are complete. Outputs of tool calls (file contents, command output, web pages) are shortened to {RESULT_CAP} characters. "
                    f"The assistant's internal reasoning is not part of the export. Uploaded files appear by name only.\n")
            body = "".join(render(m, n) for n, m in items)
            open(os.path.join(outdir, name), "w", encoding="utf-8").write(head + body + "\n")
            prompts = sum(1 for _, m in items if m["sender"] == "human")
            index.append((name, label, prompts, len(items) - prompts, os.path.getsize(os.path.join(outdir, name))))
    return index

if __name__ == "__main__":
    for row in main(sys.argv[1], sys.argv[2]): print(*row, sep=" | ")
