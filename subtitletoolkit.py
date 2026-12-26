"""Local subtitle conversion and editing, using only Python's standard library."""
import argparse
import re
from pathlib import Path
from dataclasses import dataclass

@dataclass
class Cue:
    start: int
    end: int
    text: str

def timestamp(s):
    parts = s.replace(',', '.').split(':')
    if len(parts) == 2: parts.insert(0, '0')
    h, m, sec = parts
    return (int(h)*3600 + int(m)*60)*1000 + round(float(sec)*1000)

def stamp(ms, sep=','):
    h, r = divmod(ms, 3600000)
    m, r = divmod(r, 60000)
    s, milli = divmod(r, 1000)
    return f'{h:02}:{m:02}:{s:02}{sep}{milli:03}'

def read(path):
    raw = Path(path).read_text(encoding='utf-8-sig').replace('\r\n','\n').strip()
    cues = []
    for block in re.split(r'\n\s*\n', raw):
        lines = block.splitlines()
        if lines[0].startswith(('WEBVTT','NOTE','STYLE','REGION')): continue
        for i, line in enumerate(lines):
            if '-->' in line:
                a,b = line.split('-->',1)
                start,end = timestamp(a.strip()),timestamp(b.strip().split()[0])
                if start < 0 or end <= start: raise ValueError(f'Invalid interval: {line}')
                cues.append(Cue(start,end,'\n'.join(lines[i+1:])))
                break
        else: raise ValueError(f'No timing in block: {block[:80]}')
    return cues

def write(path,cues):
    ext = Path(path).suffix.lower()
    if ext == '.txt': data = '\n'.join(c.text for c in cues)
    elif ext in ('.srt','.vtt'):
        sep = ',' if ext == '.srt' else '.'
        data = ('WEBVTT\n\n' if ext == '.vtt' else '') + '\n\n'.join((f'{i}\n' if ext == '.srt' else '') + f'{stamp(c.start,sep)} --> {stamp(c.end,sep)}\n{c.text}' for i,c in enumerate(cues,1))
    else: raise ValueError('Output must be SRT, VTT or TXT')
    Path(path).write_text(data+'\n',encoding='utf-8')

def shift(cues,ms):
    return [Cue(max(0,c.start+ms),c.end+ms,c.text) for c in cues if c.end+ms>0]

def cut(cues,start,end):
    if start<0 or end<=start: raise ValueError('Invalid cut interval')
    return [Cue(max(c.start,start)-start,min(c.end,end)-start,c.text) for c in cues if c.end>start and c.start<end]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('inputs',nargs='+',help='SRT or VTT files')
    p.add_argument('-o','--output',required=True)
    p.add_argument('--shift',type=float,default=0,help='Offset in seconds')
    p.add_argument('--cut',nargs=2,type=float,metavar=('START','END'),help='Interval in seconds, rebased to zero')
    args=p.parse_args()
    try:
        if Path(args.output).resolve() in [Path(x).resolve() for x in args.inputs]: raise ValueError('Choose a different output file')
        cues=sorted([c for f in args.inputs for c in read(f)],key=lambda c:c.start)
        cues=shift(cues,round(args.shift*1000))
        if args.cut: cues=cut(cues,*(round(x*1000) for x in args.cut))
        write(args.output,cues)
        print(f'{len(cues)} cues written to {args.output}')
    except (ValueError,OSError) as e: p.exit(1,f'Error: {e}\n')

if __name__=='__main__': main()
