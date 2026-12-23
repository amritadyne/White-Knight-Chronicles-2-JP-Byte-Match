from h69 import *
W='#include "wkc2.h"\n'
ST='extern "C" { static R __attribute__((noinline)) stub_0004def4(int a, int b, int c) { R r; __asm__ volatile ("" : "=m"(r) : "r"(a), "r"(b), "r"(c)); return r; } }\n'
R0={'p':'struct R { float x, y, z, w; };','g':'struct R { float x, y, z, w; inline float g() const { return w; } };','i':'struct R { float x[4]; };','o':'struct R { float x[4]; inline float operator[](int i) const { return x[i]; } };','r':'struct R { float x[4]; inline const float& operator[](int i) const { return x[i]; } };','a':'struct R { float x, y, z, w; inline float operator[](int i) const { return (&x)[i]; } };'}
AC={'p':'.w','g':'.g()','i':'.x[3]','o':'[3]','r':'[3]','a':'[3]'}
T={}
for k,r in R0.items():
  c='stub_0004def4(a, b, c)'
  for j,b in enumerate(['return CC;','R r = CX; return rC;','const R& r = CX; return rC;','R r; r = CX; return rC;']):
    T[k+str(j)]=W+r+'\n'+ST+'extern "C" float fn_0004df8c(int a, int b, int c) { '+b.replace('CC',c+AC[k]).replace('rC','r'+AC[k]).replace('CX',c)+' }\n'
sv(0x4df8c,T,6)
T={}
R=' '.join(f'u32 f{i};' for i in range(10))
for j,b in enumerate(['*a = stub_005947b4(a); return a->f8;','*a = stub_005947b4(a); return a->f9;','R r = stub_005947b4(a); *a = r; return r.f8;','return (*a = stub_005947b4(a)).f8;','R r = stub_005947b4(a); *a = r; return a->f8;']):
  for n,rr in {'u':R,'s':'u32 f0, f1, f2, f3, f4, f5, f6, f7, f8, f9;','a':'struct { u32 f0,f1,f2,f3,f4,f5,f6,f7,f8; }; u32 f9;','c':R+' inline R() {} inline R(const R& o) { '+' '.join(f'f{i} = o.f{i};' for i in range(10))+' } inline R& operator=(const R& o) { '+' '.join(f'f{i} = o.f{i};' for i in range(10))+' return *this; }'}.items():
    T[n+str(j)]=W+'struct R { '+rr+' };\nextern "C" { static R __attribute__((noinline)) stub_005947b4(void* a) { R r; __asm__ volatile ("" : "=m"(r) : "r"(a)); return r; }\nu32 fn_00595de4(R* a) { '+b+' }\n}\n'
sv(0x595de4,T,6)
print('--')
T={k:re.sub(r'return a->f\d;','',re.sub(r'return \(\*a = (.*?)\)\.f8;',r'*a = \1;',t.replace('u32 fn_','void fn_'))) for k,t in T.items()}
sv(0x595de4,{k:t for k,t in T.items() if 'return r.f8' not in t},6)
