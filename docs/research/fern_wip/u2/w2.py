exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
import random; random.seed(3)
W1=open(S+'/u2/w1.py').read(); TR='__asm__ volatile ("tw 31,1,1");'
def seg(a,b): i=W1.index(a); return W1[i:W1.index(b,i)]
H='struct T20 { int a, b, c, d, e; }; struct Tn { u32 m_0; u32 m_4; }; extern "C" { u8* fn_00b2efc0(void*); u8* fn_00b2efcc(void*); }\nstruct Nm { int z; u32 m_4; Tn* tn(u8* b) { return (Tn*)(b + m_4); } bool pos(u32 i) { u8* b = fn_00b2efc0(this); Tn* t = (Tn*)(b + m_4); bool r = false; if (t->m_0 > i) { T20* a = (T20*)(b + t->m_4); r = a[i].a > 0; } return r; } void set(u32 i, u32 v) { u8* b = fn_00b2efcc(this); Tn* t = (Tn*)(b + m_4); if (t->m_0 > i) { T20* a = (T20*)(b + t->m_4); a[i].a = v; } } };\nstruct Ob { char z[8]; Nm m_8; };\n'
E('00b26048','Ob* p, u32 i','P2Obj',['return p->m_8.pos(i);'],'bool')
E('00b25fc0','Ob* p, u32 i, u8 v','P2Objh',['p->m_8.set(i, v);'])
exec(seg("CX='struct Cx","E('00b45b80'").replace('extern const u16 g_011be370_[]; struct Hf { u16 v[15]; u16 w[1]; };','struct Hf { u16 v[15]; u16 w[1]; }; extern const Hf g_011be370_;'))
E('00b45c4c','Rs* p, Cx* c, S8* s','P2RsP2CxP2S8',['if (p->m_50 == s->a) return; p->m_50 = s->a; %s a = g_011be370_.w[s->c[0]], b = g_011be370_.w[s->c[1]]; u32* q = c->m_8; q[0] = 0x40320; q[1] = a | (b << 16); c->m_8 = q + 2;'%t for t in ('u16','u32')])
E('00b45b80','Rs* p, Cx* c, S8* s','P2RsP2CxP2S8',['if (p->m_52 == s->m_0) return; p->m_52 = s->m_0; %s u32* q = c->m_8; q[0] = 0x80308; q[1] = a | 512; q[2] = b; c->m_8 = q + 3;'%t for t in ('u16 a = s->a, b = s->b;','u16 a = s->a; u16 b = s->b;','const u16 a = s->a; const u32 b = s->b;','u32 b = s->b; u32 a = s->a;')]+['u32 v = s->m_0; if (p->m_52 == v) return; p->m_52 = v; u16 a = s->a, b = s->b; u32* q = c->m_8; q[0] = 0x80308; q[1] = a | 512; q[2] = b; c->m_8 = q + 3;','if (p->m_52 != s->m_0) { p->m_52 = s->m_0; u16 a = s->a | 512, b = s->b; u32* q = c->m_8; q[0] = 0x80308; q[1] = a; q[2] = b; c->m_8 = q + 3; }'])
E('00b45f44','void* p, Cx* c, u8 a, u32 b, u32 d, u16 e, u8 f','PvP2Cxhjjth',['u32* q = c->m_8; q[0] = %s; q[1] = %s; c->m_8 = q + 2;'%(x,y) for x in ('0x41a0c + a * 32','(a * 32 + 0x1a0c) | 0x40000') for y in ('(e << 7) | (d << 19) | (f << 4) | (b << 31)','(b << 31) | (d << 19) | (e << 7) | (f << 4)','(d << 19) | (e << 7) | (f << 4) | (b << 31)')])
H='struct P6 { char z[40]; u8 m_40; }; extern "C" void fn_00ae99c8(P6*);\n'
for t,m in (('int','i'),('u32','j'),('const int','i')): E('00b6a984','P6* p, %s v'%t,'P2P6'+m,['if (p->m_40 == v) return; fn_00ae99c8(p); p->m_40 = v;','if ((%s)p->m_40 != v) { fn_00ae99c8(p); p->m_40 = (u8)v; }'%t])
H='struct Lh { char z[16]; u32 m_16; char y[20]; u32 m_40; u32 al(u32 n, u32 a) { u32 c = (m_40 + a - 1) & -a; m_40 = c + n; return c; } u32 al2(u32 b, u32 n, u32 a) { u32 c = (b + a - 1) & -a; m_40 = c + n; return c; } };\n'
E('00b6b5d0','Lh* p, u32 n, u32 a','P2Lhjj',['if (p->m_40 == 0) { p->m_40 = p->m_16; return p->al(n, a); } return p->al(n, a);','if (p->m_40) return p->al(n, a); p->m_40 = p->m_16; return p->al(n, a);','u32 b = p->m_40; if (b == 0) { b = p->m_16; p->m_40 = b; } return p->al2(b, n, a);','if (__builtin_expect(!p->m_40, 1)) p->m_40 = p->m_16; return p->al(n, a);'],'u32')
H=seg("H='#include <altivec.h>\\n#define V4 __vector float\\nstruct M4","\nfor a,m")[3:-1].encode().decode('unicode_escape')+'struct Sx { char z[2656]; u8 m_2656; char y[19]; u8 m_2676; }; static inline Sx* sx(void* p) { return (Sx*)((char*)p + 720); }\nstatic inline void da(Sx* s) { s->m_2676 = 1; } static inline void db(Sx* s) { s->m_2656 = 1; } static inline void dd(Sx* s) { s->m_2676 = 1; s->m_2656 = 1; }\n'
for a,m in (('00b426f8','m_3600'),('00b42744','m_3536')):
  E(a,'R2* p, void* q, A5* s','P2R2PvP2A5',[x%m for x in ('M4* t = &p->%s; V4 d = s->m_4->v[3]; V4 a = s->m_4->v[0]; V4 b = s->m_4->v[1], c = s->m_4->v[2]; t->v[3] = d; t->v[0] = a; t->v[1] = b; t->v[2] = c; Sx* x = sx(p); da(x); db(x);','p->%s = *s->m_4; dd(sx(p));','Sx* x = sx(p); M4* t = &p->%s; const M4* m = s->m_4; V4 a = m->v[0], b = m->v[1], c = m->v[2], d = m->v[3]; da(x); t->v[0] = a; t->v[1] = b; t->v[2] = c; t->v[3] = d; db(x);')])
