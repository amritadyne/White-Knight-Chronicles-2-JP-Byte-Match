import os,sys,random,itertools;S=os.environ['S'];from swd import *;import bat
from multiprocessing.pool import ThreadPool
H='#define GS_TIDY_CALL\n#define GV_AI __attribute__((always_inline))\n'+open(S+'/gs2.h').read().replace('tidyo(false, 0);','T::tidy(this, false, 0);').replace('tidyo(true, 0);','T::tidy(this, true, 0);')+open(S+'/vh1.h').read()
W=open(S+'/vh2.h').read()
AX={
 'ufn':[None,
  'GV_AI static void ufilln(T* a, u32 n, const T& v) { T* nx = a; try { while (0 < n) { construct(a, v); --n; ++a; } } catch (...) { for (; nx != a; ++nx) destroy1(nx); throw; } }',
  'GV_AI static void ufilln(T* p, u32 n, const T& v) { T* a = p; try { for (; 0 < n; --n, ++a) construct(a, v); } catch (...) { for (; p != a; ++p) destroy1(p); throw; } }',
  'GV_AI static void ufilln(T* a, u32 n, const T& v) { T* nx = a; try { for (; n != 0; n--, a++) construct(a, v); } catch (...) { for (; nx != a; ++nx) destroy1(nx); throw; } }',
  'GV_AI static void ufilln(T* a, u32 n, const T& v) { T* nx = a; try { for (; 0 < n; --n, ++a) construct(a, v); } catch (...) { destroy(nx, a); throw; } }',
  'GV_AI static void ufilln(T* a, u32 n, const T& v, int) { T* nx = a; try { for (; 0 < n; --n, ++a) construct(a, v); } catch (...) { for (; nx != a; ++nx) destroy1(nx); throw; } } GV_AI static void ufilln(T* a, u32 n, const T& v) { ufilln(a, n, v, 0); }'],
 'uf':[None,
  'GV_AI static T* ufill(T* p, u32 n, const T& v) { T* r = p + n; ufilln(p, n, v); return r; }',
  'GV_AI static T* ufill(T* p, const u32 n, const T& v) { ufilln(p, n, v); T* r = p + n; return r; }',
  'GV_AI static T* ufill(T* p, u32 n, const T& v) { ufilln(p, n, v); return (T*)((char*)p + n * sizeof(T)); }',
  'GV_AI static T* ufill(T* p, u32 n, const T& v) { ufilln(p, n, v); return &p[n]; }'],
 'uc':[None,'GV_AI static T* ucopy(const T* a, const T* b, T* d) { T* nx = d; try { for (; a != b; ++d, ++a) construct(d, *a); } catch (...) { for (; nx != d; ++nx) destroy1(nx); throw; } return d; }','GV_AI static T* ucopy(void* a_, T* b, T* d) { T* a = (T*)a_; T* nx = d; try { for (; a != b; ++d, ++a) construct(d, *a); } catch (...) { for (; nx != d; ++nx) destroy1(nx); throw; } return d; }','GV_AI static T* ucopy(T* a, T* b, void* d_) { T* d = (T*)d_; T* nx = d; try { for (; a != b; ++d, ++a) construct(d, *a); } catch (...) { for (; nx != d; ++nx) destroy1(nx); throw; } return d; }','GV_AI static T* ucopy(T* a, T* b, T* d) { T* nx = d; try { for (; a != b; ++d, ++a) construct(d, *a); } catch (...) { destroy(nx, d); throw; } return d; }','GV_AI static T* ucopy(T* a, T* b, T* d) { T* nx = d; try { while (a != b) { construct(d, *a); ++d; ++a; } } catch (...) { while (nx != d) { destroy1(nx); ++nx; } throw; } return d; }','GV_AI static T* ucopy(T* a, T* b, T* d) { T* nx = d; try { for (; a != b; a++, d++) construct(d, *a); } catch (...) { for (; nx != d; nx++) destroy1(nx); throw; } return d; }','GV_AI static T* ucopy(T* a, T* b, T* d) { T* nx = d; try { for (; a != b; ++d, ++a) construct(d, *a); } catch (...) { for (; nx != d; ++nx) destroy1(nx); throw; } return d; }'],
 'des':[None,'GV_AI static void destroy(T* a, T* b) { for (; a != b; ++a) destroy1(a); }','GV_AI static void destroy(T* a, T* b) { while (a != b) { destroy1(a); ++a; } }','GV_AI static void des_(T* a, T* b) { for (; a != b; ++a) destroy1(a); } GV_AI static void destroy(T* a, T* b) { des_(a, b); }',
'GV_AI static void destroy(void* a_, T* b) { T* a = (T*)a_; for (; a != b; ++a) destroy1(a); }','GV_AI static void destroy(const T* a, const T* b) { for (; a != b; ++a) destroy1((T*)a); }','GV_AI static void destroy(T* a, T* b) { for (T* q = (T*)(u32)a; q != b; ++q) destroy1(q); }','GV_AI static void destroy(T* a, T* b) { const T* q = a; for (; q != b; ++q) destroy1((T*)q); }'],
 'fil':[None,'GV_AI static void fill(T* a, T* b, const T& v) { for (; a != b; ++a) a->assign(v, 0, (u32)-1); }','GV_AI static void fill(T* a, T* b, const T& v) { T* q = a; for (; q != b; ++q) *q = v; }','GV_AI static void fill(T* a, T* const b, const T& v) { while (a != b) { *a = v; ++a; } }','GV_AI static void fill(void* a, T* b, const T& v) { for (T* q = (T*)a; q != b; ++q) *q = v; }','GV_AI static void fill(T* a, T* b, const T& v) { for (; a != b; ++a) *a = v; }','GV_AI static void fil_(T* a, T* b, const T& v) { for (; a != b; ++a) *a = v; } GV_AI static void fill(T* a, T* b, const T& v) { fil_(a, b, v); }'],
 'cb':[None,'GV_AI static void copyb(T* a, T* b, T* d) { for (; a != b;) { --d; --b; *d = *b; } }','GV_AI static void copyb(T* a, T* b, void* d_) { T* d = (T*)d_; while (a != b) *--d = *--b; }','GV_AI static void copyb(T* a, void* b_, T* d) { T* b = (T*)b_; while (a != b) *--d = *--b; }','GV_AI static T* copyb(T* a, T* b, T* d) { while (a != b) *--d = *--b; return d; }','GV_AI static void cpb_(T* a, T* b, T* d) { while (a != b) *--d = *--b; } GV_AI static void copyb(T* a, T* b, T* d) { cpb_(a, b, d); }'],
 'grow':[None,'  n += size(); if (f != 0) { destroy(f, l); deallocate(f, e - f); } e = nv + cap; l = nv + n; f = nv;','  u32 k = size() + n; if (f != 0) { destroy(f, l); deallocate(f, e - f); } e = nv + cap; l = nv + k; f = nv;','  n += size(); if (f != 0) { destroy(f, l); deallocate(f, capacity()); } e = nv + cap; l = nv + n; f = nv;','  if (f != 0) { n += l - f; destroy(f, l); deallocate(f, e - f); } e = nv + cap; l = nv + n; f = nv;','  n = size() + n; T* q = f; if (q != 0) { destroy(q, l); deallocate(q, e - q); } e = nv + cap; l = nv + n; f = nv;'],
 'mid':[None,'  fill(base(w), l - n, tmp);','  T* t = l - n; fill(base(w), t, tmp);'],
 'site':list(range(1024)),
 'pwd':['T* pw = base(w);','T* pw = (T*)(void*)w.p;','T* pw = (T*)(u32)w.p;','const T* pw_ = w.p; T* pw = (T*)pw_;','T* pw = w.p;','T* pw = (T*)w.p;','T* const pw = base(w);','T* pw; pw = base(w);'],
 'pwp':[0,1],
 'old':[None,1,2,3],
 'bw':['base(w)','w.p','base_(w)'],
 'sz':[None,'u32 size() const { if (f == 0) return 0; return l - f; }','u32 size() const { return f ? l - f : 0; }'],
 'con':[None,'static void construct(T* p, const T& v) { void* q = p; ::new (q) T(v); }','GV_AI static void con_(T* p, const T& v) { new (p) T(v); } static void construct(T* p, const T& v) { con_(p, v); }'],
 'd1':[None,'static void destroy1(const T* p) { p->~T(); }','static void destroy1(T* p) { T::T::tidy(p, true, 0); }','static void destroy1(T* p) { p->~T(); }'],
 'base':[None]+['static T* base(const It& i) { return i.p; }','static T* base(It i) { return (T*)(void*)i.p; }','static T* base(It i) { return (T*)(u32)i.p; }','static T* const base(It i) { return i.p; }','static T* base(It i) { return (T*)i.p; }'],
 'mem':[None],
 'last':[None,'u32','const T*','void*','char*'],
}
ORIG={'uc':'  GV_AI static T* ucopy(','des':'  static void destroy(T* a','fil':'  static void fill(','cb':'  static void copyb(','base':'  static T* base(','ufn':'  GV_AI static void ufilln(','uf':'  GV_AI static T* ufill(','d1':'  static void destroy1(','sz':'  u32 size() const','con':'  static void construct(',}
def cut(w,st):
    i=w.index(st); j=w.index('{',i); d=0
    while 1:
        if w[j]=='{': d+=1
        if w[j]=='}':
            d-=1
            if d==0: break
        j+=1
    e=j+1
    if w[e]==';': e+=1
    return i,e
