from k3 import *
import os,sys,random,time
S=os.environ['S']
print('-----')
CM='// Table of slots linked by 1-based 16-bit indices: the destructor moves every used slot to the free list.\n'
D=dict(
 AT=['En* at(u16 i) const { return i ? &b->d[i - 1] : 0; }','En* at(u16 i) const { if (i == 0) return 0; return b->d + i - 1; }','En* at(const u16& i) const { if (i) return &b->d[i - 1]; return 0; }','En* at(u32 i) const { return i ? &b->d[i - 1] : 0; }'],
 IX=['u16 ix(En* e) const { return e != 0 ? ((u32)e - (u32)b->d) / sizeof(En) + 1 : 0; }','u16 ix(En* e) const { if (!e) return 0; return ((u32)e - (u32)b->d) / sizeof(En) + 1; }','u32 ix(En* e) const { return e != 0 ? ((u32)e - (u32)b->d) / sizeof(En) + 1 : 0; }','u16 ix(En* e) const { u16 r = 0; if (e) r = ((u32)e - (u32)b->d) / sizeof(En) + 1; return r; }','u16 ix(const En* e) const { return e == 0 ? 0 : (u16)(((u32)e - (u32)b->d) / sizeof(En) + 1); }'],
 IN=['v = d; k = 0; nx = 0; pv = 0;','k = 0; v = d; nx = 0; pv = 0;','k = 0; v = d; pv = 0; nx = 0;','v = d; k = 0; pv = 0; nx = 0;'],
 LP=['En* last = 0; for (En* e = first; e; ) { last = e; En* n = at(e->nx); e->init(df); e->nx = ix(n); e = n; }',
 'En* last = 0; En* e = first; while (e) { last = e; En* n = at(e->nx); e->init(df); e->nx = ix(n); e = n; }',
 'En* last = 0; En* n; for (En* e = first; e; e = n) { last = e; n = at(e->nx); e->init(df); e->nx = ix(n); }',
 'En* last = 0; for (En* e = first; e; ) { last = e; u16 i = e->nx; En* n = at(i); e->init(df); e->nx = ix(n); e = n; }',
 'En* last = 0; for (En* e = first; e; ) { last = e; En* n = at(e->nx); e->init(df); setn(e, n); e = n; }',
 'En* last = 0; for (En* e = first; e; ) { last = e; En* n = next(e); e->init(df); setn(e, n); e = n; }',
 'En* last = 0; for (En* e = first; e; ) { last = e; En* n = next(e); rs(e); setn(e, n); e = n; }',
 'En* last = 0; for (En* e = first; e; ) { last = e; u16 i = e->nx; e->init(df); En* n = at(i); e->nx = ix(n); e = n; }',
 'En* last = 0; for (En* e = first; e; ) { last = e; u16 i = e->nx; e->init(df); En* n = at(i); setn(e, n); e = n; }',
 'En* last = 0; for (En* e = first; e; ) { last = e; En* n = next(e); rs(e); setn(last, n); e = n; }',
 'En* last = 0; if (first) { En* e = first; do { last = e; En* n = at(e->nx); e->init(df); e->nx = ix(n); e = n; } while (e); }'],
 FI=['En* first = at(u.hd);','En* first = 0; first = at(u.hd);','En* const first = at(u.hd);'],
 TL=['En* t = at(f.tl); if (t) { t->nx = ix(first); f.tl = ix(last); f.n += u.n; } else { f = u; }',
     'En* t = at(f.tl); if (t) { t->nx = ix(first); f.tl = ix(last); f.n += u.n; } else { f.hd = u.hd; f.tl = u.tl; f.n = u.n; }',
     'if (En* t = at(f.tl)) { setn(t, first); f.tl = ix(last); f.n = f.n + u.n; } else { f = u; }',
     'En* t = at(f.tl); if (!t) { f = u; } else { t->nx = ix(first); f.tl = ix(last); f.n += u.n; }'],
 CL=['u.n = 0; u.hd = 0; u.tl = 0;','u.hd = 0; u.tl = 0; u.n = 0;','u.clear();','u.n = u.hd = u.tl = 0;','u.tl = 0; u.hd = 0; u.n = 0;'],
 MS=['if (ex) fn_00bc2f30((char*)b->d + ex, 0, cap * 2);','if (ex) fn_00bc2f30((void*)((u32)b->d + ex), 0, cap * 2);','if (ex) fn_00bc2f30((void*)(ex + (u32)b->d), 0, cap * 2);','if (u16* g = gen()) fn_00bc2f30(g, 0, cap * 2);','if (ex) fn_00bc2f30(ex + (char*)b->d, 0, cap * 2);'],
 W=['~T() { t.removeAll(); }','~T() { Ta& q = t; q.removeAll(); }','void all() { t.removeAll(); } ~T() { all(); }'],
 DF=['u32','void*'],
 CP=['','Li& operator=(const Li& o) { hd = o.hd; tl = o.tl; n = o.n; return *this; }'],
)
K=list(D)
def mk(d,a):
    x='''extern "C" void* fn_00bc2f30(void*, int, u32);
void operator delete(void* p) throw() __asm__("fn_01056574");
struct En { VT v; u32 k; u16 nx; u16 pv; void init(VT d) { @IN } };
struct Bl { En* d; };
struct Li { u16 hd, tl, n; @CP void clear() { n = 0; hd = 0; tl = 0; } };
struct Ta { Li u; Li f; Bl* b; u32 ex; u8 id; u8 q; u16 cap; VT df;
  @AT
  @IX
  u16* gen() const { return ex ? (u16*)((char*)b->d + ex) : 0; }
  En* next(En* e) const { return at(e->nx); } void rs(En* e) { e->init(df); }
  void setn(En* e, En* n) { e->nx = ix(n); }
  void removeAll() { @FI @LP @TL @CL @MS } };
struct T { virtual @W; Ta t; };
'''
    for k in sorted(K,key=len,reverse=True): 
        if k!='DF': x=x.replace('@'+k,d[k])
    if d['W'].startswith('void all'): x=x.replace('virtual void all() { t.removeAll(); } ~T()','void all() { t.removeAll(); } virtual ~T()')
    n='tab_'+a
    x=x.replace('VT',d['DF'])
    import re
    x=re.sub(r'\bT\b',n,x)
    # force emission without extra symbols: out-of-line destructor
    m=re.search(r'virtual ~%s\(\) \{ (.*?) \}'%n,x)
    x=x.replace(m[0],'virtual ~%s()'%n)+'%s::~%s() { %s }\n'%(n,n,m[1])
    return W+x
