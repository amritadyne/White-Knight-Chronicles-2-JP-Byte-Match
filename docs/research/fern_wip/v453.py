import re,itertools
h='''#include "wkc2.h"
extern "C" {
%(RT)s fn_0037a360(void*);
static %(R)s __attribute__((noinline)) stub_0045163c(void* p0, u32 p1, u32 p2, void* p3, u8 p4) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return (%(R)s)r; }
struct T { char pad_0[4]; %(P)s f_4; char pad_8[84]; %(P)s f_5c; char pad_60[4]; %(P)s f_64; %(M)s };
%(R)s fn_00453c04(T* a0, void* a1, int a2) {
%(B)s
}
}
'''
call='stub_0045163c((void*)(a0), (u32)a0->f_5c, (u32)a0->f_64, a1, (u8)a2)'
ok='fn_0037a360((void*)a0->f_4)'
M={'none':'','v1':'bool valid() { return f_4 && f_5c && f_64; }','v2':'bool valid() { if (!f_4) return false; if (!f_5c) return false; if (!f_64) return false; return true; }','v3':'bool valid() { return f_4 && f_5c && f_64 && fn_0037a360((void*)f_4); }','v4':'bool valid() { return f_4 && fn_0037a360((void*)f_4); }','v5':'void* get() { return (void*)f_4; }'}
B={'a':('none',f'if (!a0->f_4) return 0; if (!a0->f_5c) return 0; if (!a0->f_64) return 0; if (!{ok}) return 0; return {call};'),
'b':('v1',f'if (!a0->valid()) return 0; if (!{ok}) return 0; return {call};'),
'c':('v2',f'if (!a0->valid()) return 0; if (!{ok}) return 0; return {call};'),
'd':('v3',f'if (a0->valid()) return {call}; return 0;'),
'e':('v3',f'if (!a0->valid()) return 0; return {call};'),
'f':('v1',f'if (a0->valid() && {ok}) return {call}; return 0;'),
'g':('none',f'if (!a0->f_4) return 0; if (a0->f_5c && a0->f_64 && {ok}) return {call}; return 0;'),
'h':('none',f'if (a0->f_4) {{ if (a0->f_5c && a0->f_64) {{ if ({ok}) return {call}; }} }} return 0;'),
'i':('none',f'{{0}} r = 0; if (a0->f_4 && a0->f_5c && a0->f_64 && {ok}) r = {call}; return r;'),
'j':('v5',f'void* p = a0->get(); if (!p) return 0; if (!a0->f_5c || !a0->f_64) return 0; if (!{ok}) return 0; return {call};'),
'k':('none',f'if (!a0->f_4 || !a0->f_5c || !a0->f_64) return 0; if (!{ok}) return 0; return {call};'),
}
n=0
for (b,(m,x)),R,RT,P in itertools.product(B.items(),('int','bool','void*'),('bool','u8'),('u32','void*')):
    t=h%dict(R=R,RT=RT,P=P,M=M[m],B=x.replace('{0}',R).replace('{{','{').replace('}}','}'))
    open(f'build/try/x/{b}_{R.replace("*","p")}_{RT}_{P.replace("*","p")}.cpp','w').write(t); n+=1
print(n)
