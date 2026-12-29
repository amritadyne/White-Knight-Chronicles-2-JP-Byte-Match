exec(open('build/heron/wt3.py').read())
NQ='''struct Q { u32 a; u16 b, c; u32 d, e; union { u8 t; u32 w; }; }; struct St { int k0; u16 h4, h6; int k8; float f12; int k16; };
extern "C" { void* fn_00bc2f30(void*, int, u32); void* fn_00bc2ee0(void*, const void*, u32); }
'''+stub('St*','000f9420','void*, int')+stub('@@y','000faf54','void*, Q*')+'''static inline bool fail_(void* s, Q* q) { return stub_000faf54(s, q) == 0; }
'''
def FM(pre,C,body,ok,find):
  # C uses FIND for the lookup
  R=[]
  for a in ('A','B'):
    p=pre+(' St* p = %s; '%find if a=='A' else ' '); c=C.replace('FIND','p' if a=='A' else find)
    for z in ('stub_000faf54(s, &q)','!fail_(s, &q)'):
      nz='!stub_000faf54(s, &q)' if z[0]=='s' else 'fail_(s, &q)'
      R+=[p+'if (%s) return 0; '%c+body+' if (%s) return 0; '%nz+ok+' return 1;',
          p+'bool r = false; if (!(%s)) { '%c+body+' if (%s) { '%z+ok+' r = true; } } return r;',
          p+'if (!(%s)) { '%c+body+' if (%s) { '%z+ok+' return 1; } } return 0;',
          p+'bool r = false; if (!(%s)) { '%c+body+' r = %s; if (r) { '%z+ok+' } } return r;',
          'bool r = false; '+p+'if (!(%s)) { '%c+body+' if (%s) { '%z+ok+' r = true; } } return r;']
  return R
def NM(ad,structs,sig,pre,C,body,ok,k,ex=[],**kw):
  Z='Q q; @@m '
  W(ad,NQ+structs+'extern "C" @@T fn_@A(%s) { @@b }'%sig,flags='-O2',alts=[('@@b',FM(pre,C,Z+body,ok,'stub_000f9420(s, %d)'%k)),('@@y',['u8','bool']),('@@T',['int','bool']),('@@m',['__builtin_memset(&q, 0, 20);','__builtin_memset(&q, 0, 16); q.w = 0;'])]+ex,mx=300,**kw)
import itertools
def perms(b):
  st=[x.strip()+';' for x in b.split(';') if x.strip()]
  return [' '.join(p) for p in itertools.permutations(st)] if len(st)<6 else [' '.join(st)]
def NP(ad,structs,sig,pre,C,body,ok,k,fk=(0,1,10),ret='int',bp='',pre2='',on=0,post=None,ex=[],**kw):
  F=FM(pre,C,bp+' Q q; @@m @@q',ok and '@@o',('stub_000f9420(s, %d)'%k)); F=[F[i] for i in fk]
  if post: F=[post(f) for f in F]
  if pre2: F=[f.replace('if (p) return 0;',pre2) for f in F[:1]]
  W(ad,NQ+structs+'extern "C" '+ret+' fn_@A(%s) { @@b }'%sig,flags='-O2',alts=[('@@b',F),('@@y',['u8']),('@@m',['__builtin_memset(&q, 0, 20);']),('@@q',perms(body)),('@@o',perms(ok))]+([('@@O',['int','u32','u8','u64'])] if on==1 else [('@@J',['int','u64','s64','u32'])] if on==2 else [])+ex,mx=900,**kw)
