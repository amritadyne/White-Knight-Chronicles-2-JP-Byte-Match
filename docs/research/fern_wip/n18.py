from hj import *
from hk1 import HKV,O1
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
L=[('00ca08f8','float','f',4),('00ca0fd0','u32','j',4),('00c9fc28','s32','i',4),('00ca0ad0','u64','y',8),('00ca0d50','s64','x',8),('00ca1db8','double','d',8),('00c9fe00','s16','s',2),('00ca0010','u16','t',2)]
SWB='''case 2: { @{pi} @{lh} { sx(p[0], p[1]); p += 2; } } break;
case 4: { @{pi} @{lh} { sx(p[0], p[3]); sx(p[1], p[2]); p += 4; } } break;
case 8: { @{pi} @{lh} { sx(p[0], p[7]); sx(p[1], p[6]); sx(p[2], p[5]); sx(p[3], p[4]); p += 8; @{lt} } } break;'''
SW2=SWB.replace('p += 2;','').replace('p += 4;','').replace('p += 8;','')
SWC=re.sub(r'p\[(\d)\]',lambda m:'p[i * ES + %s]'%m[1],SW2)
def fixes(t):
    o=[]
    for l in t.split('\n'):
        k=re.match(r'case (\d)',l)[1]; o.append(l.replace('ES',k))
    return '\n'.join(o)
for ad,ty,mg,es in L:
    if ad in W:
        go(ad,'._ZN2OA1wE'+mg,'''struct SW : hkReferencedObject { '''+VF('s',1)+''' virtual int write(const void* b, int n); }; extern "C" void fn_00c86d2c(void* d, const void* s, int n);
@{sxx}
struct OA : hkReferencedObject { SW* m_w; hkBool m_sw; void w(%s f); void g(const void* p, int es, int n); void h2(const void* p, int es) { g(p, es, 1); } };
void OA::w(%s f) { @{ca} }
@{il} void OA::g(const void* d, int es, int n) { @{G} }'''%(ty,ty),dict(O1,ca=['g(&f, %d, 1);'%es,'h2(&f, %d);'%es],sxx=['static inline void sx(@{ct}& a, @{ct}& b) { @{ct} t = a; a = b; b = t; }','static inline void sx(@{ct}& a, @{ct}& b) { @{ct} t = b; b = a; a = t; }','static inline void sx(@{ct}& a, @{ct}& b) { @{ct} x = a; @{ct} y = b; a = y; b = x; }'],lh=['for (int i = 0; i < h; ++i)','for (int i = h; i > 0; --i)','for (int i = 0; i != h; ++i)','for (int i = 0, m = h; i < m; ++i)','int i; for (i = 0; i < h; i++)'],lt=[''],iq=['if (len < 512) { @{hk} }','if (len < k) { @{hk} }','if (len <= 511) { @{hk} }','if (k > len) { @{hk} }'],sw=['switch (es) { @{SW} }','if (es == 8) { @{pi} @{lh} { sx(p[0], p[7]); sx(p[1], p[6]); sx(p[2], p[5]); sx(p[3], p[4]); p += 8; } }'] ,wr=['m_w->write(b, k); s += k; len -= k;','m_w->write(b, k); len -= k; s += k;','m_w->write(@{BB}, k); s += k; len -= k;'],BC=['b','bs'],BB=['b','bs','&bs[0]','(char*)&bs'],DP=Perm(['int k = 512;','const char* s = (const char*)d;','int len = es * n;','int h = 512 / es;','int rem = len % 512;','int hr = rem / es;'],before=[(2,4),(4,5)]) if 0 else ['int k = 512; int h = k / es; const char* s = (const char*)d; int len = es * n; int rem = len % 512; int hr = rem / es;','int k = 512; const char* s = (const char*)d; int len = es * n; int rem = len % 512; int hr = rem / es; int h = k / es;','int len = n * es; int rem = len % 512; int hr = rem / es; int k = 512; int h = k / es; const char* s = (const char*)d;','const char* s = (const char*)d; int k = 512; int h = 512 / es; int len = n * es; int rem = len % k; int hr = rem / es;'],hk=['h = hr; k = rem;','k = rem; h = hr;'],ct=['char','u8','s8'],il=['inline'],bt=['char bs[512];','struct { char x[512]; } bs;','int bs[128];'],pi=['@{ct}* p = (@{ct}*)b;'],SW=[SWB,fixes(SWC),fixes(SWC).replace('p[i * ','(&p[i * ').replace('(&p[i * ','p[i * ')],
        D=['@{dd} @{aa}'],dd=Perm(['int k;','int h;','const char* s;','int len;','int rem;','int hr;','char* b;']),aa=Perm(['k = 512;','h = 512 / es;','s = (const char*)d;','len = es * n;','rem = len % 512;','hr = rem / es;','b = @{b0};']),b0=['bs','(char*)&bs'],
        G=['if (!m_sw) { m_w->write(d, es * n); return; } @{bt} @{D} while (len > 0) { @{iq} fn_00c86d2c(@{BC}, s, k); @{sw} @{wr} }','if (m_sw) { @{bt} @{D} while (len > 0) { @{iq} fn_00c86d2c(@{BC}, s, k); @{sw} @{wr} } } else m_w->write(d, es * n);']),T,[],hk=HKV)
