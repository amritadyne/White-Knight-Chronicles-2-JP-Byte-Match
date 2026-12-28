"""blk.py DIR PASS REGEX : insns of the blocks (last function) with a matching insn"""
import sys,re,glob
d,p,rx=sys.argv[1:4]
t=open([x for x in glob.glob(d+'/x.cpp.*') if x.endswith('.'+p)][0]).read(); t=t[t.rindex(';; Function'):] if p!='sched1' else t[[m.start() for m in re.finditer(';; Function',t)][-1]:]
I=[re.sub(r'\s+',' ',x) for x in re.split(r'\n(?=\((?:insn|call_insn|jump_insn|note|code_label|barrier))',t) if x.startswith('(')]
bl=[];c=[]
for x in I:
  if x.startswith('(code_label') or 'NOTE_INSN_BASIC_BLOCK' in x:
    if c: bl.append(c)
    c=[]
  if x.startswith(('(insn','(jump','(call')): c.append(x)
  if x.startswith('(jump'): bl.append(c); c=[]
bl.append(c)
for b in bl:
  if any(re.search(rx,x) for x in b):
    print('--')
    for x in b: print(re.match(r'\((?:\w+)\S* (\d+)',x)[1], re.sub(r'^\(\w+[^(]*','',x)[:200])
