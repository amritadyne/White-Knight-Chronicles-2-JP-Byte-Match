import nn5; from nn5 import *
import mab,sweep,sys
sweep.flags(['-O3'])
def st(sig,n,ps):
    return 'extern "C" { static __attribute__((noinline)) int %s(%s) { int r; __asm__("" : "=r"(r) : %s); stub_any(); return r; } }\n'%(n,', '.join('%s a%d'%(t,i) for i,t in enumerate(ps)),', '.join('"r"(a%d)'%i for i in range(len(ps))))
BA=st(0,'fn_00b75ba0',['u64','u64','u32*','int','u32*','u32*']); A4=st(0,'fn_00b759a4',['u64','u64','u32','u32','u64','u16','u16'])
def fix(s):
    s=re.sub(r'extern "C" int fn_00b75ba0\([^)]*\);',lambda m:BA,s); return re.sub(r'extern "C" int fn_00b759a4\([^)]*\);',lambda m:A4,s)
def go(a,L):
    for i,(l,s) in enumerate(L):
        r=sweep.one((a,900+i,l,s))
        if r[0]==0: sweep.keep(r[2],a); print(a,i,'KEPT'); return
        print(a,i,r[0],end='; ')
    print()
X=[(l,s) for l,s in F['00b75f94'][:12:3]]; Y=F['00b76130']
F.clear()
for l,s in X: C('00b75f94','P1QP1Rjjtt',fix(body(s)))
if __name__=='__main__':
    go('00b75f94',F['00b75f94'])
    F.clear()
    U=[(l,fix(body(s))) for l,s in Y]
    for l,b in U: C('00b76130','yyPjyi' if 'f(u64 q' in b else 'P1QS0_Pjyi',b)
    go('00b76130',F['00b76130'][:36]+F['00b76130'][72:100])
