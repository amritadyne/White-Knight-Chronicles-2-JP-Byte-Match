from g8 import *
import itertools
# inline version as before; method functions; every subset of the preceding ones
CI=C.replace('hkBool isCollisionEnabled(u32 a, u32 b) const __asm__("fn_00f2bc48");','inline hkBool isCollisionEnabled(u32 a, u32 b) const; hkBool bc(u32 a, u32 b) const __asm__("fn_00f2bc48");')
BI=B; BO=B.replace('inline ','',1).replace('::isCollisionEnabled(','::bc(',1)
def go(a,last,pre,**k):
    O=[]
    for m in range(len(pre)+1):
        for q in itertools.combinations(pre,m):
            for l in last:
                O.append(HD+CI+BI+''.join(q)+l); 
    V(a,O,**k)
if __name__=='__main__':
    p=[BO,F1,F2]
    for x in v3: go('00f2cb08',[F3%x],p,show=500)
    p=[BO,F1,F2,F3%v3[1],F4%v4[1]]
    for x in v5: go('00f2d330',[F5%x],p,show=700)
