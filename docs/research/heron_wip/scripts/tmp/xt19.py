import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/00342a5c.cpp').read()
o='for (int i = 0; i < cnt; i++) { p++; fn_0003fab4(p, v[i]); }'; assert o in s
F=['p++; q = v; int i = 0; while (i < cnt) { i++; fn_0003fab4(p++, *q++); }','p++; q = v; for (int i = 0; i < cnt; ) { i++; fn_0003fab4(p++, *q++); }','p++; int i = 0; while (i < cnt) { int x = v[i++]; fn_0003fab4(p++, x); }','p++; int i = 0; while (i < cnt) { Sv* w = p++; int x = v[i++]; fn_0003fab4(w, x); }','p++; int i = 0; while (i < cnt) fn_0003fab4(p++, v[i++]);',
'p++; q = v; for (int i = 0; i < cnt; i++) { Sv* w = p; int* z = q; p++; q++; fn_0003fab4(w, *z); }','p++; q = v; int i = 0; while (i < cnt) { i++; Sv* w = p; int* z = q; p++; q++; fn_0003fab4(w, *z); }','p++; for (int i = 0; i < cnt; ) st4(p, v, i);','p++; q = v; for (int i = 0; i < cnt; ) { ++i; fn_0003fab4(p++, *q++); }']
s=s.replace("static inline void st(EE",'static inline void st4(Sv*& p, int* v, int& i) { fn_0003fab4(p++, v[i++]); } static inline void st(EE')
R=sorted((ns(s.replace(o,f)),f) for f in F); print(R)
open('build/heron/uk/00342a5c.cpp','w').write(s.replace(o,R[0][1]))
