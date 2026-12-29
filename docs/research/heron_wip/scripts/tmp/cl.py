import re,os,glob
D={};c=None
for l in open('build/heron/LLall.txt'):
    if l.startswith('== '): c=l.split()[1]; D[c]=[]
    else: D[c].append(l.rstrip().split(' ',1)[1] if ' ' in l else '')
mt=set(open('/tmp/claude-0/s/mt').read().split())|{os.path.basename(p)[:8] for p in glob.glob('build/try/ti/done/*.cpp')}
skip=set(open('build/heron/skip.txt').read().split())
o=[]
for a,L in D.items():
  if a in mt or a in skip or int(a,16)>=0xa1ff20: continue
  t='|'.join(L)
  if '_Unwind_Resume' not in t: continue
  nb=len(re.findall(r'bctrl|bne|beq|bdnz|ble|bgt|blt|bge',t)); nc=t.count('bl ')
  ct='C' if 'fn_000bf7c0' in t else ('D' if 'fn_000bf80c' in t and 'fn_000bf800' in t else '-')
  h=re.sub(r'(TOC|toc|0x[0-9a-f]+)\S*','T',t); 
  o.append((ct,len(L)*4,a,nb,nc))
o.sort()
for ct in 'CD':
  print(ct,' '.join('%s:%d:%d:%d'%(x[2],x[1],x[3],x[4]) for x in o if x[0]==ct))
print(len(o))