H='struct M8 { char z[44]; u32 m_44; char y[12]; void* m_60; long long m_64; int x; int m_76; }; extern "C" void* memset(void*, int, unsigned long) __asm__("fn_00bc80a0");\n'
E('00b329e8','M8* p','P2M8',['memset(p, 255, 88); '+' '.join(x) for x in itertools.permutations(('p->m_60 = 0;','p->m_64 = 0;','p->m_44 = 0x80000000;','p->m_76 = 0;'))])
exec(seg("H='struct Q7","Ord="))
X=['q->m[5] = f;','q->m[1] = b;','p->m_56->m_24 = q; p->m_56 = q;','p->m_60 += b;','q->m[3] = c;','q->m_24 = 0;','q->m[0] = a;','q->m[2] = d;','q->m[4] = e;']
O=set()
while len(O)<400:
  y=X[:]; k=random.randrange(1,4)
  for _ in range(k): i=random.randrange(9); v=y.pop(i); y.insert(random.randrange(9),v)
  O.add('Q7* q = al(p); '+' '.join(y))
E('00b332a4','Pl* p, u32 a, u32 b, u32 c, u32 d, u32 e, u32 f','P2Pljjjjjj',sorted(O))
H='struct E12 { u32 m_0; int m_4; u8 m_8; }; struct Pk { int m_0; u32 m_4, m_8, m_12; u8 m_16; };\n'+stub('void','stub_00b32aec','Pk*, u32')
W=('p->m_8 = a;','p->m_4 = a;','p->m_16 = 0;','p->m_0 = n;','p->m_12 = b;')
O=[]
for w in list(itertools.permutations(W))[:8]:
  for l in ('for (u32 i = 0; i < n; i++) { E12* e = &((E12*)o)[i]; e->m_0 = q; e->m_4 = 0; e->m_8 = 0; q += b; }',):
    for c in ('o + c < a + b + b * (n - 1)','o + c < b + a + (n - 1) * b','o + c < (n - 1) * b + a + b','o + c < (n - 1) * b + (b + a)'):
      O.append(' '.join(w)+' u32 o = a; a += (n * 12 + 127) & ~127; u32 q = a; '+l+' if (%s) { %s } stub_00b32aec(p, n);'%(c,TR))
E('00b34024','Pk* p, u32 a, u32 b, u32 n, u32 c','P2Pkjjjj',O)
H=seg("H='struct Sb { char z[44]","\nO=")[3:-1].encode().decode('unicode_escape')
O=['Mu* m = &g_01550498_.m_1864; m->lock(); Sb* q = p; if (!fn_00b31d50(p->m_44)) { fn_00bcdc80("global SharedBuffer object!!! "); %s } fn_00b3227c(q); m->unlock();'%TR,'fn_0105af08(&g_01550498_.m_1864, 0); if (!fn_00b31d50(p->m_44)) { fn_00bcdc80("global SharedBuffer object!!! "); %s } fn_00b3227c(p); fn_0105af28(&g_01550498_.m_1864);'%TR]
E('00b2f3c0','Sb* p','P2Sb',O); H=H.replace('void fn_00b3227c(Sb*);','void fn_00b3227c(Sb&);'); E('00b2f3c0','Sb& p','R2Sb',[o.replace('Sb* q = p;','').replace('(q)','(p)').replace('p->','p.') for o in O])
H=H.replace('; Gb g_','; extern Gb g_').replace('{ fn_0105af08(this, 0); }','{ fn_0105af08(this, 0); }'); E('00b2f3c0','Sb& p','R2Sb',[o.replace('Sb* q = p;','').replace('(q)','(p)').replace('p->','p.') for o in O])
