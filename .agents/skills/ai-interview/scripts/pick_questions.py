"""Draw six interview questions: two basic, two intermediate, two advanced.

Prints codes only, so that no question or answer is revealed on screen.
Usage: python pick_questions.py [--topic rag]
"""
import argparse
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
LEVELS = "BBIIAA"


def load_questions(topic):
    questions = []
    for path in sorted((ROOT / "knowledge").glob("[0-9]*.md")):
        text = path.read_text(encoding="utf-8")
        title = text.splitlines()[0]
        if topic and topic.lower() not in f"{path.stem} {title}".lower():
            continue
        for code in re.findall(r"^### ([BIA]\d) \|", text, re.M):
            questions.append((path.stem, code))
    return questions


def recent_topics():
    """Topics used in the two newest transcripts."""
    topics = set()
    for path in sorted((ROOT / "transcripts").glob("2*.md"))[-2:]:
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.lstrip("*- ").startswith("Questions:"):
                topics.update(re.findall(r"\d\d-[a-z0-9-]+", line))
    return topics


def pick(questions, avoid):
    used, result = set(), []
    for level in LEVELS:
        pool = [q for q in questions if q[1][0] == level and q not in result]
        # Prefer a topic not used in this interview or the last two.
        fresh = [q for q in pool if q[0] not in used | avoid]
        unused = [q for q in pool if q[0] not in used]
        options = fresh or unused or pool
        if options:
            choice = random.choice(options)
            used.add(choice[0])
            result.append(choice)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", default="")
    args = parser.parse_args()
    found = load_questions(args.topic)
    if args.topic and not found:
        print(f"No topic matches '{args.topic}'. Drawing from all topics.")
        found = load_questions("")
    for stem, code in pick(found, set() if args.topic else recent_topics()):
        print(stem, code)
