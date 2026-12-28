import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00d15d30'; J=[]
for fn in ('ty/00d15d30_012.cpp','x9_00d15d30.cpp'):
 x=open(S+'/'+fn).read()
 x=re.sub(r'// as.*','',x)
 pats=[('dealloc','int cls) __asm__("fn_00c8f930");','int cls) throw() __asm__("fn_00c8f930");'),('grow','void fn_00c86620(void* a, int n);','void fn_00c86620(void* a, int n) throw();'),('ctor','__asm__("fn_01056a94")','throw() __asm__("fn_01056a94")'),('ins','__asm__("fn_01056a84")','throw() __asm__("fn_01056a84")')]
 v=re.search(r'struct Ct_%s \{.*?\};'%a,x)[0]; v2=re.sub(r'\);',') throw();',v)
 o=re.search(r'struct Ot_%s \{.*?\};'%a,x)[0]; o2=re.sub(r'\);',') throw();',o)
 pats+= [('ct',v,v2),('ot',o,o2)]
 m=re.search(r'[^;{}]*stub_00d156d8\([^)]*\)[^;{]*\{',x); print(m and m[0])
 if m: pats.append(('st',m[0],re.sub(r'\)\s*\{',') {',m[0])))
 for k in range(len(pats)+1):
  for c in itertools.combinations(range(len(pats)),k):
    y=x
    for q in c: y=y.replace(pats[q][1],pats[q][2])
    J.append((y,(fn[:2],[pats[q][0] for q in c])))
print(len(J))
sy='_ZN11Rg_%sC1EP11Ct_%s'%(a,a)
R=run(a,sy,J,['-O3','-fno-strict-aliasing']); keep(a,sy,'o3',R,J); print([(r[0],J[r[2]][1]) for r in R][:12])
