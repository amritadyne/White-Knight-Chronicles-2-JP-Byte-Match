exec(open(__import__('os').environ['S']+'/u2/base6.py').read())
T='P'
H=''
for a,ty,o in (('00a40210','int',(0,8,16,24)),('00a402a4','u32',(0,8,16,24)),('00a40494','int',(24,16,8,0))):
  m='i' if ty=='int' else 'j'
  w=['*%s = v%s;'%(x,' >> %d'%k if k else '') for x,k in zip(('p++','p++','p++','p'),o)]
  E(a,'u8* p, %s v'%ty,'Ph'+m,['int r = 2; if (p) { %s r = 0; } return r & 2;'%' '.join(w),'if (!p) return 2; %s return 0;'%' '.join(w),'if (!p) return (u32)2 & 2; %s return 0;'%' '.join(w)],'int')
  E(a,'u8* p, %s v'%ty,'Ph'+m,['int r = 2; if (p) { %s r = 0; } return r & 2;'%' '.join(w),'if (!p) return 2; %s return 0;'%' '.join(w)],'u32')
B='*o = *p++; *o |= (u32)*p++ << 8; *o |= (u32)*p++ << 16; *o |= (u32)*p << 24;'
E('00a40248','const u8* p, u32* o','PKhPj',['u32 r = 2; if (__builtin_expect(p != 0, 1) && o) { %s r = 0; } return r & 2;'%B,'u32 r = 2; if (p && o) { %s r = 0; } return r & 2;'%B,'if (!p || !o) return 2; %s return 0;'%B],'u32')
W=['o[0] = v; o[1] = v >> 8; o[2] = v >> 16; o[3] = v >> 24;','o[3] = v >> 24; o[2] = v >> 16; o[1] = v >> 8; o[0] = v;']
E('00a40338','const u32* p, u8* o, u32 n','PKjPhj',['while (n >= 4) { u32 v = *p++; %s o += 4; n -= 4; }'%w for w in W]+['for (; n >= 4; n -= 4, p++, o += 4) { u32 v = *p; %s }'%w for w in W])
R='*o = p[0] | (p[1] << 8) | (p[2] << 16) | (p[3] << 24);'
E('00a40384','const u8* p, u32* o, u32 n','PKhPjj',['while (n >= 4) { %s p += 4; o++; n -= 4; }'%R,'for (; n >= 4; n -= 4, p += 4, o++) %s'%R,'while (n >= 4) { %s p += 4; o++; n -= 4; }'%R.replace('(p[','((u32)p[')])
H='extern u32 g_0141abd4_[]; struct Mt { u32 m[624]; int n; char z[4]; }; extern Mt g_0141abd4x_;\n'
for G in ('g_0141abd4x_',):
 E('00a405f8','const u32* k, u32 n','PKjj',['if (n > 623) n = 623; Mt* t = &g_0141abd4x_; t->n = 623; u32 v = -1; t->m[0] = v; for (int i = 1; i < 625; i++) { if (n) { v ^= *k++; n--; } v = ((v << 5) | (v >> 27)) * 69069; t->m[i] = v; }',
 'if (n > 623) n = 623; u32* m = g_0141abd4_; m[625] = 623; u32 v = -1; m[0] = v; for (int i = 0; i < 624; i++) { if (n) { v ^= *k; n--; k++; } v = ((v << 5) | (v >> 27)) * 69069; m[i + 1] = v; }'])
