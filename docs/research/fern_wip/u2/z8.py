exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=DL+'''typedef long long s64; struct Mt { int m_0, z; s64 m_8, m_16, m_24; }; struct Gs { u32 m_0; char z[300]; Mt m_304; }; extern "C" { extern Gs g_01537780_; void fn_0105b1c8(void*); int fn_01059288(u32, u8); void fn_00aa47f0(void*); void fn_00aa5b28(const char*, ...); extern int g_0141b690_[]; }
struct Jq { char z[512]; Mt m_512; char z2[8]; }; struct Jb { char z[512]; int m_512; int z1; s64 m_520; s64 m_528; u32 m_536; u8 m_540; char z2[19707]; void* m_20248; };
'''+SY.replace('typedef long long s64;','')+stub('void','stub_00a9152c','Jb*')
O=[]
e1=EE('sgxps3ps3.c',867,'failed to detach LV2 event queue (%X)\\n','r'); e2=EE('sgxps3ps3.c',874,'failed to destroy queue (%X)\\n','r')
print(open(S+'/u2/base7.py').read()[:200])
for r in ('int r = fn_01059288(g_01537780_.m_0, j->m_540); if (r) { %s }'%e1,):
 for rr in ('int','u32'):
  for z in ('s64* p = (s64*)&j->m_512; p[2] = 0; p[0] = 0; p[1] = 0;','s64* p = (s64*)&j->m_512; p[0] = 0; p[1] = 0; p[2] = 0;','__builtin_memset(&j->m_512, 0, 24);'):
   O.append((t,'if (!j) return; if (g_0141b690_[0] & 4) fn_00aa5b28(" delete SOC job (%%X)\\n", j); stub_00a9152c(j); if (j->m_536) { { %s } j->m_540 = 0; { int r = sy2(129, j->m_536, 0); if (r) { %s } } j->m_536 = 0; } fn_0105b1c8(&j->m_512); %s if (fr) fn_00aa47f0(j->m_20248);'%(r,e2,z)))
   O.append((t,O[-1][1].replace('&j->m_512','(char*)j + 512')))
G('00a92690','Jb* j, int fr','P2Jbi',O,w=900)