def mk(c,w=None):
    w=w or W
    for k,i in c.items():
        if k in('site','pwd','pwp','old','mem','last','grow','mid','bw'): continue
        if AX[k][i]:
            a,b=cut(w,ORIG[k]); w=w[:a]+'  '+AX[k][i]+w[b:]
    M=AX['mem'][c.get('mem',0)]
    if M:
        w=w.replace('struct It { T* p;','struct It { %s p;'%M).replace('p(q)','p((%s)q)'%M).replace('p = q','p = (%s)q'%M).replace('Ic { T* p;','Ic { %s p;'%M).replace('return i.p;','return (T*)i.p;').replace('p - o.p','(T*)p - (T*)o.p').replace('t.p += n','t.p = (%s)((T*)t.p + n)'%M).replace('w.p - begin().p','(T*)w.p - (T*)begin().p').replace('w - begin()','(T*)w.p - (T*)begin().p').replace('begin() + o','It((T*)begin().p + o)').replace('begin().p + o)','begin().p + o)')
    g=AX['grow'][c['grow']]
    if g: i=w.index('    n += size();'); j=w.index('f = nv;',i)+7; w=w[:i]+g+w[j:]
    g=AX['mid'][c['mid']]
    if g: w=w.replace('    fill(base(w), l - n, tmp);',g)
    if c['bw']: i=w.index('::insert_n('); w=w[:i]+w[i:].replace('base(w)',AX['bw'][c['bw']]); w=w.replace('  static T* base(','  static T* base_(const It& i) { return (T*)i.p; }\n  static T* base(',1)
    if c.get('old'):
        o=c['old']
        if o==1: w=w.replace('else if ((u32)(l - ','else { T* old = l; if ((u32)(old - ').replace('    T* old = l;\n','').rstrip()[:-1].rstrip()+' } }\n'
        if o==2: w=w.replace('    T* old = l;\n    l = ucopy(old - n, old, l);','    T* old = l;\n    l = ucopy(old - n, old, old);')
        if o==3: w=w.replace('    T* old = l;\n','    T* old; old = l;\n')
    if c.get('site'):
        b=c['site']; i=w.index('::insert_n('); h,t=w[:i],w[i:]; X=AX['bw'][c['bw']]; q=t.split(X); t=q[0]
        for j,z in enumerate(q[1:]): t+=('pw' if b>>j&1 else X)+z
        D='  '+AX['pwd'][c['pwd']]+'\n'
        t=t.replace('  T tmp(v,',D+'  T tmp(v,',1) if c['pwp']==0 else t.replace('  if (n == 0)',D+'  if (n == 0)',1)
        w=h+t
    Q=AX['last'][c.get('last',0)]
    if Q:
        w=w.replace('  int al; T *f, *l, *e;','  struct Pt { %s v; operator T*() const { return (T*)v; } Pt& operator=(T* p) { v = (%s)p; return *this; } };\n  int al; Pt f, l, e;'%(Q,Q)).replace('l += n;','l = l + n;')
    if 'begin()' in w and 'It begin()' not in w: w=w.replace('  It end()','  It begin() { return It(f); }\n  It end()',1)
    if 'w - begin()' in w and 'operator-' not in w: w=w.replace('w - begin()','w.p - begin().p').replace('begin() + o','It(begin().p + o)')
    return w
PB='''
struct Own { int a[5]; Vec<Str> v; };
extern "C" void fn_00c393c0(Own* o, const char* q) { o->v.push_back(Str(q)); }
'''
def pb(c): return H+mk(c).replace('void insert_n(It w, u32 n, const T& v);','void insert_n(It w, u32 n, const T& v) __asm__("fn_00c38a88");')+PB
def ins(c): return H+mk(c)+'template void Vec<Str>::insert_n(Vec<Str>::It w, u32 n, const Str& v);\n'
