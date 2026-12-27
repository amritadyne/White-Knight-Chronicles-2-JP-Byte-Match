import os,sys,re
S=os.environ['S']; sys.path.insert(0,S+'/u2')
import bat
def go2(a,V,fl,pre,w=700):
    r,D=bat.score(a,V,fl=fl); m=r.index(min(r)); print(a,r[:40]); bat.show(a,D[m],w); print(V[m][-420:]); open(S+'/u2/last_%s.cpp'%a,'w').write(V[m])
    if r[m]==0: open(S+'/gm/%s_%s.cpp'%(pre,a),'w').write(V[m])
if __name__=='__main__':
    z=open(S+'/u2/last_00ac0178.cpp').read()
    go2('00ac0178',[z.replace('i != n;','n != i;'),z.replace('i != n;','!(n == i);'),z.replace('for (int i = 0; i != n; i++)','for (u32 i = 0; n != i; i++)'),z.replace('for (int i = 0; i != n; i++) {','int i = 0; while (n != i) { ').replace('break; } }','break; } i++; }')],['-O2'],'u2')
    z=open(S+'/u2/last_00a4a478.cpp').read(); V=[]
    z=z.replace('static u32 __attribute__((noinline)) stub_00a4a400() { u32 r;','static u64 __attribute__((noinline)) stub_00a4a400() { u64 r;')
    for e in ('u64 er = stub_00a4a400(); if (er) return er;','long long er = stub_00a4a400(); if (er) return er;','u32 er = stub_00a4a400(); if (er) return er;'):
     for rr in ('u32 r = 2;','u64 r = 2;'):
      for ret in ('u32 f(','u64 f('):
       for g in ('u32 v = 52000; ','u64 v = 52000; ',''):
        y=z.replace('u32 er = stub_00a4a400(); if (er) return er;',e).replace('u32 r = 2;',rr).replace('u32 f(',ret)
        if g: y=y.replace('{ if (k != 4 && k != 5 && k != 6) return 52000;','{ %sif (k != 4 && k != 5 && k != 6) return v;'%g)
        V.append(y)
        V.append(y.replace('u8 b[4]; Ms m; int n;','Ms m; u8 b[4]; int n;'))
    go2('00a4a478',V,['-O2'],'u2',1300)
