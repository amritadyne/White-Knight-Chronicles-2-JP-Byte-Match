import os
S=os.environ['S']; s=open(S+'/u2/ys3.py').read()
s=s[:s.index("V=[]")]
s=s.replace("struct Bs { BSV char z[148]; BSD };","struct Bs { %s char z[148]; virtual ~Bs(); };\n__attribute__((noinline)) Bs::~Bs() { __asm__ volatile (\"\" : : : \"memory\"); }"%''.join('virtual void a%d(); '%i for i in range(9))).replace('V7 virtual ~Da();','virtual ~Da(); TM').replace('stub_00ac0860(this); stub_00ac076c(this); CALL','BD').replace('struct Da : Bs {','struct Da; extern "C" { static void __attribute__((noinline)) stub_00ac0860(Da*) { __asm__ volatile ("" : : : "memory"); } static void __attribute__((noinline)) stub_00ac076c(Da*) { __asm__ volatile ("" : : : "memory"); } }\nstruct Da : Bs {')
i=s.index('extern "C" { static void __attribute__((noinline)) stub_00ac0860',s.index('Lk m_536')); j=s.index('\n',i); s=s[:i]+s[j+1:]
exec(s)
V=[]
for tm,bd in (('void tm() { stub_00ac0860(this); stub_00ac076c(this); a7(); }','tm();'),('void tm() { a7(); }','stub_00ac0860(this); stub_00ac076c(this); tm();'),('void tm() { stub_00ac076c(this); a7(); }','stub_00ac0860(this); tm();')):
  V.append(h.replace('TM',tm).replace('BD',bd))
for a in ('00ac15ec','00ac1718','00ac185c'):
    r,D=bat.score(a,V,fl=['-O2','-fno-exceptions']); print(a,r); k=r.index(min(r)); bat.show(a,D[k],700)
open(S+'/u2/ys4.cpp','w').write(V[k])
