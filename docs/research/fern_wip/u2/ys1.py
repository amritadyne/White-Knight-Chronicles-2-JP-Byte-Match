exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
AL='struct Al { virtual void* v0(u32, u32, u32, u32); virtual void v4(void*, u32, u32, u32); }; struct Ap { u32 a[2]; Al* m_8; u32 m_12; void (*m_16)(void*, void*, u32); u32 m_20, m_24; }; extern Ap g_0141c5d8_;\n'
SL='struct Sl { void* m_0; int m_4; int m_8; int m_12; u8 m_16; int m_20, m_24, m_28; }; struct Da { char z[328]; char m_328[40]; char m_368[24]; u32 m_392; Sl m_396[3]; }; extern "C" { void fn_00ae00d0(void*, void*, s64); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfc28(void*); }\n'
C='Em_0 && Em_4 == a && Em_20 == b && Em_24 == c && Em_28 == d && Em_16 == k'
O=[]
for u in ('Sl* e = &p->m_396[i];',''):
 E='e->' if u else 'p->m_396[i].'
 O.append((SL,('for (;;) { int i; for (i = 0; i < 3; i++) { %s if (CC) { if (Em_12) break; Em_8++; return Em_0; } } if (i == 3) return 0; fn_00ae00d0(p->m_368, p->m_328, 0); }'%u).replace('CC',C).replace('Em_',E+'m_')))
 O.append((SL,('l: for (int i = 0; i < 3; i++) { %s if (CC) { if (Em_12) { fn_00ae00d0(p->m_368, p->m_328, 0); goto l; } Em_8++; return Em_0; } } return 0;'%u).replace('CC',C).replace('Em_',E+'m_')))
 O.append((SL,('for (int i = 0; i < 3; i++) { %s if (CC) { if (Em_12) { fn_00ae00d0(p->m_368, p->m_328, 0); i = -1; continue; } Em_8++; return Em_0; } } return 0;'%u).replace('CC',C).replace('Em_',E+'m_')))
A('00abf6c4','Da* p, int k, int a, int b, int c, int d','P2Daiiiii',O,'void*',900)
O=[]
for u in ('Sl* e = &p->m_396[i];',''):
 E='e->' if u else 'p->m_396[i].'
 for y in ('Em_20 = 0; Em_0 = 0;','Em_0 = 0; Em_20 = 0;'):
  O.append((AL+SL,('fn_00adfe40(p->m_328); for (int i = 0; i < 3; i++) { %s if (Em_0) g_0141c5d8_.m_8->v4(Em_0, p->m_392 | 0x10640100, 0, 0); %s } fn_00adfd88(p->m_328);'%(u,y)).replace('Em_',E+'m_')))
A('00ac076c','Da* p','P2Da',O,'void',900)
A('00ac0974','Da* p, int a','P2Dai',[(SL,'fn_00adfe40(p->m_328); for (int i = 0; i < 3; i++) if (p->m_396[i].m_20 == a) p->m_396[i].m_20 = 0; fn_00adfd88(p->m_328);')],'void',900)
O=[]
for t in ('u8 k','bool k'):
 O.append((SL,'if (!q) return; fn_00adfe40(p->m_328); for (int i = 0; i < 3; i++) { if (p->m_396[i].m_0 == q) { if (p->m_396[i].m_12) p->m_396[i].m_12--; else p->m_396[i].m_8--; if (!k) p->m_396[i].m_20 = 0; fn_00adfc28(p->m_368); break; } } fn_00adfd88(p->m_328);'))
 break
A('00ac0a48','Da* p, void* q, u8 k','P2DaPvh',O,'void',900)
pl='struct Pl { Al* a; u32 m_4; u32* m_8; u32 m_12[4]; u32* m_28; u32 m_32, m_36; }; struct Lc { u32 m_0; u8 m_4; char z[295]; }; struct Da; typedef void (*Fp)(Da*); struct Vt { Fp f[8]; }; struct Da { const Vt* vt; char z[148]; char m_152[24]; char m_176[64]; void* m_240; int m_244; char y[68]; int m_316; int x; char w[4]; char m_328[40]; char m_368[24]; int m_392; char v[96]; Pl m_492; u32 pad; char m_536[40]; Lc m_576[8]; };\n'
h=AL+pl+'extern "C" { extern const Vt g_01365f98_; void fn_00adfefc(void*); void fn_00adf080(void*); void fn_00ae04ec(void*); void fn_00ab6ca0(void*, u32, u32); }\nstatic inline void dp(Pl* q) { q->m_36 = 0; if (q->m_28 != q->m_8) q->a->v4(q->m_28, q->m_4, 0, 0); }\nstatic inline void dp2(Pl* q) { q->m_36 = 0; if (q->m_8 != q->m_28) q->a->v4(q->m_28, q->m_4, 0, 0); }\n'
O=[];Q=[]
for x in ('stub','fn'):
 h1=h+(''.join(stub('void','stub_'+a,'Da*') for a in ('00ac0860','00ac076c')))+(stub('void','stub_00ac93f0','Da*') if x=='stub' else 'extern "C" void fn_00ac93f0(Da*);\n')
 for dn in ('dp','dp2'):
  b='p->vt = &g_01365f98_; stub_00ac0860(p); stub_00ac076c(p); p->vt->f[7](p); fn_00adfefc(p->m_536); %s(&p->m_492); fn_00adf080(p->m_368); fn_00adfefc(p->m_328); fn_00adfefc(p->m_176); fn_00ae04ec(p->m_152); %s_00ac93f0(p);'%(dn,x)
  O.append((h1,b)); Q.append((h1,b+' fn_00ab6ca0(p, 0x10000100, 3);'))
A('00ac15ec','Da* p','P2Da',O,'void',900)
A('00ac185c','Da* p','P2Da',O,'void',300)
A('00ac1718','Da* p','P2Da',Q,'void',300)
