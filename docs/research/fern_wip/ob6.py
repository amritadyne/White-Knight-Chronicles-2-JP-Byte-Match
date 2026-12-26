import ob5; from ob5 import *
F.clear()
EH='''static inline bool e0(const char* p) { return p == 0 || *p == 0; }
static inline bool e1(const char* p) { return !(p && *p); }
static inline bool e2(const char* p) { if (p == 0) return true; return *p == 0; }
static inline bool e3(const char* p) { return p != 0 && *p != 0; }
static inline int e4(const char* p) { return p == 0 || *p == 0; }
static inline int e5(const char* p) { return p ? *p == 0 : 1; }
'''
L1=['unlikely(e0(path))','unlikely(e1(path))','unlikely(e2(path))','!likely(e3(path))','unlikely(e4(path))','unlikely(e5(path))','unlikely(!e3(path))','e0(path)','path == 0 || *path == 0','unlikely(path == 0) || *path == 0','path == 0 || unlikely(*path == 0)','unlikely(!path || !*path)','unlikely(unlikely(path == 0) || unlikely(*path == 0))','__builtin_expect(path == 0, 0) || __builtin_expect(*path == 0, 0)','!likely(path && *path)','(path == 0) | (*path == 0)','unlikely(path == 0 || path[0] - 1 < 0)','likely(path != 0) && likely(*path != 0) ? 0 : 1','unlikely(!(likely(path != 0) && *path))']
for a,ty in (('00ad371c',14),('00ad35b8',15)):
  for l1 in L1:
   for l2 in (AA,AB):
    ini='o->st = 1; o->ty = %d; sn(&o->nm, path); '%ty
    for w in range(3):
      b=E3(l2,l1,w) if w<2 else 'if (%s) goto e5; if (%s) return fail(t, o, 0x80010707); return fn_00ad2178(t, o); e5: return fail(t, o, 0x80010705);'%(l1,l2)
      C(a,'P1TP2AtPKc',z+OP+STB+HS[0]+FS[0]+EH+'Op* f(T* t, At* at, const char* path) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; %s%s }'%(ini,b))
    if 'e' == l1[0] or 'unlikely(e' in l1:
      b=E3(l2,'BAD',0).replace('if (BAD)','bool bad = %s; if (unlikely(bad))'%l1.replace('unlikely',''))
      C(a,'P1TP2AtPKc',z+OP+STB+HS[0]+FS[0]+EH+'Op* f(T* t, At* at, const char* path) { Op* o = fn_00acf5e4(t, at); if (unlikely(o == 0)) return 0; %s%s }'%(ini,b))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],200); print(sorted([(x[0],int(x[2][-7:-4])) for x in r])[:12])
