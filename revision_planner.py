"""Rank study topics by mastery, importance and days until the exam."""
import argparse
import csv


def rank_topics(rows):
    ranked = []
    for row in rows:
        name = row['topic'].strip()
        mastery = int(row['mastery'])
        importance = int(row['importance'])
        days = int(row['days_until_exam'])
        if not name or not 0 <= mastery <= 5 or not 1 <= importance <= 5 or days < 0:
            raise ValueError('Provide a topic, mastery 0–5, importance 1–5, and days >= 0.')
        score = (5 - mastery) * importance / (days + 1)
        ranked.append((name, score))
    return sorted(ranked, key=lambda item: (-item[1], item[0].casefold()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', help='CSV with topic,mastery,importance,days_until_exam columns')
    parser.add_argument('--sessions', type=int, default=3, help='Number of 45-minute sessions')
    args = parser.parse_args()
    if args.sessions < 1:
        parser.error('--sessions must be positive')
    try:
        with open(args.file, encoding='utf-8-sig', newline='') as file:
            topics = rank_topics(csv.DictReader(file))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    pending = [(name, score) for name, score in topics if score > 0]
    if not pending:
        print('No topics currently need revision.')
    for i, (name, score) in enumerate(pending[:args.sessions], 1):
        print(f'{i}. {name} — 45 min (priority {score:.2f})')


if __name__ == '__main__':
    main()
