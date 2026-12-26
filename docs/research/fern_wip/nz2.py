import nz1; from nz1 import *
F.clear()
TY2=('struct Cd { u32 a, b; bool ok() const; }; struct Mt { u64 x; u32 y, y2; u64 w; bool ok() const; }; struct Iv { Cd c; Mt m; }; IVX Iv iv __asm__("lbl_IV");\n'
 'inline bool Cd::ok() const { return a != iv.c.a; } inline bool Mt::ok() const { return y != iv.m.y; }\n')
TYs=[TY2.replace('a != iv.c.a','a != 0'),TY.replace('struct Iv','static inline bool okc(Cd* c) { return c->a != 0; } struct Iv')+'static inline bool okm(Mt* m) { return m->y != iv.m.y; }\n']
for a,(mem,v,c,m1,m2,post) in OP.items():
  if 'Cd' not in mem and 'Mt' not in mem: continue
  me='c' if 'Cd' in mem else 'm'
  for own in ('extern',''):
   for ti,ty in enumerate(TYs+[TY]):
    vv=['t->%s.ok()'%me,'ok%s(&t->%s)'%(me,me),{'c':'p->a != 0','m':'p->y != iv.m.y'}[me]][ti]
    for pp in ((0,1) if ti<2 else (1,)):
      cc=c.replace('&t->'+me,'p') if pp else c; d='%s* p = &t->%s; '%({'c':'Cd','m':'Mt'}[me],me) if pp else ''
      if pp: vv=vv.replace('t->%s.'%me,'p->').replace('&t->'+me,'p')
      b='%sif (likely(%s)) { int r = %s; %s} else fn_00adea8c(%s, t->nm); %s'%(d,vv,cc,FAIL%cs(m1),cs(m2),post)
      C(a,'P1T',z+SCS+VL+EX+ty.replace('IVX',own)+'struct T { u32 z0, mg; const char* nm; %s };\nvoid f(T* t) { %s }'%(mem,b))
for a in ('00adf080','00adfb74'):
  for own in ('extern',''):
   for k in ('p->a = iv.c.a; p->b = iv.c.b; ','*p = iv.c; ','t->c = iv.c; '):
    C(a,'P1T',H(own=own)+'struct T { u32 z0, mg; const char* nm; u32 z1; Cd c; };\nvoid f(T* t) { Cd* p = &t->c; if (likely(p->a != 0)) { int r = fn_0105af48(p); %s%s} fn_00ab6d6c(t); }'%(FAIL%cs(0x1209118),k))
for b in ('if (likely(t->id != 0)) { u64 e; int r = sc2(t->id, (u32)&e, 44); %st->id = 0; }','if (likely(t->id != 0)) { u64 e; int r = sc2(t->id, (u32)&e, 44); %s} t->id = 0;','u64 e; if (likely(t->id != 0)) { int r = sc2(t->id, (u32)&e, 44); %s} t->id = 0;','u64 i = t->id; if (likely(i != 0)) { u64 e; int r = sc2(i, (u32)&e, 44); %s} t->id = 0;'):
  for p in ('u64 z[3]; u64 id;','u32 z[5]; u64 id;'):
    C('00aded8c','P1T',H()+'struct T { u32 z0, mg; const char* nm; %s };\nvoid f(T* t) { %s }'%(p.replace('z[3]','z[2]'),b%(FAIL%cs(0x1208ff0))))
s=F.get('x'); import nz1 as q
R8=[]
src=open('build/try/sw/00adef8c_900.cpp').read(); src=src[src.index('#include "wkc2'):src.index('// as')]
for o in ('ra.proto = 2; ra.shr = 512; ra.key = 0; t->a = 0; ra.fl = 0; ra.nm[0] = 0; ',):
  for o2 in (open(os.environ['S']+'/hkok/00ae022c.cpp').read(),):
    m=re.search(r'void f\(T\* t.*',o2); C('00adef8c','P1TPKc',src[:src.index('void f(T* t')]+m[0].replace('"sys_rwlock','"sys_rwlock'))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],30)
