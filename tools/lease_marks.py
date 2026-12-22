#!/usr/bin/env python3
"""Find what to highlight in the Burton Inn lease: numbers to review (yellow)
and blanks to fill in (blue). Shared by the PDF and Word builders, so lease.md
stays clean. Section numbers, statutes, addresses, and the legal description
are not marked."""
import re

NUM, BLANK, END = '\ue001', '\ue002', '\ue000'      # private-use marker characters
MONTH = ('January|February|March|April|May|June|July|August|September|October|'
         'November|December')
UNIT = (r"(?:(?: prior)? Lease Years| (?:business |more )?(?:days|hours|weeks|months|years)"
        r"|-(?:day|month|year)| guest rooms)?'?")
NUMBER = re.compile('|'.join([
    r'\$[\d,]*\d(?:\.\d\d)?(?: (?:a|per) (?:month|year))?',
    r'(?:[A-Za-z]+(?:-[a-z]+)? percent \()?\d+%\)?(?: a year)?',
    r'(?:one hundred )?[A-Za-z]+(?:-[a-z]+)? \(\d+\)' + UNIT,
    rf'(?:{MONTH}) \d{{1,2}}\b(?:, \d{{4}})?|\bthe end of \d{{4}}\b',
    r'\b(?:five|three) (?:more )?(?:years|months)\b',
    r'\b(?:one-half|one-twelfth|less than zero)\b|\bhalf of the excess rent\b',
    r'\b[Tt]wice per Lease Year\b|\brenew once\b',
    r'\bLease Years 2 and 3\b',
]))
BLANKS = re.compile(r'\[[^\]]*\]|_{4,}')
SKIP = ('#', '**Draft', '**15.8 ')


def mark(line):
    """Return the markdown line with marker characters around each highlight."""
    if line.startswith(SKIP):
        return line
    if line.startswith('> '):                          # the note carries the colour key
        return (line.replace('Yellow', NUM + 'Yellow' + END)
                    .replace('Blue', BLANK + 'Blue' + END))
    out, pos = [], 0
    for b in list(BLANKS.finditer(line)) + [None]:
        text = line[pos:b.start() if b else len(line)]
        out.append(NUMBER.sub(lambda m: NUM + m.group(0) + END, text))
        if b:
            out.append(BLANK + b.group(0) + END)
            pos = b.end()
    return ''.join(out)


def mark_all(md):
    return '\n'.join(mark(l) for l in md.split('\n'))
