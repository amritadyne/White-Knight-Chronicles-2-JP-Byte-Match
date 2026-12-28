"""dn2.py ADDR FILE FLAGS SIZES VARS: like dn.py but over inline functions too, scored by raw differing lines"""
import os,sys,re,difflib; S=os.environ['S']; sys.path.insert(0,S); import bat; from dual_c import comp
from concurrent.futures import ThreadPoolExecutor
a,f,fl=sys.argv[1:4]; sz=[int(x) for x in sys.argv[4].split(',')]; vs=sys.argv[5].split(',')
t=open(f).read(); y=re.findall(r'// as \.(\S+)',t)[-1]; L=t.split('\n'); TG=bat.target(a)
e=max(k for k,l in enumerate(L) if l=='}'); b=max(k for k,l in enumerate(L) if k<e and l.endswith('{') and not l.startswith(' ') and '(' in l)
def dl(O): return sum(1 for l in difflib.unified_diff(TG,O,lineterm='',n=0) if l[0] in '+-' and l[:3] not in('+++','---'))
top=[k for k,l in enumerate(L) if l.startswith('typedef')][0]
J=[(t,'0')]
for k in sz:
  d='static inline __attribute__((always_inline)) void dn_(u32 x) { %s}'%('x = x * 3 + (x >> 1); '*k)
  for v in vs:
    for p in range(b+1,e):
      if not L[p-1].rstrip().endswith((';','{','}')) or L[p].strip().startswith(('else','}','case')): continue
      M=L[:]; M.insert(p,'    dn_((u32)%s);'%v); M.insert(top,d); J.append(('\n'.join(M),'%d,%s@%d %s'%(k,v,p-b,L[p].strip()[:30])))
  M=L[:]; M.insert(top,d); s='\n'.join(M)
  for m in re.finditer(r'[{;] (?=[a-zA-Z*+(])',s):   # inline bodies
    q=m.end(); ln=s[s.rfind('\n',0,q)+1:q]
    if q<s.index('typedef') or q>s.index(L[b]) or 'dn_' in ln: continue
    J.append((s[:q]+'dn_(1); '+s[q:],'%d in %s'%(k,s[q-25:q+25].replace('\n',' '))))
def one(j):
  try: O=comp(y,j[0],fl.split())
  except Exception: O=None
  return dl(O) if O else 9999
with ThreadPoolExecutor(4) as p: R=list(p.map(one,J))
o=sorted(range(len(J)),key=lambda k:R[k]); print(len(J),[(R[k],J[k][1]) for k in o[:16]]); open(S+'/dn_%s.cpp'%a,'w').write(J[o[0]][0])
from collections import Counter; print(sorted(Counter(R).items())[:12])
