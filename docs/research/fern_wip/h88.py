from h69 import *
W='#include "wkc2.h"\n'; E='extern "C" {\n'
T={}
OK={'a':'inline bool ready() { if (!ok) return false; if (!res) return false; if (!list) return false; if (!n) return false; return fn_0037a360(res); }','b':'inline bool ready() { return ok && res && list && n && fn_0037a360(res); }'}
for (rk,rd),c in itertools.product(OK.items(),('u32','int')):
 for i,dc in enumerate(['int lo = 0; int hi = a->n - 1; int m;','int hi = a->n - 1; int lo = 0; int m;','int m; int lo = 0; int hi = a->n - 1;','int m; int hi = a->n - 1; int lo = 0;','int lo, hi, m; hi = a->n - 1; lo = 0;','I* e; int lo = 0; int hi = a->n - 1; int m;']):
  for j,mm in enumerate(['mid(lo, hi)','mid2(lo, hi)','half(hi - lo + 1) + lo','lo + (cnt(lo, hi) >> 1)','(cnt(lo, hi) >> 1) + lo']):
   for k,l in enumerate(['while (lo <= hi) { m = MM; I* e = &a->list[m]; TT }','while (lo <= hi) { m = MM; I* e = a->list + m; TT }','for (; lo <= hi;) { m = MM; TA }','I* p = a->list; while (lo <= hi) { m = MM; I* e = &p[m]; TT }','I* p = a->list; while (lo <= hi) { m = MM; TP }','while (hi >= lo) { m = MM; I& r = a->list[m]; TR }']):
    TT='if (e->key == key) return e; if (key < e->key) hi = m - 1; else lo = m + 1;'
    TA=TT.replace('e->key','a->list[m].key').replace('return e','return &a->list[m]'); TP=TA.replace('a->list','p'); TR=TT.replace('e->key','r.key').replace('return e','return &r')
    b=(dc+' '+l).replace('MM',mm).replace('TT',TT).replace('TA',TA).replace('TP',TP).replace('TR',TR)
    T[f'{rk}{c[0]}{i}{j}{k}']=W+E+'struct I { '+c+' key; u32 b, c; };\nstatic inline int mid(int lo, int hi) { return lo + ((hi - lo + 1) >> 1); }\nstatic inline int mid2(int lo, int hi) { int n = hi - lo + 1; return (n >> 1) + lo; }\nstatic inline int half(int n) { return n >> 1; }\nstatic inline int cnt(int lo, int hi) { return hi - lo + 1; }\nstruct Q;\nbool fn_0037a360(Q*); }\nstruct A { char p[60]; Q* res; I* list; u32 x; int n; char q[27]; u8 ok; '+rd+' };\nextern "C" I* fn_00438f0c(A* a, u32 key) { if (!a->ready()) return 0; '+b+' return 0; }\n'
sv(0x438f0c,T,6)
T={}
for i,l in enumerate(['T* e = 0; if (id) { L& l = a->l; int k = 0; for (e = l.first(); e; e = l.next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) break; } } } return e;','if (!id) return 0; L& l = a->l; int k = 0; T* e = l.first(); for (; e; e = l.next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) break; } } return e;','T* e = 0; if (id) { int k = 0; for (e = a->first(); e; e = a->next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) break; } } } return e;','T* e = 0; if (!id) return e; L& l = a->l; int k = 0; for (e = l.first(); e; e = l.next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) return e; } } return e;','T* r = 0; if (id) { L& l = a->l; int k = 0; for (T* e = l.first(); e; e = l.next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) { r = e; break; } } } } return r;','if (!id) return 0; L* l = &a->l; int k = 0; for (T* e = l->first(); e; e = l->next(e)) { if (id == fn_00330e20(e)) { if (k++ == n) return e; } } return 0;']):
  for j,at in enumerate(['if (i == 0) return 0; return &pool->base[i - 1];','return i ? &pool->base[i - 1] : 0;','if (i) return &pool->base[i - 1]; return 0;','T* r = 0; if (i) r = &pool->base[i - 1]; return r;']):
   for ut in ('u16','u32'):
    for rt in ('T*','u32'):
        if rt!='T*': X=l.replace('return e','return (u32)e').replace('return r','return (u32)r')
        else: X=l
        T[f'{i}{j}{ut}{rt}']=W+'struct T { u32 z; char p[208]; u16 next; };\nstruct P { T* base; };\nstruct L { u16 head; u16 a, b, c, d, e; P* pool; inline T* at(UT i) { '.replace('UT',ut)+at+' } inline T* first() { return at(head); } inline T* next(T* e) { return at(e->next); } };\nstruct A { char p[16]; L l; inline T* first() { return l.first(); } inline T* next(T* e) { return l.next(e); } };\nextern "C" int fn_00330e20(T*);\nextern "C" '+rt+' fn_0031ac30(A* a, int id, int n) { '+X+' }\n'
sv(0x31ac30,T,6)