def climb(a,secs,seed,th=3,n=30,start=None):
    random.seed(seed); best=None; t0=time.time(); seen=set()
    cur={k:random.choice(D[k]) for k in K}; cs=9999
    if start: cur.update(start)
    sy='_ZN12tab_%sD%dEv'%(a,0 if a=='00c2be40' else 1)
    while time.time()-t0<secs:
        ps=[]
        for _ in range(n):
            d=dict(cur)
            for k in random.sample(K,random.choice((1,1,2,3))): d[k]=random.choice(D[k])
            t=tuple(d[k] for k in K)
            if t in seen: continue
            seen.add(t); ps.append(d)
        if not ps: cur={k:random.choice(D[k]) for k in K}; continue
        r=go(a,[mk(d,a) for d in ps],D=0,th=th,sym=sy,out=S+'/tmp_%s.cpp'%a)
        if r[0]<cs: cs=r[0]; cur=ps[r[1]]
        if best is None or r[0]<best[0]: best=(r[0],r[3]); open(S+'/h_%s.cpp'%a,'w').write(r[3]); print('**',a,r[0],r[2],{k:D[k].index(cur[k]) for k in K})
        if best[0]==0: open(S+'/q3/sg_%s.cpp'%a,'w').write(CM+r[3]); break
    return best
if __name__=='__main__': climb(sys.argv[1],float(sys.argv[2]),int(sys.argv[3]))
