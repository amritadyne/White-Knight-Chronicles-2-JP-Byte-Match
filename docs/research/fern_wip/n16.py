from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
Q4='char* q = b; char* r = b + 3; char* a1 = b + 1; char* a2 = b + 2; for (int i = 0; i < h; i++) { sx(*q, *r); q = r + 1; r += 4; sx(*a1, *a2); a1 += 4; a2 += 4; }'
Q8='char* q = b; char* r = b + 7; char* a1 = b + 1; char* a6 = b + 6; char* a2 = b + 2; char* a5 = b + 5; char* a3 = b + 3; char* a4 = b + 4; for (int i = 0; i < h; i++) { sx(*q, *r); q = r + 1; r += 8; sx(*a1, *a6); a1 += 8; a6 += 8; sx(*a2, *a5); a2 += 8; a5 += 8; sx(*a3, *a4); a3 += 8; a4 += 8; }'
G4='for (int i = 0; i < h; ++i) { char* q = b + i * 4; for (int j = 0; j < 2; j++) sx(q[j], q[3 - j]); }'
L=[('00ca08f8','float','f',4),('00ca0fd0','u32','j',4),('00ca0ad0','u64','y',8),('00ca0d50','s64','x',8)]
for ad,ty,mg,es in L:
    if ad in W:
        go(ad,'._ZN2OA1wE'+mg,'''struct SW : hkReferencedObject { '''+VF('s',1)+''' virtual int write(const void* b, int n); }; extern "C" void fn_00c86d2c(void* d, const void* s, int n);
static inline void sx(char& a, char& b) { char t = a; a = b; b = t; }
struct OA : hkReferencedObject { SW* m_w; hkBool m_sw; void w(%s f); void g(const void* p, int n) { if (m_sw) { @{D} char b[512]@{al}; const char* s = (const char*)p; while (len > 0) { if (len < 512) { k = rem; h = hr; } fn_00c86d2c(b, s, k); @{Q} m_w->write(b, k); len -= k; s += k; } } else m_w->write(p, n * %d); } };
void OA::w(%s f) { g(&f, 1); }'''%(ty,es,ty),dict(O1,D=['int len = n * %d; int rem = len %% 512; int hr = rem / %d; int k = 512, h = %d;'%(es,es,512//es)],al=['',' __attribute__((aligned(16)))'],Q=[Q4 if es==4 else Q8]),T,[],hk=HKV)
