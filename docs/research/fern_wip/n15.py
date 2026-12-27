from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
def both(s,a): return [(s.replace('C1E','C2E').replace('D1E','D2E'),a)]
if '1' in W: # archive block writer
    go('00ca1b08','._ZN2OA1wEPKvi','''struct SW : hkReferencedObject { '''+VF('s',1)+''' virtual int write(const void* b, int n); }; extern "C" void fn_00c86d2c(void* d, const void* s, int n);
struct OA : hkReferencedObject { SW* m_w; hkBool m_sw; void w(const void* p, int n); };
void OA::w(const void* p, int n) { if (@{c}) { char buf[512]; @{L} } else { m_w->write(p, n); } }''',dict(O1,c=['m_sw'],L=['@{r} const char* q = (const char*)p; int k = 512; while (n > 0) { if (n < 512) k = r; @{o} }','int k = 512; @{r} const char* q = (const char*)p; for (; n > 0; ) { if (n <= 511) k = r; @{o} }','@{r} const char* q = (const char*)p; int k = 512; while (n > 0) { if (n < k) k = r; @{o} }','@{r} const char* q = (const char*)p; for (int m = n; m > 0; ) { int k = m > 511 ? 512 : r; fn_00c86d2c(buf, q, k); m_w->write(buf, k); m -= k; q += k; }'],r=['int r = n % 512;','int r = n - n / 512 * 512;'],k=['n > 511 ? 512 : r','n < 512 ? r : 512','n >= 512 ? 512 : r'],o=['fn_00c86d2c(buf, q, k); n -= k; q += k; m_w->write(buf, k);','fn_00c86d2c(buf, q, k); m_w->write(buf, k); n -= k; q += k;','fn_00c86d2c(buf, q, k); m_w->write(buf, k); q += k; n -= k;','fn_00c86d2c(buf, q, k); q += k; m_w->write(buf, k); n -= k;']),T,[],hk=HKV)
if '2' in W: # statistics collector chunk
    for ad,t in (('00cd9ec4',0),('00cd9fa0',1)):
        go(ad,'._ZN2SC1aEPKcPKvii','''struct Me : hkBaseObject { '''+VF('m',14)+''' virtual int size(int n); }; extern Me* g_01557290;
struct SC { '''+VF('s',6)+''' virtual void add(int t, const char* n, const void* p, int s, int a); void a(const char* n, const void* p, int s, int al); };
void SC::a(const char* n, const void* p, int s, int al) { @{B} }''',dict(O1,B=['if (s > 0 && al == 0) al = g_01557290->size(s); add(%d, n, p, s, al);'%t,'add(%d, n, p, s, (s > 0 && al == 0) ? g_01557290->size(s) : al);'%t,'if (s > 0 && !al) { al = g_01557290->size(s); } this->add(%d, n, p, s, al);'%t]),T/2,[],hk=HKV)
if '3' in W: # binary packfile reader dtor
    go('00cdbcc8','._ZN2BPD1Ev','''struct TM3 { u32 z[9]; int m_max; struct FL { void* head; int cnt; void put(void* p) { void** q = (void**)p; cnt++; *q = head; head = q; } } m_free[40]; void full(int row, void* p, int c) __asm__("fn_00c8e590");
  void fr(int row, void* p, int c) { @{fr} } };
struct PR : hkReferencedObject { u32 z8[7]; virtual ~PR() __asm__("fn_00cda800"); virtual void p0(); }; template <class X> struct RP { X* m_p; @{rp} };
template <class X> struct HA : hkArray<X> { void* operator new(__SIZE_TYPE__ n); void operator delete(void* p) { ((TM3*)TM)->fr(1, p, 24); } };
struct BP : PR { hkArray<int> m_36; u32 z[17]; HA<int[2]>* m_116; hkReferencedObject* m_120; RP<hkReferencedObject> m_124; virtual ~BP(); virtual void b0(); };
BP::~BP() { @{B} }''',dict(O1,fr=['if (m_free[row].cnt < m_max) m_free[row].put(p); else full(row, p, c);','if (m_free[row].cnt >= m_max) full(row, p, c); else m_free[row].put(p);'],rp=['~RP() { if (m_p) m_p->removeReference(); m_p = 0; }'],B=['delete m_120; delete m_116; m_24->removeReference();']),T,both('._ZN2BPD1Ev','00cdbe58'),hk=HKV) if 0 else None

if '4' in W: # writeFloat
    go('00ca08f8','._ZN2OA1wEf',"""struct SW : hkReferencedObject { """+VF('s',1)+""" virtual int write(const void* b, int n); }; extern "C" void fn_00c86d2c(void* d, const void* s, int n);
static inline void sw(char* b, int n) { @{sw} }
struct OA : hkReferencedObject { SW* m_w; hkBool m_sw; void w(float f); void g(const void* p, int es, int n) { @{G} } };
void OA::w(float f) { g(&f, 4, 1); }""",dict(O1,sw=['for (int i = 0; i < n; i++) { char* q = b + i * 4; char t = q[0]; q[0] = q[3]; q[3] = t; t = q[1]; q[1] = q[2]; q[2] = t; }','for (int i = 0; i < n; i++) { char t = b[0]; b[0] = b[3]; b[3] = t; t = b[1]; b[1] = b[2]; b[2] = t; b += 4; }','for (int i = 0; i < n; i++) { char t = b[i * 4]; b[i * 4] = b[i * 4 + 3]; b[i * 4 + 3] = t; t = b[i * 4 + 1]; b[i * 4 + 1] = b[i * 4 + 2]; b[i * 4 + 2] = t; }','for (int i = 0; i < n; i++) { char t0 = b[0]; char t1 = b[1]; b[0] = b[3]; b[3] = t0; b[1] = b[2]; b[2] = t1; b += 4; }'],
    G=['if (m_sw) { char buf[512]; int t = es * n; const char* q = (const char*)p; int k = 512; int c = 512 / es; @{r} while (t > 0) { if (t < 512) { @{kk} } @{o} } } else { m_w->write(p, es * n); }'],r=['int r = t % 512;','int r = t - t / 512 * 512;'],kk=['k = r; c = r / es;','k = r; c = k / es;','c = r / es; k = r;'],
    o=['fn_00c86d2c(buf, q, k); sw(buf, c); t -= k; q += k; m_w->write(buf, k);','fn_00c86d2c(buf, q, k); sw(buf, c); m_w->write(buf, k); t -= k; q += k;','fn_00c86d2c(buf, q, k); sw(buf, c); m_w->write(buf, k); q += k; t -= k;','fn_00c86d2c(buf, q, k); t -= k; q += k; sw(buf, c); m_w->write(buf, k);']),T,[],hk=HKV)
if '5' in W: # wheel again, multi ray
    pass
