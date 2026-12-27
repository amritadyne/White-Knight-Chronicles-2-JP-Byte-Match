exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
for d in ('extern "C" Bk g_015346b8_ = {0};\n','extern "C" { extern Bk g_015346b8_[]; }\n'):
 for t in ('u32','int'):
  for t2 in ('u32','int'):
   h='struct Fd { char z[48]; void* m_48; };'+gb.replace('int* m_16','%s* m_16'%t).replace('m_20, m_24','m_20; %s m_24'%t2)+d+U('00a41c5c','%s, u32, u32'%t); h=h.replace('(*m_0)(int','(*m_0)(u32')
   for b in ('if (!G.m_16) return 5; if ((u32)G.m_16[n] > (u32)G.m_24) return 1003; %s k = G.m_16[n]++;'%t,'if (!G.m_16) return 5; %s* p = G.m_16 + n; if ((u32)*p > (u32)G.m_24) return 1003; %s k = (*p)++;'%(t,t)):
    O.append((h,(b+'u32 r = stub_00a41c5c(k, n, a); if (r) return r; *o = k; if (G.m_0) G.m_0(k, n); return r;').replace('G.','g_015346b8_[0].' if '[]' in d else 'g_015346b8_.')))
A('00a41c68','u32* o, u32 n, u32 a','Pjjj',O,'u32',1200)
h='struct Pt { u32 m_0; union { int m_4; u8 m_4b[4]; }; }; extern "C" { char* strncpy(char*, const char*, unsigned int); int sprintf(char*, const char*, ...); extern const char g_01201b80_[]; }\n'
O=[]
for st in (X('void','00a3f318','char*, u32, u32'),stub('void','stub_00a3f318','char*, u32, u32'),stub('void','stub_00a3f318','char*, u32')):
 f='fn_00a3f318' if 'fn_' in st else 'stub_00a3f318'; ar='(o, a, n)' if 'u32, u32' in st else '(o, a)'
 for cp in ('a = 0; ((u8*)&a)[0] = p->m_4b[0]; ((u8*)&a)[1] = p->m_4b[1]; ((u8*)&a)[2] = p->m_4b[2]; ((u8*)&a)[3] = p->m_4b[3];','a = 0; __builtin_memcpy(&a, p->m_4b, 4);','a = 0; const u8* q = p->m_4b; u8* d = (u8*)&a; d[0] = q[0]; d[1] = q[1]; d[2] = q[2]; d[3] = q[3];'):
  ex='o[n - 1] = 0; break;'
  O.append((h+st,'u32 a = 0; switch (p->m_0) { default: strncpy(o, "ERROR", n); %s case 1: case 2: case 3: strncpy(o, (const char*)p->m_4b, n); %s case 9: sprintf(o, g_01201b80_, p->m_4); break; case 8: strncpy(o, "NAT Address", n); %s case 4: case 5: case 6: case 7: { %s %s%s; break; } }'%(ex,ex,ex,cp,f,ar)))
A('00a488c0','const Pt* p, char* o, u32 n','PK2PtPcj',O,'void',1200)
# 410f8 bool ext / order
h='struct Bs { u32 m_0; int m_4; u32 m_8, m_12; int m_16, m_20, m_24; };\n'
O=[]
B='if (s->m_16 == 1) { if (*v > 0x7ffe) %s if (*v > 127) { *(u8*)s->m_12 = (*v >> 8) | 128; s->m_12++; } *(u8*)s->m_12 = *v; } else if (s->m_16 == 2) { *v = *(u8*)s->m_12; if (*v & 128) { s->m_12++; *v = (*v << 8) & 0x7f00; *v |= *(u8*)s->m_12; } if (*v > 0x7ffe) %s } s->m_12++; return 1;'
E=lambda n:'{ s->m_24 = %s; return 0; }'%n
for a in ('if (s->m_0 != %uu) %s if (s->m_24) { s->m_24 = 0; return 0; } if (s->m_8 <= s->m_12 || !s->m_12) %s if (s->m_8 - s->m_12 <= 1) %s '%(K,E(5),E(2),E(8)) if 'K' in globals() else '',):
 pass
K=((-21555&0xffff)<<16)|48314
for a in ('if (s->m_0 != %uu) %s if (s->m_24) { s->m_24 = 0; return 0; } if (s->m_8 <= s->m_12 || !s->m_12) %s if (s->m_8 - s->m_12 <= 1) %s '%(K,E(5),E(2),E(8)),'if (s->m_0 != %uu) %s if (s->m_24) { s->m_24 = 0; return 0; } if (!(s->m_8 > s->m_12 && s->m_12)) %s if (!(s->m_8 - s->m_12 > 1)) %s '%(K,E(5),E(2),E(8))):
 O.append((h,a+B%(E(2),E(2)))); O.append((h,a+B%(E(2),E('s->m_16'))))
A('00a410f8','Bs* s, u16* v','P2BsPt',O,'u32',1200)
A('00a410f8','Bs* s, u16* v','P2BsPt',O[:0]+[(x,y.replace('return 0;','return false;').replace('return 1;','return true;')) for x,y in O],'u8',300)
