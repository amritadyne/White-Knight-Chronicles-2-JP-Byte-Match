from alt import *
import bat
s=src('00b076a4'); V=[]
for ty in ('u32','char*','int*'):
 for lp in ('u32 n = 0; GP q = (GP)p->m_8; top: { fn_0105af08((void*)q, 0); u8 b = p->m_48; fn_0105af28((void*)q); if (b) { g_01550424_.c = fn_01058d68(); slp(50); n++; if (n >= 20000) { fn_0105aba8(g_01550424_.c->get, &g_01550424_.g); fn_0105aba8(g_01550424_.c->put, &g_01550424_.p); if (n == 20000) { fn_00bcc1d0("get=%u(%u) ", g_01550424_.g, g_01550424_.c->get); fn_00bcc1d0("put=%u(%u)\\n", g_01550424_.p, g_01550424_.c->put); fn_00b78678(); fn_00b795c8(); } } goto top; } }',):
  for gd in ('extern Gg g_01550424_;','Gg g_01550424_ = {0};'):
   i=s.index('\nvoid f('); z=s[:i].replace('extern Gg g_01550424_;',gd)
   V.append(z+'\nvoid f(Th* p) { %s }\n// as ._Z1fP2Th 00b076a4\n'%lp.replace('GP',ty))
run('00b076a4',V,900)
s=src('00af875c'); V=[]; i=s.index('\nvoid f('); pre=s[:i]
hh='\n#include <altivec.h>\nstruct Vx { float f[4]; };\n'
LV='__builtin_altivec_stvx((__vector signed int)__builtin_altivec_lvx(%s, (void*)%s), %s, (void*)%s);'
v1=[('0','&r->v[0]','0','&q->v[0]'),('16','&r->v[0]','0','&q->v[1]'),('0','&r->v[2]','0','&q->v[2]')]
for nn in ('for (u32 i = 0; i != (u32)s->m_4; i++) { %s }','int k = s->m_4; for (int i = 0; i != k; i++) { %s }'):
 for w in ('It3* q = (It3*)a->p + i; const It3* r = (const It3*)s->m_8 + i; ','It3* q = &((It3*)a->p)[i]; const It3* r = &((const It3*)s->m_8)[i]; '):
  A_='q->a = r->a; q->b = r->b; '; B_=' '.join(LV%x for x in v1); C_=' '.join(LV%x for x in v1).replace('lvx(16, (void*)&r->v[0])','lvx(0, (void*)&r->v[1])')
  for b in (A_+B_,A_+C_,B_+A_,C_+A_,'*q = *r;'):
   V.append(pre+'\nstruct Vx { float f[4]; Vx& operator=(const Vx& o) { __builtin_altivec_stvx((__vector signed int)__builtin_altivec_lvx(0, (void*)&o), 0, (void*)this); return *this; } }; struct It3 { int a, b; int pad[2]; Vx v[3]; };\nvoid f(Ds* d, const Src* s) { int n = s->m_4; if (n == 0) return; Arr* a = &d->m_280; al(a, n); %s }\n// as ._Z1fP2DsPK3Src 00af875c\n'%(nn%(w+b)))
run('00af875c',V,1100)
