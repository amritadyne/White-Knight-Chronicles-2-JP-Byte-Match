exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
VV='struct Gq { int z[3]; void* m_12; }; struct Vt { int z[4]; void* (*m_16)(void*, Pp); Pp (*m_20)(void*, void*); Pp (*m_24)(void*); int (*m_28)(void*, Pp); Pp (*m_32)(void*, Pp); }; extern "C" { extern const Vt g_01354784_; extern Gq g_01534a64_; }\n'+stub('void','stub_00a5c778','void*')
O=[]
pps=['struct Pp { union { struct { int a, b; }; int v[2]; }; };','struct Pp { int a, b; };','struct Pp { char c[8]; } __attribute__((aligned(4)));','union Pp { struct { int a, b; } s; int v[2]; };','struct Pp { int a : 32; int b : 32; };','struct Pp { int a : 8; int c : 24; int b; };']
for pp in pps:
 for lp in ('Pp n; for (Pp i = V.m_24(l); !V.m_28(l, i); i = n) { n = V.m_32(l, i); BD }','for (Pp i = V.m_24(l); !V.m_28(l, i); ) { Pp n = V.m_32(l, i); BD i = n; }','Pp n, i = V.m_24(l); while (!V.m_28(l, i)) { n = V.m_32(l, i); BD i = n; }','Pp i; Pp n; i = V.m_24(l); while (!V.m_28(l, i)) { n = V.m_32(l, i); BD i = n; }','Pp i = V.m_24(l); while (!V.m_28(l, i)) { Pp n = V.m_32(l, i); BD i = n; }'):
  O.append((pp+VV,lp.replace('BD','void* t = V.m_16(l, i); if (t) stub_00a5c778(t);').replace('(l','(g_01534a64_.m_12').replace('V.','g_01354784_.')))
for pi in range(len(pps)):
  print(pps[pi]); go('00a5c8a8','','v',O[pi*5:pi*5+5],'void',900 if pi in(0,2) else 60)
