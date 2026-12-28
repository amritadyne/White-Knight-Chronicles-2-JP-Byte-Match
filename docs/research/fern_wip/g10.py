from tr import *
import os,itertools,re
from bls import bls
S=os.environ['S']; print(bls('00be2890'))
H='''#include "wkc2_gtree.h"
extern "C" { RefBlock<1>* fn_00be218c(void* x, u32 n); void fn_00bc4b40(void* d, const void* s, u32 n); void fn_010566f4(void* d, u32 n, u32 a, const char* f, int l); }
'''
fs=[]
REF=['struct R : Ref<1> { R(RefBlock<1>* q) { p = q; if (p) p->addref(); } u32 at(int i) const { return (u32)p->e[i].k + *(u32*)p->e[i].a.p; } };','struct R : Ref<1> { R(RefBlock<1>* q) { p = q; if (p) p->addref(); } u32 at(int i) const { RefItem& t = p->e[i]; return *(u32*)t.a.p + t.k; } };','struct R : Ref<1> { R(RefBlock<1>* q) { p = q; if (p) p->addref(); } u32 at(int i) const { return ptr(p->e[i]); } static u32 ptr(const RefItem& t) { return t.k + *(u32*)t.a.p; } };']
BD=['R r(fn_00be218c(x, n)); void* d = (void*)r.at(0); fn_00bc4b40(d, s, (n + 15) & ~15); fn_010566f4(d, n, 16, "f", 128); return r;','R r(fn_00be218c(x, n)); fn_00bc4b40((void*)r.at(0), s, (n + 15) & ~15u); fn_010566f4((void*)r.at(0), n, 16, "f", 128); return r;','R r = fn_00be218c(x, n); u32 d = r.at(0); fn_00bc4b40((void*)d, s, (n + 15) & ~15); fn_010566f4((void*)d, n, 16, "f", 128); return r;']
for r,b,ty in itertools.product(REF,BD,('u32 n','const u32 n','__SIZE_TYPE__ n','void* n_')):
    if ty=='void* n_': b=b.replace('R r','u32 n = (u32)n_; R r',1)
    fs.append(H+r+'\nextern "C" R @(void* x, const void* s, %s) { %s }\n'%(ty,b))
if __name__=='__main__': go('00be21dc',fs,D=60,out=S+'/g_00be21dc.cpp')
