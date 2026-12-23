import o4i; from o4i import *
import re,os
S=os.environ["S"]
OLD=dict(C); C.clear()
QS2='struct E { int z[5]; u32 k; };\n%sstruct Lt { bool operator()(const El& a, const El& b) const { return %s; } };\nextern "C" __attribute__((noinline)) void stub_%s(El*, int, int, Lt);\nstatic inline void qs(El* p, int d, int h, Lt lt) { %s int i = h; int j = d; El s = p[(d + h) >> 1]; do { while (lt(p[j], s)) j++; while (lt(s, p[i])) i--; if (i >= j) { if (i != j) { El x = p[i]; p[i] = p[j]; p[j] = x; } i--; j++; } } while (j <= i); if (d < i) stub_%s(p, d, i, lt); if (j < h) %s }\nstatic inline void srt(El* p, int n, Lt lt) { if (n > 1) qs(p, 0, n - 1, lt); }\nstruct T { int z[%d]; Ar<El> a; u8 c; };\n'
for a,f,z,pr in (('00e01148','00e00a60',48,0),('00e04c00','00e045b8',84,0),('00e6c538','00e6be80',84,1)):
  C[a]=[]
  el='struct El { int q; E* e; };\n' if pr else 'typedef E* El;\n'
  for k,c in (('a','a->k < b->k'),('b','b->k > a->k')):
    if pr: c=c.replace('a->','a.e->').replace('b->','b.e->')
    for w,(x,y) in enumerate((('for (;;) {','{ d = j; } else break; }'),('top:','{ d = j; goto top; }'))):
      F('x'+a,QS2%(el,c,f,x,f,y,z),'void @(T* t)','if (t->c) { srt(t->a.d, t->a.n, Lt()); t->c = 0; }','if (t->c) { Ar<El>& a = t->a; srt(a.d, a.n, Lt()); t->c = 0; }','u8& c = t->c; if (c) { Ar<El>& a = t->a; srt(a.d, a.n, Lt()); c = 0; }')
      C[a]+=[(l+k+str(w),s.replace('x'+a,a)) for l,s in C.pop('x'+a)]
