from hy5 import *
V=[]
for n,x in {'mem':o,'memA':'struct V3 { hkV a, b, c; } __attribute__((aligned(16)));','arrA':'struct V3 { hkV a[3]; } __attribute__((aligned(16)));','v4A':'struct V3 { V4 a[3]; } __attribute__((aligned(16)));','m2':'struct M3 { hkV a[3]; }; struct V3 : M3 {};','mv':'struct V3 { V4 a, b, c; };','ops':'struct V3 { hkV a, b, c; void operator=(const V3& o) { cp(*this, o); } static void cp(V3& d, const V3& s) { __builtin_memcpy(&d, &s, 48); } };','opc':'struct V3 { hkV a, b, c; void operator=(const V3& o) { __builtin_memcpy(this, &o, 48); } };','opd':'struct R3 { hkV a, b, c; }; struct V3 { R3 r; void operator=(const V3& o) { r = o.r; } };'}.items():
  for m,ps in {'':[], 'a':[fa],'b':[fb],'ab':[fa,fb]}.items(): V.append((n+m,(o,x),*ps))
go('00f6ed18',b,V,m=40)
