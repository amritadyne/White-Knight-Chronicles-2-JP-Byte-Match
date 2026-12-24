import sys,os,itertools
import nd2; from nd2 import *
F.clear()
from mam import main
P=[]
zs=[]
for T in ('int','u32','u16','s16','u64'):
  T_=T.replace('s16','short')
  for e in ('c->b[i] = 0','((u8*)c)[i + 48] = 0','*((u8*)c + i + 48) = 0','((s8*)c)[i + 48] = 0','c->b[i] = c->b[i] ^ c->b[i]','*(&c->b[i]) = 0','((Cx*)((u8*)c + i))->b[0] = 0','((Cx*)(i + (u8*)c))->b[0] = 0','((Cx*)((u32)c + i))->b[0] = 0','((Cx*)(i + (u32)c))->b[0] = 0'):
    zs.append('for (%s i = 0; i < 64; i++) %s;'%(T_,e))
zs+=['{ u32 i = 64; u32 j = 0; while (i--) c->b[j++] = 0; }','{ s8* q = (s8*)c->b; for (u32 i = 0; i < 64; i++) *(i + q) = 0; }','{ Cx& r = *c; for (int i = 0; i < 64; i++) r.b[i] = 0; }','{ int i = 0; while (i < 64) c->b[i++] = 0; }','{ u32 i = 0; while (i < 64) c->b[i++] = 0; }','{ int i = 0; do { c->b[i++] = 0; } while (i < 64); }','for (int i = 0; i < 64; i++) { s8* q = (s8*)c->b + i; *q = 0; }','{ u32 i; for (i = 0; i < 64; i++) { u8* q = &c->b[i]; *q = 0; } }']
for z in zs:
 for d in ('c->done = 1; %s','{ c->done = 1; %s }'):
  s=SA+CX(9)+H4+'extern "C" { static __attribute__((noinline)) void fn(u8* p, Cx* c) { __asm__("" : : "r"(c), "r"(p)); stub_any(); } }\nint f(Cx* c, u8* o) { u8 w[64]; if (!c || !o) return 0x80f00001; if (!c->done) { '
  s+='u32 n = c->len; vz(w, 16); sg(w, c->b, n); w[n] = 0x80; if (n >= 56) { fn((u8*)w, c); vz(w, 16); } %s fn((u8*)w, c); %s } vc(o, c->h, 32); return 0; }'%('for (int i = 0; i < 8; i++) ((u8*)w)[56 + i] = (u8)((c->total << 3) >> (56 - i * 8));',d%z)
  P.append(s)
C('00b8a930','P2CxPh',*P)
P=[]
tt=['{ %s e = (%s)w; for (%s i = 0; i < 8; i++) %s = (%s)((c->total << 3) >> (i * 8)); }'%(a,a,T,e,a[:-1]) for a in ('u8*','s8*','char*') for T in ('int','u32') for e in ('e[i + 56]','(e + i)[56]','*(e + i + 56)','(&e[i])[56]')]
qs=['+'.join(x) for x in itertools.permutations(('(q[3] << 24)','(q[2] << 16)','(q[1] << 8)','q[0]'))]
qs+=['(((((q[3] << 8) + q[2]) << 8) + q[1]) << 8) + q[0]']
F0=lambda t,q,z='sb(c->b, 0, 64);',o='((u32*)o)[i] = Q;': SA+CX(5)+H4+MD+'int f(Cx* c, u8* o) { u8 w[64] __attribute__((aligned(128))); if (!c || !o) return 0x80f00001; if (!c->done) { u32 n = c->len; vz(w, 16); sg(w, c->b, n); w[n] = 0x80; if (n >= 56) { fn(c, w); vz(w, 16); } %s fn(c, w); c->done = 1; %s } for (u32 i = 0; i < 4; i++) { u8* q = (u8*)c + i * 4; %s } return 0; }'%(t,z,o.replace('Q',q))
for t in tt: P.append(F0(t,qs[0]))
for q in qs: P.append(F0(tt[1],q)); P.append(F0(tt[1],q.replace('+','|'))); P.append(F0(tt[1],q,o='u32 v = Q; ((u32*)o)[i] = v;').replace('u8* q =','const u8* q =')); P.append(F0(tt[1],'(u32)'+q.replace('+','+ (u32)')))
C('00b8afdc','P2CxPh',*P)
if __name__=='__main__': main()
