from vax import *
T=bat.target('00c393c0'); z=dict((k,0) for k in AX)
base=pb(z)
V={'base':base}
def v(n,*rs):
    s=base
    for a,b in rs:
        assert a in s,(n,a); s=s.replace(a,b)
    V[n]=s
CMP='if (size() < capacity()) l = ufill(l, 1, v); else insert_n(end(), 1, v);'
assert CMP in base
v('swap',(CMP,'if (capacity() <= size()) insert_n(end(), 1, v); else l = ufill(l, 1, v);'))
v('early',(CMP,'if (size() < capacity()) { l = ufill(l, 1, v); return; } insert_n(end(), 1, v);'))
v('itref',('void insert_n(It w,','void insert_n(It w,'),('It end() { return It(l); }','It end() { T* q = l; return It(q); }'))
v('u32arg',('void insert_n(It w, u32 n, const T& v) __asm__','void insert_n(u32 w, u32 n, const T& v) __asm__'),('insert_n(end(), 1, v)','insert_n((u32)end().p, 1, v)'),('::insert_n(It w,','::insert_x(It w,'),('  It end()','  void insert_x(It w, u32 n, const T& v);\n  It end()'))
v('inttmp',('ufill(l, 1, v)','ufill(l, 1u, v)'))
v('ptrsz',('return f == 0 ? 0 : l - f;','return f == 0 ? 0 : (u32)(l - f);'))
v('vol',('struct It { T* p;','struct It { T* volatile p;'))
v('al',('ufilln(T* a, u32 n, const T& v)','ufilln(T* a, u32 n, const T& v, int& al)'),('ufilln(p, n, v)','ufilln(p, n, v, this->al)'),('GV_AI static T* ufill','GV_AI T* ufill'))
v('nocatchloop',('for (; nx != a; ++nx) destroy1(nx); throw','throw'))
v('cl',(CMP,'if (size() < capacity()) { ufilln(l, 1, v); ++l; } else insert_n(end(), 1, v);'))
v('own',('o->v.push_back(Str(q));','Str t(q); o->v.push_back(t);'))
v('own2',('o->v.push_back(Str(q));','Vec<Str>& w = o->v; w.push_back(Str(q));'))
v('own3',('Own* o, const char* q','Own& o, const char* q'),('o->v.','o.v.'))
v('noai',('GV_AI static T* ufill','static T* ufill'),('GV_AI static void ufilln','static void ufilln'))
v('itc',('It(T* q) : p(q) {}','It(T* q) : p(q) {} It(const It& o) : p(o.p) {}'))
v('its',('struct It { T* p;','struct It { T* p; ~It() {}'))
v('lref',('It end() { return It(l); }','T*& last() { return l; } It end() { return It(last()); }'))
v('lref2',('It end() { return It(l); }','T* const& last() const { return l; } It end() { return It(last()); }'),('ufill(l, 1, v)','ufill(last(), 1, v)'),('0 : l - f','0 : last() - f'))
v('itcr',('It(T* q) : p(q) {}','It(T* const& q) : p(q) {}'))
v('ufcr',('T* ufill(T* p, u32 n','T* ufill(T* const& p, u32 n'))
v('sz2',('u32 size() const {','u32 size() const { return l - f; } u32 size_() const {'))
def f(t):
    i,(n,s)=t; r=compf('fn_00c393c0',i,s,['-O2']); return n,(bat.sc(T,r[1]),len(r[1])) if r!='x' else 'ERR'
for x in ThreadPool(4).map(f,list(enumerate(V.items()))): print(x)
print(ERR[:2])
