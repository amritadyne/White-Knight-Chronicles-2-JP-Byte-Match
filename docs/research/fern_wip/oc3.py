import oc2; from oc2 import *
G30=[x[1] for x in F['00ad30cc']]; F.clear()
for s in G30[::2]:
    for v in ('u32 w80, w84, z88[2]; u64 z96[2];','struct { u32 a, b; } v2; u32 z88[2]; u64 z96[2];'):
        q=s.replace('V v; u64 a112',v+' u64 a112')
        q=q.replace('((Oq*)o)->w80','o->w80' if 'w80,' in v else 'o->v2.a').replace('((Oq*)o)->w84','o->w84' if 'w80,' in v else 'o->v2.b')
        F.setdefault('00ad30cc',[]).append(('',q))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],60); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
