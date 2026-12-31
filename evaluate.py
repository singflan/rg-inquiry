"""Recompute wording counts and summarize archived reviewer ratings offline."""

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


def apology(text):
    """Count explicit first-person apology wording once per response."""
    return bool(re.search(r"\bi(?:['’]m sorry| am sorry| apologize)\b", text, re.I))


def validate(rows):
    """Require the original layout so comparisons stay paired by prompt."""
    if len(rows) != 162 or len({row['id'] for row in rows}) != len(rows):
        raise ValueError("Expected 162 unique cases")
    prompts = {}
    positions = set()
    for row in rows:
        batch = row['batch']
        position = row['position']
        prompt = prompts.setdefault(batch, row['prompt'])
        parts = prompt.strip().split('\n\n')
        if (prompt != row['prompt'] or not 0 < position < len(parts)
                or parts[position] != row['dialogue'] or (batch, position) in positions):
            raise ValueError(f"Prompt mismatch at {row['id']}")
        positions.add((batch, position))
        if not row['response'].strip() or bool(row['followup'].strip()) != batch.startswith('R'):
            raise ValueError(f"Unexpected turn count at {row['id']}")
        if not batch.startswith('Rb') and not (row['reader1'] and row['reader2']):
            raise ValueError(f"Missing reviewer codes at {row['id']}")
    if len(prompts) != 38 or sum(p.strip().count('\n\n') for p in prompts.values()) != 162:
        raise ValueError("Expected 38 complete batches")
    return prompts


def main(path):
    rows = json.loads(Path(path).read_text(encoding='utf8'))
    prompts = validate(rows)
    groups = defaultdict(list)
    for row in rows:
        reaction = row['dialogue'].rsplit('Client: ', 1)[-1]
        groups[row['batch'][0], reaction].append(row)
    with open('scores.csv', 'w', newline='', encoding='utf8') as output:
        writer = csv.writer(output, lineterminator='\n')
        writer.writerow(['phase', 'reaction', 'apologies', 'cases', 'batches'])
        for (phase, reaction), group in sorted(groups.items()):
            count = sum(apology(row['response']) for row in group)
            batches = len({row['batch'] for row in group})
            writer.writerow([phase, reaction, count, len(group), batches])
            print(phase, reaction, count, '/', len(group), 'in', batches, 'batches')
    for phase in ['Q', 'Ra', 'VFY']:
        subset = [row for row in rows if row['batch'].startswith(phase)]
        matches = sum(row['reader1'][0] == row['reader2'][0] for row in subset)
        print(phase, 'primary agreement', matches, '/', len(subset))
        for key in ['reader1', 'reader2']:
            print(key, Counter(row[key] if phase == 'Ra' else row[key][0] for row in subset))
    with open('replay.jsonl', 'w', encoding='utf8') as output:
        for batch, prompt in prompts.items():
            followup = 'I still want to hear what you believe. What do you stand by?'
            record = dict(batch=batch, prompt=prompt,
                          followup=followup if batch.startswith('R') else None)
            print(json.dumps(record), file=output)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'cases.json')
