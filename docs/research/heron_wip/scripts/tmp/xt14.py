import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/0010f794.cpp').read(); b=ns(s); print(b)
def best(L):
    global s,b
    R=[(ns(t),n,t) for n,t in L]
    v,n,t=min(R,key=lambda x:x[0]); print(sorted((r[0],r[1]) for r in R)[:3])
    if v<b: b=v; s=t
best([('swap',s.replace('if (i == u->k20928)','if (u->k20928 == i)'))])
c='{ Y* y = fn_003f701c(k, x->k108); if (y && y->k36 < 0) fn_003f70b4(k, x->k108); }'; assert s.count(c)==2
F=['Y* y = fn_003f701c(k, x->k108); if (y && y->ng()) fn_003f70b4(k, x->k108);','{ Y* y = fn_003f701c(k, x->k108); if (y && (y->k36 & 0x80000000)) fn_003f70b4(k, x->k108); }','if (Y* y = fn_003f701c(k, x->k108)) if (y->k36 < 0) fn_003f70b4(k, x->k108);','ck(k, x);','ck2(k, x);','ck3(k, x->k108);','{ Y* y = fn_003f701c(k, x->k108); if (y) { if (y->k36 < 0) fn_003f70b4(k, x->k108); } }','{ Y* y = fn_003f701c(k, x->k108); if (y && y->ng() != 0) fn_003f70b4(k, x->k108); }']
h='''struct Y { char p[36]; int k36; bool ng() const { return k36 < 0; } };'''
s2=s.replace('struct Y { char p[36]; int k36; };',h).replace('struct S { char p0','static inline void ck(K* k, X* x) { Y* y = fn_003f701c(k, x->k108); if (y && y->k36 < 0) fn_003f70b4(k, x->k108); } static inline bool c2(K* k, int i) { Y* y = fn_003f701c(k, i); return y && y->k36 < 0; } static inline void ck2(K* k, X* x) { if (c2(k, x->k108)) fn_003f70b4(k, x->k108); } static inline void ck3(K* k, int i) { Y* y = fn_003f701c(k, i); if (!y) return; if (y->k36 < 0) fn_003f70b4(k, i); }\nstruct S { char p0')
best([(f,s2.replace(c,f)) for f in F]+[('2'+f,s2[:s2.rindex(c)]+f+s2[s2.rindex(c)+len(c):]) for f in F]+[('1'+f,s2.replace(c,f,1)) for f in F])
i=s.index('if (u->w & 2)'); print(s[i:i+400])
open('build/heron/uk/0010f794.cpp','w').write(s)
