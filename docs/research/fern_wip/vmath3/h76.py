from h69 import *
W='#include "wkc2.h"\n'
def go2(a,st,call,sig,off,name):
  T={}
  R0={'f':('struct R { float x, y, z, w; };','((float*)&r)[%d]'),'c':('struct R { float x, y, z, w; };','*(float*)((char*)&r + 4*%d)'),'v':('struct R { vector float m; inline float g(int i) const { return ((const float*)&m)[i]; } };','r.g(%d)'),'u':('struct R { union { vector float m; float f[4]; }; inline float g(int i) const { return f[i]; } };','r.g(%d)'),
  't':('struct R { float x, y, z, w; inline float g(int i) const { return ((const float*)this)[i]; } };','r.g(%d)'),'T':('struct R { float x, y, z, w; inline const float* p() const { return &x; } inline float g(int i) const { return p()[i]; } };','r.g(%d)'),
  'd':('struct R { float x, y, z, w; inline float g(int i) const { return ((const float*)this)[i]; } inline ~R() {} };','r.g(%d)'),'k':('struct R { float x, y, z, w; inline R() {} inline R(const R& o) { x = o.x; y = o.y; z = o.z; w = o.w; } inline float g(int i) const { return ((const float*)this)[i]; } };','r.g(%d)'),
  'b':('struct B { float x, y, z, w; }; struct R : B { inline float g() const { return w; } };','r.g()'),'q':('struct R { float x, y, z, w; };\nstatic inline float g(const R& r, int i) { return ((const float*)&r)[i]; }','g(r, %d)')}
  for k,(r,ac) in R0.items():
    ac=ac%off if '%' in ac else ac
    for j,b in enumerate([f'return {re.sub(chr(92)+"br"+chr(92)+"b",call,ac)};',f'R r = {call}; return {ac};',f'const R& r = {call}; return {ac};']):
      T[k+str(j)]=W+r+'\n'+st+'extern "C" float '+sig+' { '+b+' }\n'
  sv(a,T,6)
go2(0x4df8c,'extern "C" { static R __attribute__((noinline)) stub_0004def4(int a, int b, int c) { R r; __asm__ volatile ("" : "=m"(r) : "r"(a), "r"(b), "r"(c)); return r; } }\n','stub_0004def4(a, b, c)','fn_0004df8c(int a, int b, int c)',3,'')
go2(0x936f8c,'extern "C" R fn_00bcbec0(u32);\n','fn_00bcbec0(((u32*)a)[4])','fn_00936f8c(void* a)',1,'')