H='struct Al { u32 m_0; u32 m_4, m_8, m_12, m_16; int m_20, m_24; };\n'
E('00a419b0','Al* p, u32* o','P2AlPj',['if (p->m_0 != 0xabcdbcba) { p->m_24 = 5; return false; } if (p->m_24) { p->m_24 = 0; return false; } if (p->m_8 >= p->m_12 && p->m_12 && o) { *o = p->m_12 - p->m_4; return true; } p->m_24 = 2; return false;','bool r = false; if (p->m_0 != 0xabcdbcba) p->m_24 = 5; else if (p->m_24) p->m_24 = 0; else if (p->m_8 < p->m_12 || !p->m_12 || !o) p->m_24 = 2; else { *o = p->m_12 - p->m_4; r = true; } return r;'],'bool')
E('00a41a38','Al& p, u32 a, u32 b, u32 c','R2Aljjj',['bool r = false; if (&p) { p.m_0 = 0xabcdbcba; p.m_24 = 0; p.m_4 = a; p.m_8 = b; p.m_12 = a; p.m_16 = c; p.m_20 = 0; if (!a || !b || a >= b) p.m_24 = 2; else r = true; } return r;','if (!&p) return false; p.m_24 = 0; p.m_0 = 0xabcdbcba; p.m_12 = a; p.m_8 = b; p.m_16 = c; p.m_4 = a; p.m_20 = 0; if (a && b && a < b) return true; p.m_24 = 2; return false;','if (!&p) return false; p.m_24 = 0; p.m_0 = 0xabcdbcba; p.m_12 = a; p.m_8 = b; p.m_16 = c; p.m_4 = a; p.m_20 = 0; if (!a || !b) { p.m_24 = 2; return false; } if (a < b) return true; p.m_24 = 2; return false;'],'bool')
H=''
E('00a436f0','char* d, const char* s, u32 n','PcPKcj',['char* r = d; if (n) { n++; do { char c = *s++; *d++ = c; if (!c) break; } while (--n); d[-1] = 0; } return r;','char* r = d; if (n) { for (n++; n; n--) if (!(*d++ = *s++)) break; *(d - 1) = 0; } return r;','char* r = d; if (n) { u32 k = n + 1; while (k--) if ((*d++ = *s++) == 0) break; *--d = 0; } return r;'],'char*')
E('00a4373c','char* d, const char* s, u32 n','PcPKcj',['char* r = d; if (n) { n++; do { char c = *s++; *d++ = c; if (!c) break; } while (--n); } return r;','char* r = d; if (n) { for (n++; n; n--) if (!(*d++ = *s++)) break; } return r;'],'char*')
E('00a43778','const char* s','PKc',['u32 n = 0; const char* p = s; if (s && *s) { while (*++s) ; n = s - p; } return n;','const char* p = s; u32 n = 0; if (s) { while (*s) s++; n = s - p; } return n;'],'u32')
E('00a43938','const char* s, u32 m','PKcj',['const char* p = s; u32 n = 0; if (s) { const char* e = s + m; while (s < e && *s) s++; n = s - p; } return n;','const char* p = s; if (!s) return 0; const char* e = s + m; for (; s < e; s++) if (!*s) break; return s - p;'],'u32')
H='struct Gg { char z[9]; u8 m_9; char y[2]; char m_12[4]; }; extern Gg g_01534708_;\n'+stub('u32','stub_00a43dfc','char*, void*')+stub('u32','stub_00a440d0','')
E('00a4412c','void* p','Pv',['if (!p) return 2; if (!g_01534708_.m_9) { u32 r = stub_00a440d0(); if (r) return r; } return stub_00a43dfc(g_01534708_.m_12, p);','u32 r = 2; if (p) { Gg* g = &g_01534708_; if (g->m_9 || (r = stub_00a440d0()) == 0) r = stub_00a43dfc(g->m_12, p); } return r;'],'u32')
H=stub('u32','stub_00a442bc','void*')+stub('u32','stub_00a43fc8','void*, u32*')
E('00a442c0','u32 n','j',['char b[12]; u32 k = 0; u32 r = stub_00a442bc(b); if (!r) while (k < n) { r = stub_00a43fc8(b, &k); if (r) return r; } return r;','u32 k = 0; char b[12]; u32 r = stub_00a442bc(b); if (r == 0) { while (k < n) { u32 q = stub_00a43fc8(b, &k); if (q) { r = q; break; } } } return r;','u32 k = 0; char b[12]; u32 r; if ((r = stub_00a442bc(b)) != 0) return r; for (; k < n;) if ((r = stub_00a43fc8(b, &k)) != 0) return r; return 0;'],'u32')
H='struct Ge { int m_0; char z[212]; int m_216; }; extern Ge g_01531668_; struct St { int m[8]; };\n'
E('00a462b4','St* s','P2St',['Ge* g = &g_01531668_; s->m[5] = 0; s->m[3] = 0; s->m[4] = 0; s->m[6] = 0; s->m[7] = 0; s->m[0] = 1; s->m[1] = 0; s->m[2] = 3; if (g->m_0) s->m[5] = g->m_216; return 0;','s->m[0] = 1; s->m[1] = 0; s->m[2] = 3; s->m[3] = 0; s->m[4] = 0; s->m[5] = 0; s->m[6] = 0; s->m[7] = 0; if (g_01531668_.m_0) s->m[5] = g_01531668_.m_216; return 0;'],'int')
H=stub('void*','stub_00a492c4','void*')+stub('int','stub_00a49304','void*')
E('00a4957c','void* p','Pv',['void* r = stub_00a492c4(p); return stub_00a49304(r) ? r : 0;','void* r = stub_00a492c4(p); if (stub_00a49304(r) == 0) r = 0; return r;'],'void*')
E('00a4957c','','v',['void* r = stub_00a492c4(0); if (stub_00a49304(r) == 0) return 0; return r;'],'void*')
