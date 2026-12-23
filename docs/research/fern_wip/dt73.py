from dt69 import *
from dt71 import st
from sweep import *
nz='struct N { N() __asm__("fn_00047d7c"); int x; };\n'
nn='struct N { N() __asm__("fn_00047d7c"); ~N() __asm__("fn_0004694c"); int x; };\n'
if __name__=='__main__':
  nm=lambda o:'f' if o==4440 else 'g' if o==4653 else f'a[{(o-4328)//4}]'
  E=[4348,4356,4360,4364,4368,4372,4376,4380,4352,4328,4440,4332,4653,4344]
  mk=lambda s:R+MF+nz+'struct GG { char p[16]; void* p16; };\nextern GG g_G;\nstruct D { int v; M m; int v2; N n; char q[4044]; int a[14]; char w[56]; bool f; char w2[212]; bool g; D(); };\nD::D() : m(this) { '+' '.join(s)+' }\n// as ._ZN1DC1Ev 0081bc34\n'
  climb('0081bc34',mk,[f'{nm(o)} = 0;' for o in E]+['g_G.p16 = this;'],60); show('0081bc34','build/try/sw/0081bc34_best.cpp')
  C=' '.join(f'a[{i}] = 0;' for i in range(10))
  it=[]
  for base in ('m','w','p'):
   for ms in ('fn_00bc2f30(this, 0, 43392);','memset(this, 0, 43392);','fn_00bc2f30((void*)(u32)this, 0, sizeof(*this));'):
    for q in ('~P() {}','~P() { q.~Qq(); }','qq'):
     Pp='struct P { char p[72]; Qq q; P() __asm__("fn_000f6964"); ~P() {} };\n' if q!='qq' else 'struct Qr { Qq q; ~Qr() {} };\nstruct P { char p[72]; Qr q; P() __asm__("fn_000f6964"); ~P() {} };\n'
     hd='struct D { M m; ' if base=='m' else 'struct D0 { M m; D0(void* q) : m(q) {} };\nstruct D : D0 { ' if base=='w' else 'struct Mw { M m; Mw(void* q) : m(q) {} };\nstruct D { Mw m; '
     it.append((base+ms[:10]+q,R+MF+'extern "C" { void fn_00bc2f30(void*, int, u32); void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30"); void fn_000c005c(void*, void*, int); }\nextern char g1[], g2[], g3[];\nstruct Qq { ~Qq() __asm__("fn_0014258c"); int x; };\n'+Pp+'struct K { int a[10]; int a10; void cl() { '+C+' } };\n'+hd+'void* v272; void* v276; char w[20892]; K c; P p; D(); };\nD::D() : '+('D0' if base=='w' else 'm')+'(this) { '+ms+' c.cl(); v272 = g1; v276 = g2; c.a10 = 1; fn_000c005c(this, g3, 33); }\n// as ._ZN1DC1Ev 00126cb0\n'))
  r=sweep('00126cb0',it,4); show('00126cb0',r[0][2],70)
  s7=[(5160,'i',0),(4320,'i',0),(4328,'i',0),(4332,'i',0),(4340,'b',0),(4601,'b',0),(4602,'b',0),(4596,'h',0),(4660,'i',0),(4664,'i',0),(4668,'i',0),(5104,'i',-1),(5159,'b',0),(4336,'i',-1),(4588,'i',-1),(4592,'i',-1),(5158,'b',0)]
  f=sorted(s7); o=276; fl=''
  s7=[t if t[0]!=5160 else (5160,'b',0) for t in s7]; 
  T={'i':('int',4),'b':('u8',1),'h':('u16',2)}
  s7[0]=(5160,'i',0); f=sorted(s7)
  for off,t,v in f:
    if off>o: fl+=f'char w{o}[{off-o}]; '
    fl+=f'{T[t][0]} v{off}; '; o=off+T[t][1]
  mk=lambda s:R+MF+nn+st('void','007e4fc4','',0)+st('void','007e5024','',0)+'struct B2 { B2() __asm__("fn_0008a2f8"); int x; };\nstruct D { M m; N n; '+fl+'B2 b; D(); };\nD::D() : m(this) { '+' '.join(s)+' stub_007e4fc4(); stub_007e5024(); }\n// as ._ZN1DC1Ev 007f2890\n'
  climb('007f2890',mk,[f'v{a} = {v};' for a,t,v in s7],60); show('007f2890','build/try/sw/007f2890_best.cpp')
  it=[]
  for a in itertools.permutations(('a = 0;','c = 1.5f;','d = 0;','e = 0;')):
   for b in ('W','K'):
    b1=' '.join(a)
    it.append((b1+b,R+MF+'struct C { C() __asm__("fn_000330c0"); int x; };\n'+('struct K { u8 a; char w[31]; float c; u8 d, e; K() { '+b1+' } };\nstruct D { virtual void f(); int v; M m; char q[72]; K k; char z[124172]; C cc; D(); };\nD::D() : m(this) {}' if b=='K' else 'struct D { virtual void f(); int v; M m; char q[72]; u8 a; char w[31]; float c; u8 d, e; char z[124174]; C cc; D(); };\nD::D() : m(this) { '+b1+' }')+'\n// as ._ZN1DC1Ev 00220a40\n'))
  r=sweep('00220a40',it,3); show('00220a40',r[0][2])
