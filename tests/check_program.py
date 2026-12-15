"""Compare every ordered exercise, duration and round count with Workout.pdf."""
import json
import re
import subprocess

import pdfplumber


def normalize(s):
    return re.sub(r'\s+', '', s.lower().replace('→', '->'))


data = json.loads(subprocess.check_output([
    'node', '--input-type=module', '-e',
    "import {PROGRAM} from './program.js'; console.log(JSON.stringify(PROGRAM))"
]))
with pdfplumber.open('Workout.pdf') as pdf:
    tables = pdf.pages[0].extract_tables()
assert len(tables) == 24
count = 0
for table in tables:
    title = table[0][0]
    week, day = re.findall(r'\d+', title)
    workout = data[week][day]
    rows = table[2:]
    assert workout['rounds'] == int(rows[0][2]), title
    assert len(rows) == len(workout['ex']), title
    for (seconds, name, _), (duration, movement) in zip(rows, workout['ex']):
        assert int(seconds) == duration, (title, name, seconds, duration)
        if title == 'Week 5 Day 2' and 'REA...' in name:
            name = name.replace('REA...', 'Reach')
        assert normalize(name) == normalize(movement), (title, name, movement)
        count += 1
print('PDF matches', count, 'entries and all rounds, allowing the documented Reach expansion.')
