import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
x='_01026c7c'; b=open(S+'/w49_01026c7c.cpp').read(); J=[(b,'b')]
Q='Fz%s fp = p.fp; int off = p.off;'%x; 
if Q not in b: 
  import re; m=re.search(r'seekpos\(Ps\w+ p, int\) \{ (.*?)\n',b); print(m.group(1)); Q=m.group(1)
E={'a':'fp.a = p.fp.a;','w':'fp.s.w = p.fp.s.w;','x':'fp.s.a = p.fp.s.a;','y':'fp.s.b = p.fp.s.b;'}
F={'o':'int off = p.off;','t':'int off = p.off; Mb%s s = p.st;'%x}
for pr in itertools.permutations('awxy'):
  for h in range(2):
    l=[E[k] for k in pr]; J.append((b.replace(Q,('Fz%s fp; '%x)+(F['o']+' ' if h else '')+' '.join(l)+('' if h else ' '+F['o'])),(''.join(pr),h)))
MB='struct Mb%s { u32 w; u16 a, b; };'%x
for n,m in (('Mint',MB.replace('u32 w','int w')),('Mlong','struct Mb%s { unsigned int w; unsigned short a, b; };'%x)): J.append((b.replace(MB,m),n))
PS='int off; Fz%s fp; Mb%s st;'%(x,x); print(PS in b)
J.append((b.replace('Ps%s p, int) { '%x,'Ps%s p, int) { Ps%s q = p; '%(x,x)).replace(Q,Q.replace('p.','q.')),'pcopy'))
J.append((b.replace(Q,Q+' const Ps%s& pr = p;'%x).replace('st = p.st;','st = pr.st;'),'cr'))
J.append((b.replace('if (fi == 0 || !endw() || fn_00bbec7c','if (fi == 0) return Ps%s(g_011bf480); if (!endw() || fn_00bbec7c'%x),'two'))
for nm,mth in (('gst','Mb@ gst() const { return st; }'),('gstr','const Mb@& gst() const { return st; }')):
  J.append((b.replace('struct Ps%s { '%x,'struct Ps%s { %s '%(x,mth.replace('@',x))).replace('st = p.st;','st = p.gst();'),nm))
r=run('01026c7c','_ZN11Fb_01026c7cIcE7seekposE11Ps_01026c7ci',J,['-O2']); print([(q[0],J[q[2]][1],q[1][:100] if q[0]>9000 else '') for q in r][:20]); open(S+'/w50.cpp','w').write(J[r[0][2]][0])
