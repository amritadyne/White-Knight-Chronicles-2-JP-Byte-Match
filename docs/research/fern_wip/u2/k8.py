exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
def V(pp,l='u32',ps='Pp',exp=1): return pp+('struct Gq { int z[3]; L m_12; }; struct Vt { int z[4]; void* (*m_16)(L, PS); void (*m_20)(Pp*, L); void (*m_24)(Pp*, L); int (*m_28)(L, PS); void (*m_32)(Pp*, L, PS); }; extern "C" { extern const Vt g_01354784_; extern Gq g_01534a64_; }\n'.replace('PS',ps).replace('L',l) if exp else 'struct Gq { int z[3]; L m_12; }; struct Vt { int z[4]; void* (*m_16)(L, PS); Pp (*m_20)(L); Pp (*m_24)(L); int (*m_28)(L, PS); Pp (*m_32)(L, PS); }; extern "C" { extern const Vt g_01354784_; extern Gq g_01534a64_; }\n'.replace('PS',ps).replace('L',l))+stub('void','stub_00a5c778','void*')
A='struct Pp { int a, b; };'; B='struct Pp { union { struct { int a, b; }; int v[2]; }; };'; C='union Pp { struct { int a, b; } s; u64 v; };'; D='struct Pp { union { struct { int a, b; }; u64 v; }; };'
BD='void* t = V.m_16(l, i); if (t) stub_00a5c778(t);'
O=[]
for pp in (A,B,C,D):
  for lp in ('Pp i, n; V.m_24(&i, l); while (!V.m_28(l, i)) { V.m_32(&n, l, i); BD i = n; }','Pp i; V.m_24(&i, l); while (!V.m_28(l, i)) { Pp n; V.m_32(&n, l, i); BD i = n; }'):
    O.append((V(pp),lp.replace('BD',BD)))
  for lp in ('Pp i, n; i = V.m_24(l); while (!V.m_28(l, i)) { n = V.m_32(l, i); BD i = n; }','Pp i = V.m_24(l); while (!V.m_28(l, i)) { Pp n = V.m_32(l, i); BD i = n; }'):
    O.append((V(pp,exp=0),lp.replace('BD',BD)))
  for lp in ('Pp i, n; V.m_24(&i, l); while (!V.m_28(l, *(u64*)&i)) { V.m_32(&n, l, *(u64*)&i); BD i = n; }',):
    O.append((V(pp,ps='u64'),lp.replace('BD',BD.replace('(l, i)','(l, *(u64*)&i)'))))
O=[(h,b.replace('(l','(g_01534a64_.m_12').replace(', l',', g_01534a64_.m_12').replace('V.','g_01354784_.')) for h,b in O]
go('00a5c8a8','','v',O,'void',900)
