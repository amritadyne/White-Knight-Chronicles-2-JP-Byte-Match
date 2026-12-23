import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad')
from t1 import *
import itertools
D={}
OKS='''
static inline bool fin(float f) { union { float f; u32 i; } u; u.f = f; return (u.i & 0x7f800000) != 0x7f800000; }
static inline HB fin2(const float& f) { return HB((*(const u32*)&f & 0x7f800000) != 0x7f800000); }
static inline HB ok(const vf4& q) { return HB(I(0) && I(1) && I(2)); }
static inline HB ok2(const vf4& q) { const float* f = (const float*)&q; return HB(fin(f[0]) && fin(f[1]) && fin(f[2])); }
static inline HB ok3(const vf4& q) { const float* f = (const float*)&q; return HB(fin2(f[0]) && fin2(f[1]) && fin2(f[2])); }
'''
hs={'c':'struct HB { char m; inline HB() {} inline HB(bool b) { m = b; } inline operator bool() const { return m != 0; } };','q':'struct HB { char m; inline HB() {} inline HB(bool b) { m = b ? 1 : 0; } inline operator bool() const { return m != 0; } inline HB(int b) { m = (char)b; } };'}
for h in hs:
  for cn,cc in {'and':'(I(0) && I(1) && I(2))','nest':'I(0)) if (I(1)) if (I(2)','not':'!(!I(0) || !I(1) || !I(2))','ex':'__builtin_expect(I(0) && I(1) && I(2), 1)','fn':'ok(q)','fnb':'ok2(q)','fnc':'ok3(q)'}.items():
    for bn,b in {'ret':'return HB(E);','tern':'return HB(E ? true : false);','ifs':'if (E) return HB(true); return HB(false);','loc':'HB r(E); return r;','var':'bool r = false; if (E) r = true; return HB(r);','var2':'bool r = E; return HB(r);','int':'int r = E; HB x; x.m = r; return x;','out':'r.m = E; return r;','out2':'r = HB(E); return r;'}.items():
      for tn,tl in {'r':'return HB(false);','x':'HB x; x.m = 0; return x;','o':'r.m = 0; return r;','o2':'r = HB(false); return r;'}.items():
        if ('o' in tn)!=(bn[:3]=='out'): continue
        t='#include "wkc2_vmath.h"\n'+hs[h]+OKS+'\nextern "C" HB fn_00c8e314(const vf4& q, float eps) {\n    '+('HB r; ' if 'o' in tn else '')+'if ('+cc+') { '+b+' }\n    '+tl+'\n}\n'
        t=re.sub(r'I\((\d)\)',r'((((const u32*)&q)[\1] & 0x7f800000) != 0x7f800000)',t).replace('E;','(E);').replace('E ?','(E) ?').replace('(E)','(__builtin_fabsf(hk_elem(hk_dot3(q, q), 0) - 1.0f) < eps)')
        D[f'{h}_{cn}_{bn}_{tn}']=t
print(len(D)); print(run(0xc8e314,D))
