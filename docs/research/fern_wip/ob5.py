import ob4; from ob4 import *
F.clear()
# generic builder
AA='at && unlikely((at->fl & ~0x880) != 0)'
AB='at != 0 && (at->fl & ~0x880) != 0'
PP=['unlikely(path == 0) || unlikely(*path == 0)','unlikely(!path) || *path == 0','unlikely(path == 0 || unlikely(*path == 0))','unlikely(!(path != 0 && *path != 0))','!(likely(path != 0) && likely(*path != 0))']
def E3(l2,l1,w,more=''):
  return ['if (%s) return fail(t, o, 0x80010705); %sif (%s) return fail(t, o, 0x80010707); return fn_00ad2178(t, o);'%(l1,more,l2),'if (%s) { o->er = 0x80010705; return fn_00ad20bc(t, o); } %sif (%s) { o->er = 0x80010707; return fn_00ad20bc(t, o); } return fn_00ad2178(t, o);'%(l1,more,l2)][w]
for a,ty in (('00ad35b8',15),('00ad371c',14)):
 for hs in HS[:1]:
  for l1 in PP:
   for l2 in (AA,AB,'unlikely(%s)'%AB):
    for ini in ('o->st = 1; o->ty = %d; sn(&o->nm, path); '%ty,'o->ty = %d; o->st = 1; sn(&o->nm, path); '%ty,'o->st = 1; sn(&o->nm, path); o->ty = %d; '%ty):
     for w in range(2):
      C(a,'P1TP2AtPKc',z+OP+STB+hs+FS[0]+'Op* f(T* t, At* at, const char* path) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; %s%s }'%(ini,E3(l2,l1,w)))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],40); print([(x[0],x[2][-7:-4]) for x in r][:5])
