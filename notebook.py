"""Render a private, print-friendly evidence notebook. MIT; Python3.10+."""
import argparse
import datetime
import html
import json
from pathlib import Path

FIELDS = {'edition', 'mode', 'observations', 'reflection'}
ROW_FIELDS = {'attempt', 'stated', 'inferred', 'unresolved'}

def checked_text(value, limit):
    if not isinstance(value, str) or len(value) > limit or '\x00' in value:
        raise ValueError('Text must be a string within its documented limit, without NUL.')
    return value

def validate(data):
    if not isinstance(data, dict) or set(data) != FIELDS:
        raise ValueError('Expected exactly edition, mode, observations and reflection.')
    date = checked_text(data['edition'], 10)
    if datetime.date.fromisoformat(date).isoformat() != date:
        raise ValueError('Use a canonical YYYY-MM-DD edition label.')
    if data['mode'] not in ('daily', 'practice'):
        raise ValueError('Mode must be daily or practice.')
    rows = data['observations']
    if not isinstance(rows, list) or len(rows) > 6:
        raise ValueError('Provide at most six observation rows.')
    previous = 0
    for row in rows:
        if not isinstance(row, dict) or set(row) != ROW_FIELDS:
            raise ValueError('Each row needs attempt, stated, inferred and unresolved.')
        n = row['attempt']
        if type(n) is not int or not previous < n <= 6:
            raise ValueError('Attempt labels must be distinct increasing integers from1to6.')
        previous = n
        for field in ('stated', 'inferred', 'unresolved'):
            checked_text(row[field], 300)
    checked_text(data['reflection'], 800)
    return data

def escaped(value):
    return html.escape(value, quote=True).replace('\n', '<br>')

def render(data):
    validate(data)
    cells = []
    for row in data['observations']:
        cells.append('<tr><th scope="row">'+str(row['attempt'])+'</th>' + ''.join(
            '<td>'+escaped(row[f])+'</td>' for f in ('stated','inferred','unresolved')) + '</tr>')
    # Empty rows are intentionally blank, not inferred attempts or predictions.
    body = ''.join(cells) or '<tr><td colspan="4">No observations recorded.</td></tr>'
    return '''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Local evidence notebook</title><style>
body{font:17px/1.5 system-ui,sans-serif;max-width:1000px;margin:2rem auto;padding:0 1rem;color:#172b3a}
table{border-collapse:collapse;width:100%;table-layout:fixed}th,td{border:1px solid #7b8b94;padding:.7rem;vertical-align:top;overflow-wrap:anywhere}th:first-child{width:4rem}
@media print{body{font-size:11pt;margin:0}thead{display:table-header-group}tr{break-inside:avoid}}</style>
<h1>Local evidence notebook</h1><p>Completed notes may contain spoilers. Review before sharing.</p>
<p>Edition label: '''+escaped(data['edition'])+' | Mode: '+escaped(data['mode'])+'''</p>
<table><thead><tr><th>Attempt</th><th>Stated</th><th>Inferred</th><th>Unresolved</th></tr></thead><tbody>'''+body+'''</tbody></table>
<h2>Reflection</h2><p>'''+escaped(data['reflection'])+'''</p>
<footer>This local file makes no network requests and does not read or change any game's progress.</footer></html>'''

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path);parser.add_argument('output',type=Path)
    args=parser.parse_args()
    if args.input.resolve()==args.output.resolve():
        parser.error('Choose a different output path; input is never overwritten.')
    try:
        result=render(json.loads(args.input.read_text(encoding='utf-8')))
        # Exclusive creation prevents accidentally overwriting another local file.
        with args.output.open('x',encoding='utf-8') as f:f.write(result)
    except (ValueError,OSError) as error:
        parser.exit(2,str(error)+'\n')

if __name__=='__main__':main()
