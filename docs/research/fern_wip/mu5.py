import mu4; from mu4 import *
F.clear()
from mam import main
V=[]
GG='struct G { u32 i[35], j[35]; };'
for m in MK[:1]:
  for g2,l in (('struct __attribute__((aligned(256))) G { u32 i[35], j[35]; };','g.j[i]'),('struct __attribute__((aligned(256))) G { u32 i[35], j[35]; };','g.j[(int)i]'),(GG,'((const u32*)&g + i)[35]'),(GG,'lz((const u32*)&g + i)'),(GG,'((const G2*)(g.i + i))->v'),(GG,'((const G2*)((const u32*)&g + i))->v'),(GG,'((const G2*)&g.i[i])->v'),(GG,'((const G2*)&g.i[(int)i])->v')):
    for s in ('inline void Tx::st(u32 i, u32 v) { a[i] = v; mk(@); }\n','inline void Tx::st(u32 i, u32 v) { u32 id = @; a[i] = v; mk(id); }\n'):
      V.append((PX%(m,m)).replace(GG,g2).replace('struct D {','struct G2 { u32 x[35]; u32 v; };\nstatic inline u32 lz(const u32* t) { return t[35]; }\nstruct D {')+s.replace('@',l)+'inline void Tx::s6(u32 v) { a[19] = v; mk(6); }\n')
C('00b78894','PvP1Djjj',*[w+'void f(void*, D* d, u32 i, u32 j, u32 v) { Q* p = &d->p; p->t[i].st(j, v); p->mk(i); }' for w in V])
C('00b7a418','P1Tjjj',*[w+'struct T { char x[96]; D* d; };\nvoid f(T* t, u32 i, u32 j, u32 v) { %s }'%b for w in V for b in ('Q* p = &t->d->p; p->t[i].st(j, v); p->mk(i);','D* d = t->d; Q* p = &d->p; Tx* x = &p->t[i]; x->st(j, v); p->mk(i);')])
P=[]
for ty in ('typedef vector float vf;\n','struct vf { vector float v; };\n','struct vf { union { vector float v; float f[4]; }; };\n'):
 for tt in ('struct %s T { char x[720]; vf c[128]; };'%AL,'struct %s T { char x[720]; struct S { vf c[128]; } s; };'%AL,'struct %s T { char x[720]; vf c[128]; inline void st(u32 i, vf v) { c[i] = v; } };'%AL):
   cc='t->s.c' if 'struct S' in tt else 't->c'
   for l in ('for (u32 i = 0; i < n; i++) CC[s + i] = p[i];','for (u32 i = 0; i < n; i++) CC[h->s + i] = d->p[i];','for (u32 i = 0; i < n; i++, p++) CC[s + i] = *p;','if (n) { u32 i = 0; do { CC[s + i] = p[i]; i++; } while (i < n); }','for (u32 i = 0; i < n; i++) CC[(int)(s + i)] = p[i];'):
    if 'st(' in tt: l=l.replace('CC[s + i] = p[i]','t->st(s + i, p[i])')
    P.append(ty+tt+' struct H { u16 x[3]; u16 n; u32 s; }; struct D { int x; vf* p; };\nvoid f(T* t, H* h, D* d) { u32 n = h->n >> 4; u32 s = h->s; vf* p = d->p; if (s + n <= 127) %s }'%l.replace('CC',cc))
C('00b41b28','P1TP1HP1D',*P)
P=[]
AS=['((a & 255) << 4)','((a << 4) & 0xff0)']; ES=['(e << 31)','((e & 1) << 31)','((e != 0) << 31)','(e ? 0x80000000 : 0)']
for A in AS:
 for E1 in ES:
  for B1 in ('((mx << 7) & 0x7fff80)','((mx & 0xffff) << 7)'):
   for ex in ('%s | (%s | (%s | %s))'%(E1,A,C1,B1),'(%s | (%s | %s)) | %s'%(A,B1,C1,E1),'((%s | %s) | %s) | %s'%(B1,C1,A,E1),'%s | %s | %s | %s'%(E1,C1,B1,A)):
    for w in ('u32* q = p; q[1] = b; q[0] = a; p = q + 2;','u32* q = p; p = q + 2; q[1] = b; q[0] = a;'):
     P.append(CB%('inline void w(u32 a, u32 b) { %s }'%w)+'void f(void*, Cb* c, u32 i, %s e, u32 mn, u32 mx, u32 a) { c->w(((i & 255) * 32 + 6668) | 0x40000, %s); }'%('u32',ex))
C('00b45f44','PvP2Cbjjjjj',*P)
for ty,sg in (('int','i'),('u32','j'),('u8','h'),('bool','b'),('long long','x')):
  C('00b6a984','P1T'+sg,*['extern "C" void fn_00ae99c8(void*, %s);\nstruct T { char x[40]; %s b; };\nvoid f(T* t, %s v) { %s }'%(c2,b2,ty,bd) for c2 in (ty,'long long') for b2 in ('u8','bool') for bd in ('if (t->b == v) return; fn_00ae99c8(t, v); t->b = v;','if (v != t->b) { fn_00ae99c8(t, v); t->b = v; }')])
P=[]
for o in it.permutations(('p->d = d;','p->n = 0;','KK','p->a = a;','p->c = c;','p->e = e;')):
  if o.index('p->a = a;')>o.index('p->c = c;') or o.index('p->c = c;')>o.index('p->e = e;'): continue
  for kk in ('s->k = b + s->k;','u32 k = s->k; s->k = k + b;'):
   P.append('struct N { u32 a, b, c, d, e, f; N* n; }; struct S { int x; u32 b; int y; u32 lo, hi; char z[36]; N* l; u32 k; inline void* al(u32 n) { if (hi - lo < n) return 0; hi -= n; return (char*)b + hi; } };\nvoid f(S* s, u32 a, u32 b, u32 d, u32 c, u32 e, u32 f) { N* p = (N*)s->al(sizeof(N)); p->f = f; p->b = b; s->l->n = p; s->l = p; %s }'%' '.join(o).replace('KK',kk))
C('00b332a4','P1Sjjjjjj',*P)
P=[]
for al in ('static inline void cp(void* d, const void* s, u32 n) { fn_00bc8580(d, s, n & ~15); }\n',):
 for z in ('n * 64 - n * 16','(n << 6) - (n << 4)','n * 48','(n * 4 - n) * 16','(n * 3) << 4','sizeof(M3) * n'):
  for b in ('A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; u32 n = a->n; u32 k = %s; if (n) fn_00bc8580(t->m, a->p, k & ~15);','A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; u32 n = a->n; u32 k = %s; k &= ~15; if (n) fn_00bc8580(t->m, a->p, k);','A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; u32 n = a->n; if (n) { u32 k = %s; k &= ~15; fn_00bc8580(t->m, a->p, k); }','A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; u32 n = a->n; if (n * 48) cp(t->m, a->p, %s);','A* a = &d->a; Sk* s = &t->s; s->n = a->n; s->d = true; int n = a->n; if (n) cp(t->m, a->p, %s);'):
   P.append('extern "C" void* fn_00bc8580(void*, const void*, u32);\n'+al+'struct M3 { float f[12]; }; struct A { M3* p; u32 n; }; struct D { int x[4]; A a; }; struct Sk { char x[2660]; u32 n; char y[14]; bool d; }; struct T { char x[720]; Sk s; char y[312]; char m[3072]; };\nvoid f(T* t, D* d) { %s }'%b%z)
C('00b4130c','P1TP1D',*P)
if __name__=='__main__': main()
