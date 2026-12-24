import sys,os
import nb8; from nb8 import *
B2={k:[body(s) for l,s in v] for k,v in F.items()}
F.clear()
from mam import main
P=[]
for s in B2['00b7a5e4']:
  P.append(s.replace('*fn_0105ad88(72) < t->w','gt(t, fn_0105ad88(72))').replace('void f(T* t)','static inline bool gt(T* t, u32* p) { return t->w > *p; }\nvoid f(T* t)'))
  P.append(s.replace('*fn_0105ad88(72) < t->w','t->gt(*fn_0105ad88(72))').replace('u32 w; bool b; };','u32 w; bool b; inline bool gt(const u32& p) const { return w > p; } };'))
C('00b7a5e4','P1T',*P)
C('00b7eec4','Pv',*[s.replace('if (m.lk() != 0) return;','m.lk();') for s in B2['00b7eec4'] if 'return; En' in s])
P=[]
SG='void* f(u32 s, u32 n) { '
for s in B['00b7bf50'][:1]:
  i=s.index('if (!r) {'); tail=s[i:]; h=s[:s.index('void* f(u32')]
  lg=tail[len('if (!r) {'):tail.index('} return r;')]
  P.append(h+SG+'char* m = mg.m; void* r = fn_00b89d40(m, s, n); if (r) return r; %s return 0; }'%lg.replace('mg.m','m'))
  P.append(h+'static inline void lg(char* m, u32 s, u32 n) { %s }\n'%lg.replace('mg.m','m')+SG+'void* r = fn_00b89d40(mg.m, s, n); if (!r) lg(mg.m, s, n); return r; }')
  P.append(h+'static inline void* al(char* m, u32 s, u32 n) { void* r = fn_00b89d40(m, s, n); if (!r) { %s } return r; }\n'%lg.replace('mg.m','m')+SG+'return al(mg.m, s, n); }')
  P.append(h.replace('void* fn_00b89d40','int fn_00b89d40')+SG+'int r = fn_00b89d40(mg.m, s, n); if (!r) { %s } return (void*)r; }'%lg)
  P.append(h+'static inline u32 tt(char* m) { return fn_00b896ec(m); }\n'+SG+'char* m = mg.m; void* r; if ((r = fn_00b89d40(m, s, n)) == 0) { %s } return r; }'%lg.replace('fn_00b896ec(mg.m)','tt(m)'))
  P.append(h.replace('char m[4]; };','char m[4]; inline void* al(u32 s, u32 n) { return fn_00b89d40(m, s, n); } inline u32 tot() { return fn_00b896ec(m); } };').replace('extern "C" { void* fn_00b89d40','').replace('struct Mg {','extern "C" { void* fn_00b89d40(void*, u32, u32); u32 fn_00b896ec(void*); }\nstruct Mg {').replace('(void*, u32, u32); u32 fn_00b896ec(void*); }\nvoid','void') if 0 else h+SG+'char* m = mg.m; void* r = fn_00b89d40(m, s, n); if (!r) { %s } void* q = r; return q; }'%lg.replace('mg.m','m'))
C('00b7bf50','jj',*P)
if __name__=='__main__': main()
