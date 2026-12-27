exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
def A(*a): 
 try: go(*a)
 except Exception as e: print(a[0],'EXC',e)
# 410f8 utf8
h='struct Bs { u32 m_0; int m_4; u32 m_8, m_12; int m_16, m_20, m_24; };\n'
O=[]
for u in ('%s','u8* q; %s'):
 for w in ('((u8*)s->m_12)','((u8*)s->m_12)'):
  O.append((h,'if (s->m_0 != 0xabcdbcba) { s->m_24 = 5; return false; } if (s->m_24) { s->m_24 = 0; return false; }'.replace('s->m_24 = 0; ','')+'' if 0 else 'if (s->m_0 != K) { s->m_24 = 5; return false; } if (s->m_24) { s->m_24 = s->m_24; return false; }'))
O=[]
K=((-21555&0xffff)<<16)|48314
for z in ('if (s->m_24) { s->m_24 = 0; return false; }','if (s->m_24) { s->m_24 = 0; return 0; }'):
 for ret in (1,):
  for en in ('*v & 128','(u8)*v & 128'):
   O.append((h,'if (s->m_0 != %uu) { s->m_24 = 5; return false; } %s if (s->m_8 <= s->m_12 || !s->m_12) { s->m_24 = 2; return false; } if (s->m_8 - s->m_12 <= 1) { s->m_24 = 8; return false; } if (s->m_16 == 1) { if (*v > 0x7ffe) { s->m_24 = 2; return false; } if (*v > 127) { *(u8*)s->m_12 = (*v >> 8) | 128; s->m_12++; } *(u8*)s->m_12 = *v; } else if (s->m_16 == 2) { *v = *(u8*)s->m_12; if (%s) { s->m_12++; *v = (*v << 8) & 0x7f00; *v |= *(u8*)s->m_12; } if (*v > 0x7ffe) { s->m_24 = 2; return false; } } s->m_12++; return true;'%(K,z,en)))
A('00a410f8','Bs* s, u16* v','P2BsPt',O,'bool',1200)
# 41c68 / 42198
gb='struct Bk { void (*m_0)(int, u32); int m_4; u8 m_8; void* m_12; int* m_16; u32 m_20, m_24; void* m_28; Fd* m_32; int m_36; void* m_40; u32 m_44; u8 m_48; int y[5]; void* m_72; };'
O=[]
for gd in ('extern "C" { extern Bk g_015346b8_; }\n','extern "C" { extern Bk g_015346b8_[]; }\n'):
 Gx=lambda s,gd=gd:s.replace('G.','g_015346b8_[0].' if '[]' in gd else 'g_015346b8_.')
 for at in ('int','u32'):
  h='struct Fd { char z[48]; void* m_48; };'+gb+gd+U('00a41c5c','int, u32, u32')
  O.append((h.replace('int* m_16','%s* m_16'%at).replace('(*m_0)(int','(*m_0)(u32').replace('stub_00a41c5c(int','stub_00a41c5c(u32'),Gx('if (!G.m_16) return 5; u32 k = G.m_16[n]; if (k > G.m_24) return 1003; G.m_16[n] = k + 1; u32 r = stub_00a41c5c(k, n, a); if (r) return r; *o = k; if (G.m_0) G.m_0(k, n); return r;')))
  O.append((h.replace('int* m_16','%s* m_16'%at).replace('(*m_0)(int','(*m_0)(u32').replace('stub_00a41c5c(int','stub_00a41c5c(u32'),Gx('u32 r = 5; if (G.m_16) { %s* p = &G.m_16[n]; u32 k = *p; r = 1003; if (k <= G.m_24) { *p = k + 1; r = stub_00a41c5c(k, n, a); if (r == 0) { *o = k; if (G.m_0) G.m_0(k, n); } } } return r;'%at)))
