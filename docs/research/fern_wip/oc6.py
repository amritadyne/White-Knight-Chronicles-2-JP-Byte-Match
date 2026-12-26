import oc5; from oc5 import *
s=oc5.s; L=oc5.L; F.clear()
for i_ in ('const char* p = b->s; sn(&o->nm, p); ','sn(&o->nm, b->s); '):
 for z8 in ('o->w80 = 0; ','o->w80 = bad; ','o->w80 = (u32)bad; '):
  for q in itertools.permutations(('o->a112 = b->a; ','o->a128 = b->b; ','o->w84 = x; ',z8)):
   F.setdefault('00ad30cc',[]).append(('',s.replace('sn(&o->nm, b->s); ',i_).replace(L,''.join(q))))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a][int(os.environ.get('I','0'))::3],60); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:6])
