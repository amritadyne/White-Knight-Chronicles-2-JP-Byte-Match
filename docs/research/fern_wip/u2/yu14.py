from alt import *
import sys
for a,nm in (('00abb03c','Scheduler cache'),('00ab8cd4','RAM cache')):
 s=open(S+'/keep/hj_%s.cpp'%a).read(); c='if (!g_0141c61c_) stub_00ab8b9c(p, "%s");'%nm
 I='\nstatic inline void* q4() { return (void*)(u32)g_0141c61c_; }\nstatic inline bool q5() { int v = g_0141c61c_; return v > 0; }\nstatic inline bool q6() { return (int)g_0141c61c_ > 0; }\nvoid f('
 L=['{ void* v = (void*)(u32)g_0141c61c_; if (!v) X }','{ void* v = q4(); if (!v) X }','{ s64 v = g_0141c61c_; if (v <= 0) X }','{ short v = g_0141c61c_; if (v <= 0) X }','{ int v = g_0141c61c_; if (v < 1) X }','if (!q5()) X','{ int v = !g_0141c61c_; if (v > 0) X }','{ int v = g_0141c61c_ == 0; if (v == 1) X }','{ int v = g_0141c61c_ != 0; if (v <= 0) X }','{ bool v = !g_0141c61c_; if (v == true) X }','{ int v = !g_0141c61c_; if (v == 1) X }','{ int v = g_0141c61c_ ? 1 : 0; if (v != 1) X }']
 V=[s.replace('extern u8 g_0141c61c_',d).replace('\nvoid f(',I).replace(c,x.replace('X','stub_00ab8b9c(p, "%s");'%nm)) for d in ('extern u8 g_0141c61c_','extern bool g_0141c61c_') for x in L]
 run(a,V,300)
