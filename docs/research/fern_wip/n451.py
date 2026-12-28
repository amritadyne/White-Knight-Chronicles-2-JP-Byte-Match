import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n450 import *
def ios2(x,c,o=''):
  t=ios(x,c); Q=lambda s:s.replace('@',x)
  a=Q('struct Lc@ { Fc@* p; Lc@(const Lc@& o) : p(o.p) { p->inc(); } ~Lc@()'); assert a in t
  t=t.replace(a,Q('struct Lm@ : Fc@ { char m[64]; };\nstruct Lc@ { Lm@* p; Lc@(const Lc@& o) throw() : p(o.p) { p->inc(); } ~Lc@() throw()'))
  t=t.replace('b = g_014351b8; c = g_014351bc; a = g_01435074; d = 0;',Q('t = gt@();')).replace('void *a, *b, *c; u32 d; virtual',Q('Tv@ t; virtual')).replace(Q('struct Cv@ { void* a, *b, *c; }; '),Q('struct Tv@ { void *a, *b, *c; int d; }; static inline Tv@ gt@() { Tv@ t; t.a = g_01435074; t.b = g_014351b8; t.c = g_014351bc; t.d = 0; return t; }'))
  if 's' in o: t=t.replace('u32 sr; int st;','u32 sr; u32 st;').replace('void clr(int s','void clr(u32 s')
  if 'l' in o: t=t.replace(Q('Lc@ getl() const {'),Q('Lc@ getl() const throw() {'))
  return t
if __name__=='__main__':
  x,c,a,m='_01025564','char','01025564','c'; s='_ZN11Io%sI%sE4initEPvb'%(x,m); J=[(ios2(x,c,o),o) for o in ('','s','sl')]
  r=run(a,s,J,['-O2']); print(a,[(q[0],J[q[2]][1]) for q in r],r[0][1][:900] if r[0][0]>9000 else ''); open(S+'/w60%s.cpp'%m,'w').write(J[r[0][2]][0])
