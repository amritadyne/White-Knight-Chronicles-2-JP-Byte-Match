from dt69 import *
from sweep import *
C=' '.join(f'a[{i}] = 0;' for i in range(10))
HD={'dm':('struct D : M { @D(); };','M'),'dmn':('struct D : M { @D(); ~D(); };','M'),
 'w':('struct D0 { M m; D0(void* q) : m(q) {} };\nstruct D : D0 { @D(); };','D0'),
 'ww':('struct Mw { M m; Mw(void* q) : m(q) {} };\nstruct D0 { Mw m; D0(void* q) : m(q) {} };\nstruct D : D0 { @D(); };','D0'),
 'wb':('struct Mw : M { Mw(void* q) : M(q) {} };\nstruct D : Mw { @D(); };','Mw'),
 'wt':('struct D0 { M m; D0() : m(this) {} };\nstruct D : D0 { @D(); };','D0!'),
 'wm':('struct Mw { M m; Mw() : m(this) {} };\nstruct D { Mw m; @D(); };','m!'),
 'wd':('struct D0 { M m; D0(void* q) : m(q) {} ~D0() {} };\nstruct D : D0 { @D(); };','D0'),
 'e':('struct Em {};\nstruct D0 : Em { M m; D0(void* q) : m(q) {} };\nstruct D : D0 { @D(); };','D0'),
 'm':('struct D { M m; @D(); };','m')}
def mk(h,ty,fn,s):
  d,i=HD[h]
  return R+MF+'extern "C" { void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30"); void fn_000c005c(void*, void*, int); }\nextern char g1[], g2[], g3[];\nstruct Qq { ~Qq() __asm__("fn_0014258c"); int x; };\nstruct P { char p[72]; Qq q; P() __asm__("fn_000f6964"); ~P() {} };\nstruct K { int a[10]; int a10; void cl() { '+C+' } };\n'+d.replace('@',ty+' v272; '+ty+' v276; char w[20892]; K c; P p; ')+'\nD::D() : '+(i[:-1]+'()' if i[-1]=='!' else i+'(this)')+' { memset('+('this' if fn==0 else '(void*)(u32)this')+', 0, 43392); '+' '.join(s)+' fn_000c005c(this, g3, 33); }\n// as ._ZN1DC1Ev 00126cb0\n'
if __name__=='__main__':
  it=[]
  for h in HD:
   for ty in ('void*','int'):
    for fn in (0,1):
     for o in (0,1):
      s=[f'v272 = ({ty})g1;',f'v276 = ({ty})g2;','c.a10 = 1;']
      s=['c.cl();']+s if o else s+['c.cl();']
      it.append((f'{h} {ty} {fn} {o}',mk(h,ty,fn,s)))
  r=sweep('00126cb0',it,8); show('00126cb0',r[0][2],70)
