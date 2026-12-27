import re,sys
from pk8 import desc
from pw1 import S
from itertools import permutations,product
a='00ad3c88'
from qm1 import s as s0
s=s0[:s0.rindex('Op* f(T* t')]
s=s.replace('struct V { @T','struct V { void* a; u32 b; u32 c; u64 d; void* e;').replace('@P','a = o.a; b = o.b; c = o.c; d = o.d; e = o.e;')
s=re.sub(r'struct At \{[^}]*\};','struct At { u32 z[5]; int fl; u32 z1[2]; u32 a32; };',s)
s+='''Op* f(T* t, At* at, const char* path, void* d, int k) { Op* o = fn_00acf5e4(t, at); if (@Z) return 0; Op_tw* o2 = (Op_tw*)o; @H @B @K return fn_00ad2178(t, @R); }'''
H=[' '.join(p) for p in permutations(['@1->st = k;','@1->ty = 8;','sn(&@2->nm, path);'])]
B=['if (k == 1) { @1->a144 = d; @1->a192 = d; @1->a128 = 88; @1->a168 = 88; } else { @1->a192 = d; @1->a168 = @X; }',
'if (k == 1) { @1->a144 = d; @1->a192 = d; @1->a128 = @1->a168 = 88; } else { @1->a192 = d; @1->a168 = @X; }',
'if (k != 1) { @1->a192 = d; @1->a168 = @X; } else { @1->a144 = d; @1->a192 = d; @1->a128 = 88; @1->a168 = 88; }',
'if (k == 1) { @1->a144 = d; @1->a128 = 88; @1->a192 = d; @1->a168 = 88; } else { @1->a192 = d; @1->a168 = @X; }']
F='return fail(t, @F, 0x80010707);'
K=['if (@4 || @5 || @6 || @7) '+F,'if (@4 || @5) '+F+' if (@6 || @7) '+F,'if (@4) '+F+' if (@5) '+F+' if (@6) '+F+' if (@7) '+F,'if (@4 || @5 || @6) '+F+' if (@7) '+F,
'if (@4 || @5 || @6 || (at && @Y)) '+F,'if (@4 || @5 || @6) '+F+' if (at) { if (@Y) '+F+' }', 'if (@4 || @5 || @6) '+F+' if (at && (at->fl & 0x3000)) { if (fn_00acf180(at->fl & 0x3000) > 1) '+F+' if ((at->fl & 0x1000) && at->a32 == 0) '+F+' }']
K=[x.replace('@6','@6') for x in K]
o=dict(Z=['unlikely(o == 0)','o == 0'],H=H,B=B,X=['(k == 3) ? 8 : 0','(k != 3) ? 0 : 8','(s64)(k == 3 ? 8 : 0)','k == 3 ? 8ULL : 0ULL','k == 3 ? sizeof(u64) : 0'],K=K,F=['o, o','o, o2','o2, o2','o2, o'],R=['o','o2'])
o['4']=['unlikely(path == 0)','path == 0']; o['5']=['unlikely(*path == 0)','*path == 0']; o['6']=['unlikely(d == 0)','d == 0']
Y0='((at->fl & 0x3000) && (fn_00acf180(at->fl & 0x3000) > 1 || ((at->fl & 0x1000) && at->a32 == 0)))'
o['7']=['(at && %s)'%Y0,'badx(at)','unlikely(badx(at))']; o['Y']=[Y0]
s=s.replace('Op* f(T* t','static inline bool badx(At* at) { return at && %s; }\nOp* f(T* t'%Y0)
o['1']=['o','o2']; o['2']=['o','o2']; o['U']=['u8','s8']
s=s.replace('(*(const u8*)path','(*path')
def g(c):
    x=s
    for k in 'ZHBKXFR45671Y2': x=x.replace('@'+k,c[k])
    x=x.replace('*path == 0','*(const u8*)path == 0' if c['U']=='u8' else '*path == 0')
    return x
def go():
    import bat; open('build/try/qq.cpp','w').write(bat.PRE+g({k:v[0] for k,v in o.items()})+'\n// as ._Z1f 00ad3c88\n')
    desc(a,o,g,85)
