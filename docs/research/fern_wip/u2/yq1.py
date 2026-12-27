exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
h='struct Mc { int s[4]; u32 m_16, m_20; char m_24[80]; u8 m_104; };\n'+stub('void','stub_00ae0980','Mc*, const char*')+'extern "C" void* fn_00bc8580(void*, const void*, u32);\n'
O=[]
for i1 in ('u32 k = p->m_16 >> 3 & 63;','u32 k = (p->m_16 >> 3) & 0x3f;'):
 for a in ('if ((p->m_16 += n << 3) < (n << 3)) p->m_20++; p->m_20 += n >> 29;','u32 b = n << 3; p->m_16 += b; if (p->m_16 < b) p->m_20++; p->m_20 += n >> 29;'):
  O.append((h,'if (p->m_104) return; u32 i; %s %s u32 q = 64 - k; if (n >= q) { fn_00bc8580(&p->m_24[k], s, q); stub_00ae0980(p, p->m_24); for (i = q; i + 63 < n; i += 64) stub_00ae0980(p, s + i); k = 0; } else i = 0; fn_00bc8580(&p->m_24[k], s + i, n - i);'%(i1,a)))
A('00ae1560','Mc* p, const char* s, u32 n','P2McPKcj',O,'void',700)
O=[]
E=lambda c,l,t:'if (!(%s)) fn_00bcddd0("edgezlib_inflate_queue.cpp:%d (%s)", 0);'%(c,l,t)
for rt in ('int','u32'):
 h='struct Qh; extern "C" { bool fn_00bcddd0(const char*, int); void* fn_00bc80a0(void*, int, u32); int fn_010591c8(Qh*); int fn_01059168(void*, void*, void*, int, u32, u32); }\n'+stub(rt,'stub_00ae2acc','u32')
 h=h.replace('int fn_01059168(void*, void*, void*, int, u32, u32);','int fn_01059168(u32, void*, void*, int, u32, u32);')
 for b in ('int ret = (e == 0 || ((u32)e & 127) != 0) ? 1 : fn_01059168((u32)e | 1, b, (char*)b + 128, 32, n, 3); ','int ret = -1; if (e != 0 && ((u32)e & 127) == 0) ret = fn_01059168((u32)e | 1, b, (char*)b + 128, 32, n, 3); '):
  O.append((h,E('sz == (int)stub_00ae2acc(n)',121,'bufferSize == edgeZlibGetInflateQueueSize(n)')+E('sz == (int)(n * 32 + 128)',122,'bufferSize == (128 + n * 32)')+E('((u32)b & 127) == 0',123,'(((uint32_t)pBuffer) & 0x7F) == 0')+' fn_00bc80a0(b, 0, sz); '+b+E('0 == ret',137,'0 == ret')+' Qh* q = (Qh*)b; ret = fn_010591c8(q); '+E('0 == ret',140,'0 == ret')+' return q;'))
A('00ae30c0','void* e, u32 n, void* b, int sz','PvjS_i',O,'Qh*',900)
O=[]
h=stub('u64','stub_00b6a848','')+'extern "C" u64 fn_00b6a848();\nstruct Rn { char z[80]; u64 m_80; };\n'
for f in ('stub','fn'):
 for r in ('return (float)p->m_80 / (float)%s_00b6a848();'%f,'float a = p->m_80; float b = %s_00b6a848(); return a / b;'%f): O.append((h,r))
A('00aeca3c','Rn* p','P2Rn',O,'float',900)
O=[]
h='struct El { char z[36]; }; struct Ar { El* p; int n; }; struct Rs { char z[100]; int m_100; Ar m_104; }; struct Bt { int m_0; }; extern "C" { extern void* g_01550c04_; void fn_00b2e380(void*, u32); void* fn_00b2e4dc(int, int); }\n'+stub('int','stub_00af4fd4','void*, int, El*')
AL='static inline void al(Ar* a, int n) { if (a->n == n) return; if (a->p) fn_00b2e380(a->p, a->n * 36); a->p = 0; a->n = 0; a->p = (El*)fn_00b2e4dc(36, 16); a->n = n; }\n'
AL='static inline void al(Ar* a, int n) { if (a->n != n) { if (a->p) { fn_00b2e380(a->p, a->n * 36); } a->n = 0; a->p = 0; a->p = (El*)fn_00b2e4dc(n * 36, 16); a->n = n; } }\n'
for lp in ('for (int i = 0; i != k; i++) { int** q = (int**)v[i]; for (const int* e = (const int*)q[1]; *e; e++) p->m_100 += stub_00af4fd4(g, *e, &p->m_104.p[p->m_100]); }',):
 O.append((h+AL,'p->m_100 = 0; al(&p->m_104, 0x10000); void* g = g_01550c04_; '+lp))
A('00aed2ac','Rs* p, void** v, int k','P2RsPPvi',O,'void',900)
