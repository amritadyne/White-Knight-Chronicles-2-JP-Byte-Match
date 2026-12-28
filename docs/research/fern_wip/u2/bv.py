import bat,os,re
S=os.environ['S']; FL=['-O3','-fno-strict-aliasing','-fno-exceptions']
g=lambda a:open(S+'/keep/hj_%s.cpp'%a).read()
def R(s,*p):
    for a,b in p:
        assert a in s,a; s=s.replace(a,b)
    return s
def go(a,V):
    r,D=bat.score(a,V,n=1,fl=FL); print(a,r); k=min(range(len(r)),key=lambda i:r[i])
    if r[k]==999: print(bat.comp.err[:600])
    bat.show(a,D[k],500)
    if r[k]==0: open(S+'/gm/hk3_%s.cpp'%a,'w').write(V[k]); print('OK',a)
if __name__=='__main__':
    s=g('00dd5068'); go('00dd5068',[R(s,('u32 i, const struct Q& s,','u32 i, Q s,'),('struct Q;','struct Q { u32 a; };'),('const struct Q& s, int k','Q s, int k'),('_ZN2SM1wERK1Qi','_ZN2SM1wE1Qi'))])
    s=g('00fd4644'); go('00fd4644',[R(s,('struct Qu { V4 q; };','struct Qu { const V4* q; };'),('const Qu& q','Qu q'),('_ZN2MS1sERK3hkVRK2Qu','_ZN2MS1sERK3hkV2Qu'))])
