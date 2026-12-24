from mt1 import *
F.clear()
from mam import main
BO=[]
FM=['static inline u32 fm(u32 s, u32 n, u32 t) { return ((s << 8) & 0xff00) | ((n << 4) & 0xff0) | t; }\n','static inline u32 fm(u32 s, u32 n, u32 t) { return ((s << 8) & 0xff00) | (((n << 4) & 0xff0) | t); }\n','static inline u32 fm(u32 s, u32 n, u32 t) { return (((n << 4) & 0xff0) | (t & 255)) | ((s & 255) << 8); }\n','static inline u32 fm(int s, int n, int t) { return ((s & 255) << 8) | (((n << 4) & 0xff0) | (t & 255)); }\n','static inline u32 fm(u32 s, u32 n, u32 t) { u32 r = (s & 255) << 8; r |= ((n << 4) & 0xff0) | t; return r; }\n','static inline u32 fm(u32 s, u32 n, u32 t) { u32 r = (n << 4) & 0xff0; r |= t; r |= (s & 255) << 8; return r; }\n']
OF=['static inline u32 of(u32 o, u32 b) { return (o & 0x80000000) | ((o & 0x7fffffff) + b); }\n','static inline u32 of(u32 o, u32 b) { return ((o & 0x7fffffff) + b) | (o & 0x80000000); }\n','static inline u32 of(u32 o, u32 b) { u32 l = o & 0x80000000; o &= 0x7fffffff; o += b; return o | l; }\n','static inline u32 of(u32 o, u32 b) { u32 l = o & 0x80000000; u32 k = (o & 0x7fffffff) + b; return l | k; }\n']
RG=['static inline u32 rg(u32 b, u32 i) { return (b + i * 4) | 0x40000; }\n','static inline u32 rg(u32 b, u32 i) { return 0x40000 | (i * 4 + b); }\n']
for f in FM:
 for o in OF:
  for r in RG[:1]:
   for sn in (0,1):
    cb=CB if sn==0 else CB.replace('u8 t, o;','signed char t; u8 o;')
    for cw in ('q[1] = b; q[0] = a; p = q + 2;','q[0] = a; q[1] = b; p = q + 2;','p = q + 2; q[0] = a; q[1] = b;','p = q + 2; q[1] = b; q[0] = a;'):
     c2='inline void w(u32 a, u32 b) { u32* q = p; %s } '%cw
     A='w(rg(5952, h->i), fm(s, h->n, h->t)); '; B='w(rg(5760, h->i), of(o, h->o));'
     BO.append(cb%c2+f+o+r+'void f(T* t, Cb* c, Hv* h, u32 s, u32 o) { %s c->%s c->%s }'%(SS,A,B))
     BO.append(cb%''+'struct Cl { u32* p; %s};\n'%c2+f+o+r+'void f(T* t, Cb* c, Hv* h, u32 s, u32 o) { %s Cl l; l.p = c->p; l.%s l.%s c->p = l.p; }'%(SS,A,B))
    for z in ('u32 v1 = fm(s, h->n, h->t); u32 r1 = rg(5952, h->i); u32 v2 = of(o, h->o); u32 r2 = rg(5760, h->i);','u32 r1 = rg(5952, h->i); u32 v1 = fm(s, h->n, h->t); u32 r2 = rg(5760, h->i); u32 v2 = of(o, h->o);','u32 r1 = rg(5952, h->i); u32 r2 = rg(5760, h->i); u32 v1 = fm(s, h->n, h->t); u32 v2 = of(o, h->o);'):
     BO.append(cb%''+f+o+r+'void f(T* t, Cb* c, Hv* h, u32 s, u32 o) { %s %s u32* p = c->p; p[0] = r1; p[1] = v1; p += 2; p[0] = r2; p[1] = v2; c->p = p + 2; }'%(SS,z))
if __name__=='__main__':
 C('00b40f7c','P1TP2CbP2Hvjj',*BO); main()
