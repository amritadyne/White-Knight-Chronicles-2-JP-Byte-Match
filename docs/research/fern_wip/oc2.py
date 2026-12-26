import ob7; from ob7 import *
import random
F.clear(); random.seed(3)
def Y(a,sig,ps,bodies,h=None):
    for b in bodies: C(a,sig,(h or HD)+'Op* f(T* t, At* at, %s) { %s%s }'%(ps,OPN,b))
allp=list(itertools.permutations(('o->ty = 19; ','o->st = 1; ','o->a128 = b; ','o->a144 = d; ','o->a112 = a; ','o->a136 = c; ')))
random.shuffle(allp)
Y('00ad24e8','P1TP2AtPKcjyjPv','const char* path, u32 a, u64 b, u32 c, void* d',[CKS[0]+fl('707')+'if (path == 0 || d == 0) '+fl('707')+'sn(&o->nm, path); '+''.join(q)+OK for q in allp[:110]])
i0='o->ty = 16; o->st = 1; o->a168 = 272; o->a144 = b; '
st_='o->a112 = b->a; o->a128 = b->b; ((Oq*)o)->w80 = 0; ((Oq*)o)->w84 = x; '
for bd in ('bool bad = false; if (at) bad = (at->fl & ~0x880) != 0; if (unlikely(bad)) ','bool bad = at ? (at->fl & ~0x880) != 0 : false; if (unlikely(bad)) ','int bad = 0; if (at) bad = (at->fl & ~0x880) != 0; if (unlikely(bad)) ','if (unlikely(bz(at))) ','if (unlikely(bz2(at))) '):
 for w80 in ('0','bad'):
  if w80=='bad' and 'bad' not in bd: continue
  for nmx in ('sn(&o->nm, b->s); ','const char* p = b->s; sn(&o->nm, p); ','sn(&o->nm, (const char*)b); '):
   for st2 in (st_.replace('w80 = 0','w80 = '+w80),'o->a112 = b->a; o->a128 = b->b; ((Oq*)o)->w84 = x; ((Oq*)o)->w80 = %s; '%w80,'((Oq*)o)->w84 = x; ((Oq*)o)->w80 = %s; o->a112 = b->a; o->a128 = b->b; '%w80):
    for i1 in (i0,'o->ty = 16; o->a168 = 272; o->st = 1; o->a144 = b; '):
     Y('00ad30cc','P1TP2AtP2Bfj','Bf* b, u32 x',[i1+'if (unlikely(b == 0)) '+fl('707')+bd+fl('707')+nmx+st2+OK],HD+'static inline bool bz(At* at) { bool r = false; if (at) r = (at->fl & ~0x880) != 0; return r; }\nstatic inline bool bz2(At* at) { if (!at) return false; return (at->fl & ~0x880) != 0; }\n')
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],60); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