A('00a41c68','u32* o, u32 n, u32 a','Pjjj',O,'u32',1200)
O=[]
for gd in ('extern "C" { extern Bk g_015346b8_; }\n','extern "C" { extern Bk g_015346b8_[]; }\n'):
 Gx=lambda s,gd=gd:s.replace('G.','g_015346b8_[0].' if '[]' in gd else 'g_015346b8_.')
 for pt in ('void*','u32'):
  h='struct Fd { char z[48]; void* m_48; };'+gb+gd+X('int','00a3fc2c',pt)
  F=lambda x:'if (%s) fn_00a3fc2c(%s&%s); '%(x,'(u32)' if pt=='u32' else '',x)
  for lp in ('for (int i = 0; i < 256; i++) { %s }'%F('G.m_32[i].m_48'),):
   O.append((h,Gx('if (!G.m_36) return 1000; if (--G.m_36 == 0) { if (G.m_32) { %s %s } %s%s%s%s G.m_8 = 0; } return 0;'%(lp,F('G.m_32')[len('if (G.m_32) '):],F('G.m_16'),F('G.m_12'),F('G.m_40'),F('G.m_28')))))
   O.append((h,Gx('if (!G.m_36) return 1000; G.m_36--; if (G.m_36) return 0; if (G.m_32) { %s %s } %s%s%s%s G.m_8 = 0; return 0;'%(lp,F('G.m_32')[len('if (G.m_32) '):],F('G.m_16'),F('G.m_12'),F('G.m_40'),F('G.m_28')))))
A('00a42198','','v',O,'u32',1200)
# 437ac strtok
h=X('int','00a43778','const char*')+'extern "C" { extern char* g_01534704_; }\n'
sp='static inline int spn(const char* a, const char* b) { int n; for (n = 0; a[n]; n++) { const char* p = b; while (*p) { if (*p == a[n]) goto nx; p++; } break; nx:; } return n; }\n'
pb='static inline char* pbrk(char* a, const char* b) { for (; *a; a++) { const char* p = b; while (*p) { if (*p++ == *a) return a; } } return 0; }\n'
O=[(h+sp+pb,'if (!s) s = g_01534704_; s += spn(s, d); if (!*s) { g_01534704_ = s; return 0; } char* e = pbrk(s, d); if (e) { *e = 0; g_01534704_ = e + 1; } else { g_01534704_ = s + fn_00a43778(s); } return s;')]
A('00a437ac','char* s, const char* d','PcPKc',O,'char*',1200)
# 463cc
h='struct T16 { int v[4]; }; struct Rr { int m_0, m_4, m_8, m_12; int m_16[4]; int m_32[2]; char m_40[72]; char m_112[32]; int m_144; };\n'
O=[]
for vt in ('int','void'):
 hh_=h+U('00a4163c','void*, int*',vt)+U('00a4635c','void*, int*')+U('00a46304','void*, int*')+U('00a41278','void*, char*, int',vt)
 hh_=hh_.replace('static void','static void')
 if vt=='void': hh_=h+stub('void','stub_00a4163c','void*, int*')+U('00a4635c','void*, int*')+U('00a46304','void*, int*')+stub('void','stub_00a41278','void*, char*, int')
 B='stub_00a4163c(b, &r->m_0); stub_00a4163c(b, &r->m_4); stub_00a4163c(b, &r->m_8); stub_00a4163c(b, &r->m_12); '
 E='stub_00a41278(b, r->m_40, 72); stub_00a41278(b, r->m_112, 32); stub_00a4163c(b, &r->m_144); '
 O.append((hh_,B+'u32 e = stub_00a4635c(b, r->m_16); if (e) return e; u32 f = stub_00a46304(b, r->m_32); if (f) return f; '+E+'return 0;'))
 O.append((hh_,B+'u32 e = stub_00a4635c(b, r->m_16); if (e == 0) { u32 f = stub_00a46304(b, r->m_32); if (f) return f; '+E+'} return e;'))
A('00a463cc','void* b, Rr* r','PvP2Rr',O,'u32',1200)
