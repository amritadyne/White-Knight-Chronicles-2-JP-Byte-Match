"num_get<char>::_Getifld 01045e98"
import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); import n774; from n776 import *
AN='01045e98'
SN='_ZNK11Ng_%s7getifldEPcR11Ii_%sS2_jRK2Lo'%(AN,AN)
UF='''struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
extern "C" void fn_00bb0aa8(const void* f);
extern "C" const Fb* fn_00bb0b1c(const void* l, u32 id);
void operator delete(void*) throw() __asm__("fn_00bada68");
struct Id { u32 id; operator u32() { if (id == 0) { Lk l(0); if (id == 0) id = ++idc_A; } return id; } };
extern Id id_A; extern const Fb* sv_A;
'''
def nar(o,n,w='',f=lambda t:t,uf=None,ai=True):
  t=ch('a','1','0','J',n); o_=OQ['J']; assert o_ in t; t=t.replace(o_,o); t=t.replace('typedef u16 E;','typedef char E;').replace(A,'A')
  if ai: t=t.replace('  E peek() const','  __attribute__((always_inline)) E peek() const').replace('peekx();','peek();').replace('  E peek() const','  E peek() const')
  t=re.sub(r'extern "C" int m2w_A.*\n','',t); t=re.sub(r'extern "C" int w2m_A.*\n','',t)
  t=re.sub(r'static inline u16 mk.*\n','static inline E mk(char c, const Cv&) { return c; }\n',t); t=re.sub(r'static inline char mb.*\n','static inline char mb(E w, const Cv&) { return w; }\n',t)
  t=re.sub(r'extern const Pf_A& uf_A.*\n','',t)
  t=t.replace('struct Pf_A : Fb {','@U@struct Pf_A : Fb { u32 z[4]; Pf_A(u32 r = 0) : Fb(r) { Li i("C"); in(i); } virtual ~Pf_A(); void in(const Li& l) __asm__("fn_01042f04"); static u32 cat(const Fb** p) { if (p != 0 && *p == 0) *p = new Pf_A; return 4; }')
  t=t.replace('struct Mb {',(uf or UFB)+'struct Mb {',1).replace('@U@','extern u32 idc_A;\n'+UF)
  t=t.replace('static int ti(const E& c) { return c; }','static int ti(const E& c) { return (unsigned char)c; }').replace('struct Fb { u32 m_4; virtual ~Fb();','struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); void operator delete(void* p) { fn_00bada68(p); }')
  t=t.replace('idc_A','g_01552cd8').replace('id_A','g_0155711c').replace('sv_A','g_01557124').replace('void operator delete(void*) throw() __asm__("fn_00bada68");\n','')
  t=t.replace(' A\n',' '+AN+'\n'); return f(t).replace('_A',"_"+AN).replace(SY.replace(A,'A').replace('_A',"_"+AN),SN).replace('0103d110',AN)
UFB='''static inline const Pf_A& uf_A(const Lo& c) {
  Lk l(0); const Fb* ps = sv_A; u32 i = id_A; const Fb* pf = fn_00bb0b1c(&c, i);
  if (pf != 0) ; else if (ps != 0) pf = ps; else if (Pf_A::cat(&ps) == (u32)-1) ; else { pf = ps; sv_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }
  return *(const Pf_A*)pf;
}
'''
if __name__=='__main__':
  J=[(nar(o,n),k+str(n)) for k,o in {'c':OO.replace('FILLG 1','FILLG 1')+'#define XS_TIDY_CALL\n'}.items() for n in (0,)]
  r=shape(AN,SN,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AN,'w').write(J[r[0][2]][0])
UFS={'a':UFB}
UFS['b']=UFB.replace('if (pf != 0) ; else if (ps != 0) pf = ps; else if (Pf_A::cat(&ps) == (u32)-1) ; else {','if (pf == 0) { if (ps != 0) pf = ps; else if (Pf_A::cat(&ps) == (u32)-1) ; else {').replace('fn_00bb0aa8(pf); }','fn_00bb0aa8(pf); } }')
UFS['c']=UFB.replace("if (pf != 0) ; else if (ps != 0) pf = ps; else if (Pf_A::cat(&ps) == (u32)-1) ; else { pf = ps; sv_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf); }","if (pf == 0) { if (ps == 0) { if (Pf_A::cat(&ps) == (u32)-1) ; sv_A = ps; ((Fb*)ps)->inc(); fn_00bb0aa8(ps); } pf = ps; }")
UFS['d']=UFB.replace("pf = ps; sv_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf);","pf = ps; sv_A = ps; ((Fb*)ps)->inc(); fn_00bb0aa8(ps);")
UFS['e']=UFB.replace("pf = ps; sv_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf);","sv_A = ps; ((Fb*)ps)->inc(); fn_00bb0aa8(ps); pf = ps;")
UFS['f']=UFB.replace("pf = ps; sv_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf);","pf = sv_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf);")
UFS['g']=UFB.replace("pf = ps; sv_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf);","Fb* pm = (Fb*)ps; pf = ps; sv_A = ps; pm->inc(); fn_00bb0aa8(pm);")
UFS['h']=UFB.replace("pf = ps; sv_A = ps; ((Fb*)pf)->inc(); fn_00bb0aa8(pf);","Fb* pm = (Fb*)ps; sv_A = ps; pm->inc(); fn_00bb0aa8(pm); pf = pm;")
UFX={}
for k,v in UFS.items():
  UFX[k]=v; UFX[k+'r']=v.replace('return *(const Pf_A*)pf;','const Pf_A& r = *(const Pf_A*)pf; return r;'); UFX[k+'v']=v.replace('*p = new Pf_A; return 4;','*p = new Pf_A; return 4;')
OT=OO+'#define XS_TIDY_CALL\n'
if __name__=='__main__':
  J=[(nar(OT,n,uf=UFX[k]),k+str(n)) for k in UFX for n in (0,350)]
  r=shape(AN,SN,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AN,'w').write(J[r[0][2]][0])
