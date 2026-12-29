# stx.py ADDR SECS: single/pair small edits (stc_ on constant stores, adjacent statement swaps, decl splits); strict test when ns==0
import sys,re,itertools,time,subprocess,random; sys.path.insert(0,'build/heron'); from nsc import *
from concurrent.futures import ThreadPoolExecutor
a=sys.argv[1]; T0=time.time(); LIM=float(sys.argv[2]); fn='build/heron/uk/%s.cpp'%a; src=open(fn).read()
if 'void stc_(' not in src: src=src.replace('//BODY\n','//BODY\n',1); 
i=src.rindex('extern "C"'); H,F=src[:i],src[i:]
if 'void stc_(' not in H: H=H+'template <class A_, class B_> static inline void stc_(A_& d, B_ v) { d = v; }\n'
E=[]
for m in re.finditer(r'(?<=[;{}] )([\w.>\-\[\]]+) = ([\w.]+);',F): E.append((m.start(),m.end(),'stc_(%s, %s);'%(m.group(1),m.group(2))))
for m in re.finditer(r'(?<=[;{}] )(\w+\d*\*?) (\w+) = ([^;,]+);',F):
  if m.group(1) not in('return','else'): E.append((m.start(),m.end(),'%s %s; %s = %s;'%(m.group(1),m.group(2),m.group(2),m.group(3))))
for m in re.finditer(r'(?<=[;{}] )([^;{}()]+;) ([^;{}()]+;)',F): E.append((m.start(),m.end(),m.group(2)+' '+m.group(1)))
for m in re.finditer(r'(?<=[;{}] )(float|u32|int|s16|u16) (\w+) = ([^;,]+), (\w+) = ([^;,]+);',F): E.append((m.start(),m.end(),'%s %s = %s; %s %s = %s;'%(m.group(1),m.group(2),m.group(3),m.group(1),m.group(4),m.group(5)))); E.append((m.start(),m.end(),'%s %s = %s, %s = %s;'%(m.group(1),m.group(4),m.group(5),m.group(2),m.group(3))))
for m in re.finditer(r'(\w+|\([^()]*\)) ([+*]) (\w+|\([^()]*\))',F): E.append((m.start(),m.end(),'%s %s %s'%(m.group(3),m.group(2),m.group(1))))
for m in re.finditer(r'if \(!([^&|]+)\) return;',F): E.append((m.start(),m.end(),'if (%s) ; else return;'%m.group(1)))
print(len(E),'edits',ns(H+F))
def ap(c):
  t=F; q=sorted(c,key=lambda k:-E[k][0]); last=1<<30
  for k in q:
    s,e,r=E[k]
    if e>last: return None
    t=t[:s]+r+t[e:]; last=s
  return H+t
def strict(t):
  f='build/heron/stx_%s.cpp'%a; open(f,'w').write(t); fl=re.search(r'^// flags: (.*)',t,re.M).group(1)
  r=subprocess.run('python3 tools/try.py %s %s'%(f,fl),shell=True,capture_output=True,text=True).stdout; subprocess.run(['rm',f]); return 'MATCH' in r and 'wrong' not in r
C=[(k,) for k in range(len(E))]; P=list(itertools.combinations(range(len(E)),2)); random.seed(3); random.shuffle(P)
Tr=[tuple(random.sample(range(len(E)),3)) for _ in range(20000)]
best={}; b0=ns(H+F); mn=[b0,None]
def one(c):
  if time.time()-T0>LIM: return None
  t=ap(c); return (ns(t),c,t) if t else None
with ThreadPoolExecutor(3) as ex:
  z=0
  for r in ex.map(one,C+P[:3000]+Tr[:4000]):
    if not r: continue
    if r[0]<mn[0]: mn=[r[0],r[2]]
    if r[0]<=3:
      best[r[1]]=r[0]
      if strict(r[2]): open(fn,'w').write(r[2]); print('STRICT',[E[k][2] for k in r[1]]); import os; os.system('bash /tmp/claude-0/fx.sh '+a); os._exit(0)
print('none',sorted(set(best.values())),len(best))
if mn[0]<b0: open(fn,'w').write(mn[1]); print('IMPROVED',a,b0,mn[0])
