exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
MEM='extern "C" { void* memset(void*, int, unsigned int); void* memcpy(void*, const void*, unsigned int); }\n'
E=U('00a2e6f8','u32')
# 332d8
h='struct Pt { u32 a; u32 b; }; struct Bf { Pt m_0[8]; u32 m_64; int m_68; }; struct Gp { char z[8]; %s m_8; }; struct Gv { char z[80]; u32 (*m_80)(%s, int, u64, u32, Bf*); }; extern "C" { extern Gv* g_01531668_; extern Gp* g_014313c0_; }\n'+E+U('00a3ce2c','u64','int')
O=[]
for t in ('u32',):
 for cn in ('Bf* x = b;',):
  for ty in ('if (t > 5 || k > 255 || !b || !b->m_64) return 3;','if (t > 5) return 3; if (k > 255) return 3; if (!b) return 3; if (!b->m_64) return 3;'):
   for ad in ('b->m_0[b->m_68].a = (u32)hd; b->m_0[b->m_68].b = 2; b->m_64 += 2; b->m_68++;','int i = b->m_68; b->m_0[i].a = (u32)hd; b->m_0[i].b = 2; b->m_64 += 2; b->m_68++;'):
    for od in ('u32 r = g_01531668_->m_80(g_014313c0_->m_8, 0, id, p, b); b->m_68--; b->m_64 -= b->m_0[b->m_68].b; return stub_00a2e6f8(r);',):
     O.append((h%(t,t),'%s if (b->m_64 > 1398) return 26; if (stub_00a3ce2c(id)) return 3; u8 hd[2]; hd[0] = t; hd[1] = k; if (b->m_68 <= 7) { %s } %s'%(ty,ad,od)))
A('00a332d8','u64 id, u32 p, u32 t, u32 k, Bf* b','yjjjP2Bf',O,'u32',900)
# 31e14
h='struct Ad { int m_0; char m_4[16]; u32 m_20; }; struct Gp { char z[8]; u32 m_8; }; struct Gv { char z[152]; u32 (*m_152)(u32, u64, u32); }; extern "C" { extern int g_01531688_[]; extern Gv* g_01531668_; extern Gp* g_014313c0_; }\n'+E+X('void','00a3cfac','void*, const void*')+stub('void','stub_00a3cfac','void*, const void*')
O=[]
for f in ('fn_00a3cfac','stub_00a3cfac'):
 for u in ('union { u64 v; u8 b[8]; } i;','u64 v; u8* b = (u8*)&v;'):
  iv='i.v' if 'union' in u else 'v'; ib='i.b' if 'union' in u else 'b'
  cp=' '.join('%s[%d] = a->m_4[%d];'%(ib,k,k) for k in range(4))
  for sw in (0,1):
   c3='%s(&%s, a->m_4); r = g_01531668_->m_152(g_014313c0_->m_8, %s, p);'%(f,iv,iv)
   c8='%s = 0; %s g_01531668_->m_152(g_014313c0_->m_8, %s, p); %s r = g_01531668_->m_152(g_014313c0_->m_8, %s, p);'%(iv,cp,iv,cp,iv)
   bd='switch (a->m_0) { case 3: { %s break; } case 8: { %s break; } default: r = 2; }'%(c3,c8) if sw else 'r = 2; if (a->m_0 == 3) { %s } else if (a->m_0 == 8) { %s }'%(c3,c8)
   O.append((h,'if (!a) return 3; %s u32 r = 0; if (g_01531688_[0] && g_01531668_) { u32 p = a->m_20; %s } return stub_00a2e6f8(r);'%(u,bd)))
A('00a31e14','const Ad* a','PK2Ad',O,'u32',900)
# 38cd0
h='struct Cx { char z[1092]; int m_1092; u32 m_1096; }; struct Mg { char m_0; u8 m_1; short y; int m_4, m_8; char m_12[4]; }; struct Gv { char z[216]; int m_216; }; struct Gs { char z[24]; void (*m_24)(u64, int, int, const char*); }; struct Gp { char z[20]; int m_20; }; struct A2 { int a, b; }; extern "C" { extern Gv* g_01531668_; extern Gs* g_01534420_; extern Gp* g_014313c0_; }\n'
O=[]
for ct in ('u32','int'):
 for i2 in ('A2','u64'):
  for ag in ('u8','u32'):
   hh_=h+stub('void','stub_00a37828','Cx*, %s, %s, %s'%(ag,i2,ct))
   d='A2 i; i.a = m->m_4; i.b = m->m_8;' if i2=='A2' else 'union { A2 s; u64 v; } i; i.s.a = m->m_4; i.s.b = m->m_8;'
   O.append((hh_,'if (!c) return -1; int p = 0; %s if (g_01531668_) p = g_01531668_->m_216; if (c->m_1092 != 2 && g_01534420_) g_01534420_->m_24(c->m_1096 & 0x3fffffff, m->m_1, 1536, m->m_12); int q = g_014313c0_->m_20; stub_00a37828(c, m->m_1, %s, q ? q : p); return 76;'%(d,'i' if i2=='A2' else 'i.v')))
   O.append((hh_,'if (!c) return -1; int p = 0; %s if (g_01531668_) p = g_01531668_->m_216; if (c->m_1092 != 2 && g_01534420_) g_01534420_->m_24(c->m_1096 & 0x3fffffff, m->m_1, 1536, m->m_12); int q = g_014313c0_->m_20; if (q == 0) q = p; stub_00a37828(c, m->m_1, %s, q); return 76;'%(d,'i' if i2=='A2' else 'i.v')))
for s in ('Cx* c, int, int, const Mg* m',): A('00a38cd0',s,'P2CxiiPK2Mg',O,'int',900)
