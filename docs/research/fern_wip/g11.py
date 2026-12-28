from tr import *
import os,itertools,re
S=os.environ['S']
H='''#include "wkc2_gtree.h"
extern "C" { RefBlock<1>* fn_00be218c(void* x, u32 n); void fn_00bc4b40(void* d, const void* s, u32 n); void fn_010566f4(void* d, u32 n, u32 a, const char* f, int l); }
'''
fs=[]
CT=['p = q; if (p) p->addref();','p = q; if (q) q->addref();']
GET=['p','*(RefBlock<1>**)(u32)this','((RefBlock<1>*)*(u32*)this)','u_(this)','v_()']
AT=['RefItem& t = G->e[i]; return *(u32*)t.a.p + t.k;','RefItem* t = G->e + i; return *(u32*)t->a.p + t->k;','RefItem* t = (RefItem*)((u32)G + 4); return *(u32*)t[i].a.p + t[i].k;','RefItem* t = (RefItem*)((char*)G + 4) + i; return *(u32*)t->a.p + t->k;','u32 t = (u32)G + 4; return *(u32*)((RefItem*)t)->a.p + ((RefItem*)t)->k;','return ad(G->e[i]);','return ad(it(i));','return adp((u32)&G->e[i]);']
BD=['R r(fn_00be218c(x, n)); void* d = (void*)r.at(0); fn_00bc4b40(d, s, (n + 15) & ~15); fn_010566f4(d, n, 16, "f", 128); return r;','R r(fn_00be218c(x, n)); RefItem& y = r.it(0); void* d = (void*)R::ad(y); fn_00bc4b40(d, s, (n + 15) & ~15); fn_010566f4(d, n, 16, "f", 128); return r;']
for c,g,a,b in itertools.product(CT,GET,AT,BD):
    fs.append(H+('struct R : Ref<1> { R(RefBlock<1>* q) { %s }\n    static RefBlock<1>* u_(const R* t) { union { u32 u; const R* r; } x; x.r = t; return ((const R*)x.u)->p; }\n    RefBlock<1>* v_() const { union { u32 u; RefBlock<1>* r; } x; x.u = *(const u32*)&p; return x.r; }\n    static u32 ad(const RefItem& t) { return *(u32*)t.a.p + t.k; } static u32 adp(u32 q) { return ad(*(RefItem*)q); }\n    RefItem& it(int i) const { return G->e[i]; }\n    u32 at(int i) const { %s }\n};\nextern "C" R @(void* x, const void* s, u32 n) { %s }\n'%(c,a,b)).replace('G->',g+'->').replace('(u32)G','(u32)'+g).replace('(char*)G','(char*)'+g).replace('ad(G','ad('+g))
if __name__=='__main__': go('00be21dc',fs,D=60,out=S+'/g_00be21dc.cpp')
