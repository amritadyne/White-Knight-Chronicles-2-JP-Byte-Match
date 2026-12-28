import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n804 import *; import n774
AW='01030220'; YW='_ZNK11Tg_0103022011do_get_dateE11Ii_01030220S0_R11Io_01030220R2IsP11Tm_01030220'
IW=n774.IT2; IWB=IW.replace('struct Ii_A {','struct Ib_A {};\nstruct Ii_A : Ib_A {')
C4=comp4(inv,ref,tm,ios,en(0))
DIG="'0' <= *f && *f <= '9'"
def wide(it,s=0,dg=0,dec='',sig=('0',':',',','/',' '),f=lambda t:t):
  t=mk5(1,0,s,itc=it,f=C4,SN='SYM',E='u16',AN='ADR')
  t=t.replace("_0104cc04","_"+AW).replace('SYM',YW).replace('ADR',AW)
  # section 1 inverted
  C="  if ('0' <= *f && *f <= '9') {\n    if (o == 2)"
  i=t.index(C); j=t.index("  } else { f = get_monthname",i); k=t.index('\n',j)+1
  bd=t[i+len("  if ('0' <= *f && *f <= '9') {\n"):j]; ot=t[j+len('  } else { '):k].strip().rstrip('}').strip()
  t=t[:i]+"  if (!('0' <= *f && *f <= '9')) { %s } else {\n%s  }\n"%(ot,bd)+t[k:]
  t=t.replace("!('0' <= *f && *f <= '9')",{0:"*f < e0 || e0 + 9 < *f",1:"!(e0 <= *f && *f <= e0 + 9)",2:"!(e0 <= *f) || !(*f <= e0 + 9)"}[dg])
  nm={'0':'e0',':':'co',',':'cm','/':'sl',' ':'sp'}
  for c in nm: t=t.replace("*f == '%s'"%c,"*f == %s"%nm[c])
  t=t.replace("  int o = date_order();\n",''.join("  const E %s = mk('%s', cv);\n"%(nm[c],c) for c in sig)+"  int o = date_order();\n")
  t=t.replace('fn_0104beb8','fn_0102dda8')
  t=t.replace('enum Is {','''struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
struct Cv { void* a; void* b; };
extern "C" int m2w(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16 mk(char c, const Cv& cv) { u16 w = 0; Mb s; m2w(&w, &c, 1, &s, cv.a); return w; }
enum Is {''').replace('struct Tg_%s {'%AW,'struct Fc { u32 r; Fc(); virtual ~Fc(); };\nstruct Tg_%s : Fc { int od[3]; Cv cv;'%AW).replace('  virtual ~Tg_%s(); '%AW,'  ')
  return f(t)
if __name__=='__main__':
  J=[(wide(it,s,dg),'%s%d%d'%(n,s,dg)) for n,it in (('p',IW),('b',IWB)) for s in (0,2) for dg in range(3)]
  sc(J,A=AW,Y=YW)
