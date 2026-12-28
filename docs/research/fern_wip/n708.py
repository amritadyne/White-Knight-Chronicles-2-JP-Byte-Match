import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n704 import *
A='0102dda8'; sw=sy.replace(a,A); b0=wide('0',('*f >= Z && *f <= Z + 9',"*f - Z + '0'"),'const E&'); J=[]
i=b0.index('  E peek() const'); j=b0.index('  void inc()'); st='  E operator*() const { if (!got) peek(); return val; }'; assert st in b0
Q0='Ii_0102dda8* t = (Ii_0102dda8*)this;'
PK={'0':b0[i:j]}
PK['1']='  E peek() const { %s int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; return val; }\n'%Q0
PK['2']='  E peek() const { %s int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = (E)m; t->got = true; return t->val; }\n'%Q0
PK['3']='  void peek() const { %s int m; if (t->b == 0 || eqi(eof_(), m = t->b->sgetc())) t->b = 0; else t->val = tc(m); t->got = true; }\n'%Q0
PK['4']='  E peek() { int m; if (b == 0 || eqi(eof_(), m = b->sgetc())) b = 0; else val = tc(m); got = true; return val; }\n'
OPS={'0':st,'1':'  E operator*() const { if (!got) ((Ii_0102dda8*)this)->peek(); return val; }','2':'  const E& operator*() const { if (!got) ((Ii_0102dda8*)this)->peek(); return val; }','3':'  E operator*() const { Ii_0102dda8* t = (Ii_0102dda8*)this; if (!t->got) t->peek(); return t->val; }','4':'  E operator*() const { E v = 0; if (!got) ((Ii_0102dda8*)this)->peek(); v = val; return v; }','5':'  E operator*() const { if (!got) ((Ii_0102dda8*)this)->peek(); { int k_ = val; k_++; } return val; }','6':'  E operator*() { if (!got) peek(); return val; }'}
for p,x in PK.items():
 for o,y in OPS.items():
  if p=='4' and o in '0': continue
  for q in '01':
   t=b0[:i]+x+b0[j:]; t=t.replace(st,y)
   if q=='1': t=t.replace('else if (*f == mk',"else if (E(*f) == mk").replace("{ if (*f == mk('+'","{ if (E(*f) == mk('+'")
   J.append((t,p+o+q))
r=run(A,sw,J,['-O2']); print([x[:2] for x in r[:16]],r[-1]); open(S+'/gi_%s.cpp'%A,'w').write(J[r[0][2]][0])
