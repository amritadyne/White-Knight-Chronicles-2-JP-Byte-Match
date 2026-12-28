from iu2 import *
s=open(S+'/hp/iu8.cpp').read(); init('00e7ca30',s)
sg='extern "C" void fn_00e7ca30(Ar<Ck*>& ch, const Wa* a) {'; assert sg in s
J=[]
i=s.index(sg); hd,bd=s[:i],s[i:].replace('// as .fn_00e7ca30 00e7ca30\n','')
s1=lambda x:x.replace('rs(k < c2 ? c2 : k, sizeof(T))','rsf(this, k < c2 ? c2 : k, sizeof(T))')
for f,n in ((lambda x:x,'m'),(s1,'f')):
  J.append((f(hd+'struct Cl { Ar<Ck*> m_0; void go(const Wa* a) __asm__("fn_00e7ca30"); };\n'+bd.replace(sg,'void Cl::go(const Wa* a) {').replace('ch','m_0'))+'// as .fn_00e7ca30 00e7ca30\n',n+'mem'))
  J.append((f(hd+'struct Cl { Ar<Ck*> m_0; };\n'+bd.replace(sg,'extern "C" void fn_00e7ca30(Cl* c, const Wa* a) {').replace('ch','c->m_0'))+'// as .fn_00e7ca30 00e7ca30\n',n+'ptr'))
  J.append((f(hd+'struct Cl { Ar<Ck*> m_0; };\n'+bd.replace(sg,'extern "C" void fn_00e7ca30(Cl* c, const Wa* a) { Ar<Ck*>& ch = c->m_0;'))+'// as .fn_00e7ca30 00e7ca30\n',n+'ref'))
  J.append((f(hd+'struct Cl : Ar<Ck*> { };\n'+bd.replace(sg,'extern "C" void fn_00e7ca30(Cl& ch, const Wa* a) {'))+'// as .fn_00e7ca30 00e7ca30\n',n+'der'))
  J.append((f(hd+'struct Cl { Ar<Ck*> m_0; void go(const Wa* a) __asm__("fn_00e7ca30"); void ps(int i, Ck* c) { m_0.d[i] = c; } };\n'+bd.replace(sg,'void Cl::go(const Wa* a) {').replace('ch.d[wr] = dst;','ps(wr, dst);').replace('ch','m_0'))+'// as .fn_00e7ca30 00e7ca30\n',n+'mps'))
ev(J,out='hp/iub',top=8); r=open(S+'/hp/iub.cpp').read(); show(r,w=170); raw(r,n=0,m=40)
