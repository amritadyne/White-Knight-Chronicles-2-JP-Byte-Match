import bat
from rf1 import *
s=open(S+'/keep/cv_00a3224c.cpp').read()
o='fn_00a3cf08(&g_01531688_.m_1668[i], s->m_0[i].b | ((u64)s->m_0[i].a << 32));'; assert o in s
s=s.replace('const Cx* s = (const Cx*)s_c; ','').replace('s->m_1','((const Cx*)s_c)->m_1')
V=[]
s=s.replace('((const Cx*)s_c)','s_c'); s='\n'.join(l for l in s.split('\n') if 'inline u64 m' not in l)
s=s.replace('struct Cx {','typedef u64 __attribute__((aligned(4))) ua; struct __attribute__((packed)) Pk { u64 v; }; struct __attribute__((packed, aligned(4))) Pj { u64 v; }; struct Cx {',1)
print(s.count('Pr m_0[16];'))
for sg in ('const Cx* s_c','volatile Cx* s_c','Cx* s_c'):
 for d,e in (('ua m_0[16];','s_c->m_0[i]'),('Pk m_0[16];','s_c->m_0[i].v'),('Pj m_0[16];','s_c->m_0[i].v'),('u64 m_0[16] __attribute__((packed));','s_c->m_0[i]'),('u32 m_0[32];','*(const ua*)&s_c->m_0[i * 2]'),('u32 m_0[32];','((const Pj*)s_c->m_0)[i].v'),('u32 m_0[32];','((const ua*)s_c->m_0)[i]'),('u8 m_0[128];','((const Pj*)s_c->m_0)[i].v')):
  for pk in ('','p'):
     v=s.replace('Pr m_0[16];',d).replace('volatile Cx* s_c',sg).replace(o,'fn_00a3cf08(&g_01531688_.m_1668[i], %s);'%e)
     if pk: v=v.replace('u32 m_128, m_132; };','u32 m_128, m_132; } __attribute__((packed, aligned(4)));')
     if 'volatile' in sg: v=v.replace('const ua*','const volatile ua*').replace('const Pj*','const volatile Pj*')
     V.append(v)
r,D=bat.score('00a3224c',V,fl=['-O2']); print(r); i=r.index(min(r)); bat.show('00a3224c',D[i],900); print(V[i][-700:])
if min(r)==0: open(S+'/gm/u2_00a3224c.cpp','w').write(V[i])
B=V[0]
W=[B]
for a in ('volatile Cx* q','const volatile Cx* q','Cx* q','void* q','u32 q'):
  W.append(B.replace('const Cx* s_c)',a+')').replace('fn_00bc80a0(g_','const Cx* s_c = (const Cx*)q; fn_00bc80a0(g_',1))
W+=[w.replace('g_01531688_.m_1408, 0, 256); ','g_01531688_.m_1408, 0, 256); Gs* g = &g_01531688_; ').replace('&g_01531688_.m_1668[i]','&g->m_1668[i]') for w in W]
W+=[w.replace('g_01531688_.m_1924 =','{ Gs* k = &g_01531688_; k->m_1924 =') .replace('g_01531688_.m_1928 =','k->m_1928 =').replace('m_1664 = 0; }','m_1664 = 0; } }') for w in W]
W+=[w.replace('for (int i = 0;','int i; for (i = 0;') for w in W]
W+=[w.replace('Gs g_01531688_ = {1};',d) for w in W for d in ('extern Gs g_01531688_;','static Gs g_01531688_ = {1};','Gs g_01531688_;')]
W+=[w.replace('fn_00a3cf08(E16*, u64);','fn_00a3cf08(E16*, u64) throw();') for w in W[:24]]
r,D=bat.score('00a3224c',W,fl=['-O2']); print(sorted(r)[:20]); i=r.index(min(r)); bat.show('00a3224c',D[i],900); print(W[i][-700:])
if min(r)==0: open(S+'/gm/u2_00a3224c.cpp','w').write(W[i])
else: open(S+'/keep/zz_00a3224c.cpp','w').write(W[i])
