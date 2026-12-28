from id1 import *; from mvd import *; import re,sys
x=t
for k in ('2','9','8','7','4','12'): x=x.replace(': ty(%s) {}'%k,'{}')
i=x.index('Dt::Dt() {'); j=x.index('// as .'); P_,Q_=x[:i],x[j:]
def build(L):
  k=L.index('||'); a=' '.join(L[:k]).replace('@',''); b=' '.join(L[k+1:]).replace('@','m_16.')
  return P_.replace('A5 a5; };','A5 a5; AT() { %s } };'%a)+'Dt::Dt() { %s }\n'%b+Q_
I=['@a0.ty = 2;','@a1.ty = 9;','@a2.ty = 8;','@a3.ty = 7;','@a5.ty = 12;','||','@a3b.ty = 7;','@a4.ty = 4;','@a1.en = 0;','@a1.f4 = 0.01f;','@a1.f8 = 0.02f;','@a3.en = 1;','@a3b.en = 2;','@a2.en = 0;','@a2.i8 = 0;','@a2.i4 = 0;','@a4.a.idn();','@a4.b.idn();','@a0.a.idn();','@a0.b.idn();','@a5.en = 0;']
if __name__=='__main__':
  s,l=mvd('00e5c8e4',I,build,secs=100,out='hp/id2',seed=int(sys.argv[1])); print(l); show(s); raw(s,n=0,m=30)
