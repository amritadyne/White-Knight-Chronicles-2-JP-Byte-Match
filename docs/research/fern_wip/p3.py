import re,itertools,json,glob
W=lambda n,t:open(f'build/try/yu/00bf5754_{n}.cpp','w').write(t)
def rep(s,a,b):
    assert a in s,a
    return s.replace(a,b)
l6=open('build/try/yt/00bf5754_l6.cpp').read()
cut=lambda s:(s.index('    static u32 last('),s.index('    void insert_index('))
i,j=cut(l6)
def toref(s):
    s=s.replace('int fn_00bf5754(cache* s, u32 key, u32 v)','int fn_00bf5754(cache* s, u32 key, const resource_ref& v)').replace('int fn_00bf5754(cache* s, u32 key, const resource_ref& v);','int fn_00bf5754(cache* s, u32 key, const resource_ref& v);')
    return s.replace('(u32)&e->value)','e->value)').replace('*(const resource_ref*)v;','v;')
P=l6[:i]+'@U@'+l6[j:]
UP={}
for f in glob.glob('build/try/yt/*_a*.cpp'):
    t=open(f).read(); a,b=cut(t); UP[f[-7:-4]]=t[a:b]
for k,u in UP.items(): W(k,P.replace('@U@',u))
for k in ('a50','a90','a70','a00'):
    W('r'+k,toref(P.replace('@U@',UP[k])))
s=P.replace('@U@',UP['a50'])
W('x1',rep(s,'if (this != &o)','if (&o != this)'))
W('x2',rep(s,'mid = lo + ((hi - lo) >> 1);','mid = lo + (hi - lo) / 2;'))
W('x3',rep(s,'mid = lo + ((hi - lo) >> 1);','mid = ((hi - lo) >> 1) + lo;'))
W('x4',rep(s,'                if (mid <= 0) break;\n                hi = mid - 1;','                if (mid <= 0) break;\n                hi = mid; hi--;'))
