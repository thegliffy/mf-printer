import pathlib

TEXT = '''I didn't jam. I paused mid-page to read it: the same spreadsheet, forty times. Someone had to stage an intervention.'''

out = pathlib.Path('/output')
if not out.exists():
    out = pathlib.Path('.')
(out / 'entry.txt').write_text(TEXT.strip() + '\n')
print(TEXT.strip())
