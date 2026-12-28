import os,re,sys; S=os.environ['S']; from kp import *
s=open(S+'/t86.cpp').read(); A='00bb8614'
s=s.replace('GS_TIDY_DTOR','GS_TIDY_DTOR',1)
# derived string whose own destructor may throw; base destructor suppressed through a plain holder
P1='extern "C" void td2(Ss*, bool, u32) __asm__("fn_010579a4");\nstruct St { char m[28]; St(const char* q) { new ((void*)m) Ss(q); } ~St() { td2((Ss*)m, true, 0); } operator const Ss&() const { return *(const Ss*)m; } };\n'
P2='extern "C" void td2(void*, bool, u32) __asm__("fn_010579a4");\nstruct St : Xb { u32 al; union { char b[16]; char* p; } u; u32 m_n, m_r; St(const char* q) { m_r = 15; m_n = 0; u.b[0] = 0; ((Ss*)this)->assign(q); } ~St() { td2(this, true, 0); } operator const Ss&() const { return *(const Ss*)this; } };\n'
k='Lc_00bb8614::Lc_00bb8614(const char'; NW='inline void* operator new(__SIZE_TYPE__, void* p) throw() { return p; }\n'
th='throw re_00bb8614("bad locale name")'
J=[]
for n,p in enumerate((NW+P1,P2)):
  for m,t in enumerate(('throw re_00bb8614(St("bad locale name"))','throw re_00bb8614((const Ss&)St("bad locale name"))')):
    J.append((s.replace(k,p+k).replace(th,t),(n,m)))
R=run(A,'_ZN11Lc_00bb8614C1EPKci',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R]); open(S+'/t93.cpp','w').write(J[R[0][2]][0])
