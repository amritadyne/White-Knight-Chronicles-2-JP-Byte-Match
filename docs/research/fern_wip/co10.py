from co9 import *
# three reads of the size: loop resize (A), loop test (B), exit resize (C), each direct or through another path
ZR={'0':'m_n','c':'*(u32*)((char*)this + 20)','b':'((Sz_*)this)->n'}
def rz(nm,x,k='0',v='0'):
  z=ZR[x]; 
  P_='u32 n' if v=='0' else 'const u32& n'
  if k=='0': return 'void %s(%s) { if (n <= %s) erase(n); else appendi(n - %s, E()); }'%(nm,P_,z,z)
  if k=='1': return 'void %s(%s) { if (n <= %s) erase(n); else appendi(n - m_n, E()); }'%(nm,P_,z)
  if k=='2': return 'void %s(%s) { u32 z = %s; if (n <= z) erase(n); else appendi(n - z, E()); }'%(nm,P_,z)
def m10(A,B,C_,k,lt='c = %s;'%C,cm='c <= %s',va='0',vc='0',lo='a',ft='0'):
  L={'a':'for (c = l - f; 0 < c; ) { s.rA(c); %s if (%s) break; }','g':'c = l - f; while (0 < c) { s.rA(c); %s if (%s) break; }'}[lo]%(lt,cm%SS[B])
  F=FT[ft].replace('@@',L).replace('s.resize(c)','s.rC(c)')
  return (HP+b_+F).replace(RO,rz('rA',A,k,va)+'\n  '+rz('rC',C_,k,vc)).replace('#define XS_TIDY_CALL\n','#define XS_TIDY_CALL\n'+XT_,1)
if __name__=='__main__':
  J=[(m10(A,B,C_,k,va=va,vc=vc,cm=cm,ft=ft),A+B+C_+k+va+vc+str(i)+ft) for A in '0cb' for B in ('0','c','b') for C_ in '0cb' for k in '012' for va in '01' for vc in '01' for i,cm in enumerate(('c <= %s','%s >= c')) for ft in '0i']
  print(len(J))
  ev(J,out='co10',top=14); show(open(S+'/co10.cpp').read(),w=200)
