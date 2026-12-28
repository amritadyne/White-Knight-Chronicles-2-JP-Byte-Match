from hv1 import *; import gmk
s=open(S+'/hp/jd3.cpp').read(); init('00e030f8',s)
c='struct AA { u32 d; int n; int c; AA() : d(0), n(0), c(0x80000000) {} }; '; assert c in s
A='struct Ar { void* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };'
s=s.replace(c,'')
V={'same type, other class':'struct AA { void* d; int n; int c; AA() : d(0), n(0), c(0x80000000) {} }; ','char*':'struct AA { char* d; int n; int c; AA() : d(0), n(0), c(0x80000000) {} }; ','int':'struct AA { int d; int n; int c; AA() : d(0), n(0), c(0x80000000) {} }; ','u32 n':'struct AA { void* d; u32 n; int c; AA() : d(0), n(0), c(0x80000000) {} }; ','order':'struct AA { void* d; int n; int c; AA() : d(0), n(0), c(0x80000000) {} void q(); }; ','tpl':'template <class T> struct A_ { T* d; int n; int c; A_() : d(0), n(0), c(0x80000000) {} }; typedef A_<char> AA; '}
J=[(s.replace('struct Ph : Wb',v+'struct Ph : Wb'),k) for k,v in V.items()]
ev(J,out='hp/jd4')