s=open(S+'/hkok/00f40210.cpp').read() if 'S' in globals() else ''
C['00f40450']=[('a',re.sub(r'// as .*','// as ._ZN1TD0Ev 00f40450',s.replace('struct stub_Bs { virtual ~stub_Bs(); int z[10]; };','struct stub_Bs { u16 size; s16 refs; virtual ~stub_Bs(); int z[9]; void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((stub_Bs*)p)->size, 20); } };')))]
F('00fc67c0','enum R { OK, BAD };\nstruct O { int z[2]; int f; };\nstruct T { int z[2]; Ar<O*> a; Ar<void*> b; };\nextern "C" { void fn_010575a4(void*, O**, int, int); void fn_010575b4(void*, void*); void fn_010575c4(void*, O*, int, int); }\n','R @(T* t, void* s, signed char c)',*[f'{p} fn_010575a4(s, a.d, a.n, 1); Ar<void*>& b = t->b; for (int i = 0; i < b.n; i++) fn_010575b4(s, b[i]); if (c) {{ int n = a.n; for (int i = 0; i < n; i++) fn_010575c4(s, a[i], 1, 0); }} return OK;' for p in ('if (t->a[0] && t->a[0]->f) return BAD; Ar<O*>& a = t->a;','O* o = t->a.d[0]; if (o && o->f) return BAD; Ar<O*>& a = t->a;')])
C['00dde958']=[('a',W+TL+'extern "C" void fn_00c922e8(void*);\ntemplate <class T> struct Hk { T* d; int n; int cap; ~Hk() { if (cap >= 0) fn_00c8f930(tls_00bdd1b0_0.f_0, d, (cap & 0x3fffffff) * sizeof(T), 24); } };\nstruct A0 { u16 size; s16 refs; virtual ~A0() {} void operator delete(void* p) { fn_00c8f930(tls_00bdd1b0_0.f_0, p, ((A0*)p)->size, 40); } int z[2]; };\nstruct A1 { virtual void q(); virtual ~A1() {} };\nstruct E56 { int z[14]; };\nstruct M : A0, A1 { int u[8]; Hk<E56> a; Hk<u16> b; int y[5]; virtual ~M() {} };\nstruct T : M { Hk<void*> c; virtual ~T(); };\nT::~T() { Hk<void*>& b = c; for (int i = 0; i < b.n; i++) fn_00c922e8(b.d[i]); }\n// as ._ZN1TD0Ev 00dde958\n')]
G0=open(S+'/hkok/00c8e768.cpp').read()
i=G0.index('extern "C"',G0.index('void fl(')); 
C['00c8e9f8']=[(k,G0[:i]+'extern "C" void fn_00c8e9f8(T* t) { %s }\n// as .fn_00c8e9f8 00c8e9f8\n'%b) for k,b in (('a','for (int i = 16; i >= 0; i--) if (t->f[i].n) t->fl(i, 0);'),('b','for (int i = 16; i >= 0; i--) if (t->f[i].n != 0) { t->fl(i, 0); }'))]
C['00c8f7b8']=[(k,G0[:i].replace('int z; SY* s;','virtual ~T(); SY* s;')+'T::~T() { %s }\n// as ._ZN1TD1Ev 00c8f7b8\n'%b) for k,b in (('a','for (int i = 16; i >= 0; i--) if (f[i].n) fl(i, 0);'),('b','all();'))]
C['00c8f7b8']=[(l,s.replace('virtual ~T();','virtual ~T(); void all() { for (int i = 16; i >= 0; i--) if (f[i].n) fl(i, 0); }')) for l,s in C['00c8f7b8']]
F('00b89410',VV+'extern "C" __attribute__((noinline)) void stub_00bc8580(void*, const void*, u32);\n','void @(char* d, const char* s, u32 n)',*[f'if (!((u32)s & 15) && !((u32)d & 15) && !(n & 15)) {{ int k = n >> 4; {c%"vf"} }} else if (!((u32)s & 7) && !((u32)d & 7) && !(n & 7)) {{ int k = n >> 3; {c%"u64"} }} else if (!((u32)s & 3) && !((u32)d & 3) && !(n & 3)) {{ int k = n >> 2; {c%"u32"} }} else stub_00bc8580(d, s, n);' for c in ('cp((%s*)d, s, k);','cq((%s*)d, s, k);')])
C['00b89410']=[(l,s.replace('extern "C" void fn','template <class T> static inline void cp(T* d, const void* s_, int k) { const T* s = (const T*)s_; for (int i = 0; i < k; i++) d[i] = s[i]; }\ntemplate <class T> static inline void cq(T* d, const void* s_, int k) { const T* s = (const T*)s_; for (int i = 0; i < k; i++) *d++ = *s++; }\nextern "C" void fn')) for l,s in C['00b89410']]
s=OLD['00f9de28'][0][1]
C['00f9de28']=[(str(k),s.replace('a->rs(j + 1);',r)) for k,r in enumerate(('int m = j + 1; a->rs(m);','j++; a->rs(j);'))]+[(l+'q',t.replace('void rs(int k)','void rs(const int& k)')) for l,t in OLD['00f9de28']]+[(l+'r',re.sub(r'void rs\(int k\) \{.*?n = k; \}','void rs(int k) { if (k > (cap & 0x3fffffff)) gr(k); n = k; } void gr(int k) { int m = k; if (m < (cap & 0x3fffffff) * 2) m = (cap & 0x3fffffff) * 2; fn_010571c4(this, m, 4); }',t)) for l,t in OLD['00f9de28'][:1]]
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,1,34)
    except Exception as e: print(a,'EXC',str(e)[:200])
