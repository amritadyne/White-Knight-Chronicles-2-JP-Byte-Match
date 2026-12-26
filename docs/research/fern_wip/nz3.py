import nz2; from nz2 import *
G={a:list(v) for a,v in F.items()}; F.clear()
for a in ('00adfd88','00adfe40','00adf258','00adfefc'):
  for _,s in G[a]:
    q=s.replace('p->y != iv.m.y','iv.m.y != p->y').replace('return y != iv.m.y','return iv.m.y != y').replace('m->y != iv.m.y','iv.m.y != m->y')
    if q!=s: F.setdefault(a,[]).append(('',q))
for a in ('00adf080','00adfb74'):
  for own in ('extern',''):
   for cd in ('struct Cd { u32 a, b; Cd& operator=(const Cd& o) { u32 x = o.a, y = o.b; a = x; b = y; return *this; } };','struct Cd { u32 a, b; } __attribute__((aligned(4)));','struct Cd { u32 a; void* b; };'):
    for k in ('*p = iv.c; ','t->c = iv.c; ','Cd x = iv.c; *p = x; '):
     for d in (1,0):
      s=H(own=own).replace('struct Cd { u32 a, b; };',cd)+'struct T { u32 z0, mg; const char* nm; u32 z1; Cd c; };\nstatic inline bool okc(Cd* c) { return c->a != 0; }\nvoid f(T* t) { %sif (likely(%s)) { int r = fn_0105af48(%s); %s%s} fn_00ab6d6c(t); }'%('Cd* p = &t->c; ' if d else '','p->a != 0' if d else 'okc(&t->c)','p' if d else '&t->c',FAIL%cs(0x1209118),k if d else k.replace('*p','t->c'))
      C(a,'P1T',s)
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],40)
