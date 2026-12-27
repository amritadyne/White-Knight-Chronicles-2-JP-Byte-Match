import os
s=open(os.environ['S']+'/u2/zq1.py').read(); exec(s[:s.index("# 332d8")])
PU=['struct Pp { int a, b; };\n','struct Pp { union { struct { int a, b; }; int v[2]; u8 c[8]; }; };\n','struct Pp { u8 c[8]; };\n','struct Pp { int v[2]; };\n']
exec(s[s.index("h='struct Pt"):s.index("# 31e14")].replace("A('00a332d8'","0 and A('00a332d8'"))
O2=[]
import re
for a,b in O[1::2]:
 for pu in PU:
  for cv in ('*(u64*)&id','id.v_'):
   if cv=='id.v_': continue
   b2=re.sub(r'\bid\b',cv,b); O2.append((pu+a,b2)); O2.append((pu+a,b2.replace('b->m_0[b->m_68].b = 2;','b->m_0[b->m_68].b = 2;').replace('u8 hd[2]; hd[0] = t; hd[1] = k;','u8 hd[2]; hd[0] = t; hd[1] = k;')))
A('00a332d8','Pp id, u32 p, u32 t, u32 k, Bf* b','2PpjjjP2Bf',O2,'u32',900)
exec(s[s.index("h='struct Cx { char z[1092]"):s.index("O=[]\nfor ct in")])
O=[]
for pu in PU[:2]:
 for ag in ('u8','u32'):
  for ct in ('u32','int'):
   hh_=pu+h+stub('void','stub_00a37828','Cx*, %s, u64, %s'%(ag,ct))
   for e in ('int q = g_014313c0_->m_20; if (q == 0) q = p; stub_00a37828(c, m->m_1, *(u64*)&i, q); return 76;',):
    for pre in ('int p = 0; Pp i; i.a = m->m_4; i.b = m->m_8; Gv* g = g_01531668_; if (g) p = g->m_216;','int p = 0; Pp i; i.a = m->m_4; i.b = m->m_8; if (g_01531668_) p = g_01531668_->m_216;','int p = 0; Pp i = *(const Pp*)&m->m_4; if (g_01531668_) p = g_01531668_->m_216;'):
     O.append((hh_,'if (!c) return -1; %s if (c->m_1092 != 2 && g_01534420_) g_01534420_->m_24(c->m_1096 & 0x3fffffff, m->m_1, 1536, m->m_12); %s'%(pre,e)))
A('00a38cd0','Cx* c, int, int, const Mg* m','P2CxiiPK2Mg',O,'int',900)
exec(s[s.index("h='struct Ad { int m_0;"):s.index("O=[]\nfor f in ('fn")])
O=[]
for f in ('fn_00a3cfac','stub_00a3cfac'):
 for q in ('const Ad* b = a;','const u8* q = a->m_4;'):
  s8=('b->m_4[%d]' if 'Ad' in q else 'q[%d]')
  cp=' '.join('((u8*)&i)[%d] = %s;'%(k,s8%k) for k in range(4))
  for sw in (0,1):
   for z in ('*(u64*)&i = 0;','i.a = 0; i.b = 0;'):
    c3='%s(&i, a->m_4); r = g_01531668_->m_152(g_014313c0_->m_8, *(u64*)&i, p);'%f
    c8='%s %s g_01531668_->m_152(g_014313c0_->m_8, *(u64*)&i, p); %s r = g_01531668_->m_152(g_014313c0_->m_8, *(u64*)&i, p);'%(z,cp,cp)
    bd='switch (a->m_0) { case 3: { %s break; } case 8: { %s break; } default: r = 2; }'%(c3,c8) if sw else 'r = 2; if (a->m_0 == 3) { %s } else if (a->m_0 == 8) { %s }'%(c3,c8)
    O.append((PU[0]+h.replace('char m_4[16]','u8 m_4[16]'),'if (!a) return 3; Pp i; u32 r = 0; if (g_01531688_[0] && g_01531668_) { u32 p = a->m_20; %s %s } return stub_00a2e6f8(r);'%(q,bd)))
A('00a31e14','const Ad* a','PK2Ad',O,'u32',1500)
