"""dn.py ADDR FILE FLAGS [SIZES] [VARS] [FUNCS]: insert an always-inlined dead statement dn_(v) at every statement start of the last function
(and of inline helpers named in FUNCS); shifts SSA numbers. Best to $S/dn_ADDR.cpp"""
import os,sys,re; S=os.environ['S']; sys.path.insert(0,S); from kp import run
a,f,fl=sys.argv[1:4]; sz=[int(x) for x in (sys.argv[4] if len(sys.argv)>4 else '1,3').split(',')]; vs=(sys.argv[5] if len(sys.argv)>5 else 'n').split(',')
t=open(f).read(); y=re.findall(r'// as \.(\S+)',t)[-1]; L=t.split('\n')
e=max(k for k,l in enumerate(L) if l=='}'); b=max(k for k,l in enumerate(L) if k<e and l.endswith('{') and not l.startswith(' ') and '(' in l)
pos=[k for k in range(b+1,e) if L[k-1].rstrip().endswith((';','{','}')) and not L[k].strip().startswith(('else','}','case'))]
top=[k for k,l in enumerate(L) if l.startswith('typedef') or l.startswith('void lock_')][0]
J=[(t,'0')]
for k in sz:
  d='static inline __attribute__((always_inline)) void dn_(u32 x) { %s}'%('x = x * 3 + (x >> 1); '*k)
  for v in vs:
    for p in pos:
      M=L[:]; M.insert(p,'    dn_((u32)%s);'%v); M.insert(top,d); J.append(('\n'.join(M),'%d,%s@%d %s'%(k,v,p-b,L[p].strip()[:30])))
r=run(a,y,J,fl.split()); print(len(J),[x[:2] for x in r][:14]); open(S+'/dn_%s.cpp'%a,'w').write(J[r[0][2]][0])
