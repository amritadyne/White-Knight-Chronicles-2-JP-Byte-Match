from hv1 import *; import gmk,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from jh1 import t
init('00d11310',t)
J=[(t,'0')]
o='Sm(long t) __asm__("fn_01056a94");'; assert o in t
for k,(a,b) in {'empty':('struct Em {}; ','Em t'),'chr':('','char t'),'cs':('struct Em { char c; }; ','Em t'),'is':('struct Em { int c; }; ','Em t'),'long':('','long t'),'ll':('struct Em { u64 c; }; ','Em t')}.items():
  u=t.replace(o,'Sm(%s) __asm__("fn_01056a94");'%b).replace('struct Sm {',a+'struct Sm {')
  J.append((u.replace('m_28(0)','m_28(%s)'%('Em()' if a else '0')),(k,'tmp')))
  J.append((u.replace(', m_28(0)',', m_28(un())').replace('struct Sm {','static inline %s un() { %s x; return x; } struct Sm {'%(b[:-2],b[:-2])),(k,'un')))
  J.append((u.replace('struct Sm {','struct Sx {').replace('Sm(%s)'%b,'Sx(%s)'%b).replace('u32 q; Sx','Sx').replace('~Sm(); };','~Sx(); }; struct Sm : Sx { u32 q; Sm(int) : Sx(un()) {} static %s un() { %s x; return x; } };'%(b[:-2],b[:-2])),(k,'base')))
ev(J,out='hp/jh2',top=6); raw(open(S+'/hp/jh2.cpp').read(),n=1,m=40)
