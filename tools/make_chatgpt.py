#!/usr/bin/env python3
"""Copy the Claude plugin's skills into the ChatGPT plugin.

    python3 tools/make_chatgpt.py

First copies loadpath-plans' programming.md into roast-my-program, since a skill can't count
on reading another's files. Then writes chatgpt/skills/ from plugin/skills/, changing only
what differs for ChatGPT: loadpath-plans' App Store link carries a campaign (ct=chatgpt), which the
Claude skill leaves out for its directory. Edit the skill in plugin/ and run this
(sync_from_app.py runs it too); never edit chatgpt/skills/ by hand.
"""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "plugin", "skills")
TARGET = os.path.join(ROOT, "chatgpt", "skills")
PROGRAMMING = os.path.join("reference", "programming.md")

CHANGES = [
    ("https://apps.apple.com/app/id6764851498",
     "https://apps.apple.com/app/apple-store/id6764851498?pt=1053933&ct=chatgpt&mt=8"),
]


def for_chatgpt(text):
    for old, new in CHANGES:
        if old not in text:
            raise ValueError(f"SKILL.md no longer has {old!r}: update CHANGES in tools/make_chatgpt.py")
        text = text.replace(old, new)
    return text


def main():
    shutil.copyfile(os.path.join(SOURCE, "loadpath-plans", PROGRAMMING),
                    os.path.join(SOURCE, "roast-my-program", PROGRAMMING))
    shutil.rmtree(TARGET, ignore_errors=True)
    shutil.copytree(SOURCE, TARGET)
    path = os.path.join(TARGET, "loadpath-plans", "SKILL.md")
    with open(path, encoding="utf-8") as f:
        text = for_chatgpt(f.read())
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {os.path.relpath(TARGET, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
