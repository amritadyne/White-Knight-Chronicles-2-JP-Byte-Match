import ob1; _o=ob1._o; from ob1 import *
from oa4 import AT,AT2,AT3,ADD,FE
F.clear()
s=open(os.environ['S']+'/keep/b30cc.cpp').read(); s=s[s.index('#include "wkc2'):]; L='o->a112 = b->a; o->a128 = b->b; o->w84 = x; o->w80 = bad; '; assert L in s
S2=[s, s.replace('u32 w80, w84, z88[2]; u64 z96[2];','struct { u32 a, b; } v2; u32 z88[2]; u64 z96[2];').replace('o->w80','o->v2.a').replace('o->w84','o->v2.b')]
BD=['bool bad = false; if (at) bad = (at->fl & ~0x880) != 0; if (unlikely(bad))','int bad = 0; if (at) bad = (at->fl & ~0x880) != 0; if (unlikely(bad))','bool bad = badat(at, ~0x880); if (unlikely(bad))','bool bad = at && (at->fl & ~0x880) != 0; if (unlikely(bad))','bool bad = at ? (at->fl & ~0x880) != 0 : false; if (unlikely(bad))']
assert BD[0] in s
for b_ in BD:
 for i_ in ('const char* p = b->s; sn(&o->nm, p); ','sn(&o->nm, b->s); ','sn(&o->nm, (const char*)b); '):
  for q_ in ('o->a112 = b->a; o->a128 = b->b; o->w84 = x; o->w80 = bad; ','o->a112 = b->a; o->w84 = x; o->w80 = bad; o->a128 = b->b; ','o->a112 = b->a; o->a128 = b->b; o->w80 = 0; o->w84 = x; '): F.setdefault('00ad30cc',[]).append(('',s.replace(BD[0],b_).replace('sn(&o->nm, b->s); ',i_).replace(L,q_)))
for q in itertools.permutations(('o->a112 = b->a; ','o->a128 = b->b; ','o->w84 = x; ','o->w80 = bad; ')): F.setdefault('00ad30cc',[]).append(('',s.replace(L,''.join(q))))
for q in ('o->w80 = bad; o->w84 = x; u64 l = b->b; o->a112 = b->a; o->a128 = l; ','u64 m = b->a, l = b->b; o->a112 = m; o->w84 = x; o->w80 = bad; o->a128 = l; '): F['00ad30cc'].append(('',s.replace(L,q)))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],60); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
