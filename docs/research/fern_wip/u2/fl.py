import bat,os
S=os.environ['S']
def fl(a,V,w=600):
    b=None
    for f in (['-O2'],['-O3'],['-O2','-fno-strict-aliasing'],['-O2','-fno-exceptions'],['-O3','-fno-strict-aliasing'],['-O1'],['-Os']):
        r,D=bat.score(a,V,fl=f); m=min(r); print(a,' '.join(f),m,r.index(m))
        if b is None or m<b[0]: b=(m,f,D[r.index(m)],V[r.index(m)])
    if b[0]: bat.show(a,b[2],w)
    else: open(S+'/gm/%s_%s.cpp'%({'-O2':'u2','-O3':'o3','-O2 -fno-strict-aliasing':'sn','-O2 -fno-exceptions':'x2'}[' '.join(b[1])],a),'w').write(b[3])
    open(S+'/u2/last_%s.cpp'%a,'w').write(b[3]); print(b[3][-700:])
