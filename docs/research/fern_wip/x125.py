import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
a='00e05118'; t=open(S+'/keep/hj_00e05118.cpp').read(); print(t[:1500])
AR='struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };'; assert AR in t
O=[t.replace(AR,x) for x in ['struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(1 << 31) {} };','struct Ar { enum { K = 0x80000000 }; T* d; int n; int c; Ar() : d(0), n(0), c(K) {} };','struct Ar { T* d; int n; int c; Ar() { c = 0x80000000; n = 0; d = 0; } };','struct Ar { T* d; int n; int c; Ar() { n = 0; d = 0; c = 0x80000000; } };','struct Ar { T* d; int n; int c; Ar() { d = 0; c = 0x80000000; n = 0; } };','struct Ar { T* d; int n; u32 c; Ar() : d(0), n(0), c(0x80000000) {} };','struct Ar { T* d; int n; int c; Ar() : d(0), n(0) { c = 0x80000000; } };','struct Ar { T* d; int n; int c; inline Ar(); };\ntemplate <class T> Ar<T>::Ar() : d(0), n(0), c(0x80000000) {}']]
O=['typedef unsigned int u32;\n'+o for o in O]
go(a,O)
