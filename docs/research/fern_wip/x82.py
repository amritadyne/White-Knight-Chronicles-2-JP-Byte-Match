from alt2 import R
import re
K='/tmp/claude-0/s/551377546439/scratchpad/keep/hj_%s.cpp'
s=open(K%'00ca48ec').read()
i=s.index('struct SS : SKR'); j=s.index('// as',i)
H='struct Bo { s8 v; Bo() {} Bo(bool b) { v = b; } void st(bool b) { v = b; } void operator=(bool b) { v = b; } }; struct Be { u8 v; Be() {} Be(bool b) : v(b) {} void operator=(bool b) { v = b; } }; '
L=[]
for t in ('hkBool','Bo','Be'):
  for ini in (' : m_8(-1), m_ok(true) { ',' : m_ok(true) { m_8 = -1; ',' : m_ok(true), m_8(-1) { ',' { m_ok = true; m_8 = -1; '):
    for bd in ('m_h = fn_00bcc110(n, "rb"); m_ok = m_h != 0;','m_h = fn_00bcc110(n, "rb"); if (m_h == 0) m_ok = false;','op(n);','m_h = fn_00bcc110(n, "rb"); m_ok = (m_h != 0) ? true : false;'):
      L.append(H+'struct SS : SKR { int m_8; int m_h; %s m_ok; void op(const char* n) { m_h = fn_00bcc110(n, "rb"); m_ok = m_h != 0; } SS(const char* n); virtual void ss(); }; SS::SS(const char* n)%s%s }\n'%(t,ini,bd))
R('00ca48ec',[(s[i:j],L)],sym='._ZN2SSC1EPKc',show=600)
s=open(K%'00d173d8').read()
i=s.index('__attribute__((always_inline)) inline BR::BR'); j=s.index('// as',i)
L=[]
for ty in ('const Bn*','u32'):
 for bd in ('if (b) { while (b->a) { m_44.ad(b->a, b->b); m_60.ad(b->b, b->a); b++; } }','for (const Bn* p = b; p && p->a; p++) { m_44.ad(p->a, p->b); m_60.ad(p->b, p->a); }','if (b) { for (; b->a; b++) { m_44.ad(b->a, b->b); m_60.ad(b->b, b->a); } }','if (b) { for (const Bn* p = b; p->a; ++p) { m_44.ad(p->a, p->b); m_60.ad(p->b, p->a); } }','if (b) { for (int i = 0; b[i].a; i++) { m_44.ad(b[i].a, b[i].b); m_60.ad(b[i].b, b[i].a); } }'):
  L.append('BR::BR(const Bn* b, const Rg* r) : CR(r), m_44(b), m_60(b) { '+bd+' }\n')
R('00d173d8',[(s[i:j],L),('Mp(const Bn* b) { in(b); } void in(const Bn* b) __asm__("fn_01056a94");',['Mp(const Bn* b) __asm__("fn_01056a94");'])],sym='._ZN2BRC1EPK2BnPK2Rg',show=900)
s=open(K%'00cd8284').read()
pd=re.search(r'struct Pd \{.*?\} __attribute__\(\(aligned\(16\)\)\);',s).group(0)
R('00cd8284',[(pd,['struct Pd { char* p; u32 y; u64 z; void operator=(char* x) { p = x; } };','struct Pd { char* p; u32 y; u64 z; void operator=(char* x) { p = x; } } __attribute__((aligned(16)));','struct Pd { char* p __attribute__((aligned(16))); void operator=(char* x) { p = x; } };','struct Pd { union { char* p; u64 z[2]; }; void operator=(char* x) { p = x; } };','struct Pd { char* p; __attribute__((aligned(16))) u32 q[0]; void operator=(char* x) { p = x; } };']),
 ('Pd& q = m_16; q = p; m_0 = q; m_48 = false; m_32 = p + n;',['m_16 = p; m_0 = m_16; m_48 = false; m_32 = p + n;','m_16 = p; m_32 = p + n; m_0 = m_16; m_48 = false;','Pd& q = m_16; q = p; m_32 = p + n; m_0 = q; m_48 = false;','m_16 = p; m_32 = p + n; m_48 = false; m_0 = m_16;','m_16 = p; m_0 = m_16; m_32 = p + n; m_48 = false;'])],show=600)
