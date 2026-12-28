from hv1 import *; from pm import PM as A; import itertools
s=A+'''static inline float ab(float x) { return __builtin_fabsf(x); }
NRM
void f_(W& r, const W& v) { BODY }
// as ._Z2f_R1WRKS_ 00c8ae3c
'''
init('00c8ae3c',s.replace('BODY','').replace('NRM','')); J=[]
AC=['X.at(I)','((UF&)X).f[I]','((float*)&X)[I]']
X=[
 'int k = 0, a = 1, b = 2; float x = ab(E(v,0)), y = ab(E(v,1)), w = ab(E(v,2)); if (x > y) { a = 0; k = 1; x = y; } if (x > w) { b = k; k = 2; } ',
 'int a = 1, b = 2, k = 0; float x = ab(E(v,0)); float y = ab(E(v,1)); if (x > y) { k = 1; a = 0; x = y; } float w = ab(E(v,2)); if (x > w) { b = k; k = 2; } ',
 'int mn = 0, a = 0, b = 2; float x = ab(E(v,0)), y = ab(E(v,1)), w = ab(E(v,2)); if (x > y) { mn = 1; x = y; } else a = 1; if (x > w) { b = mn; } ',
 'int a = 0, b = 1; float x = ab(E(v,0)), y = ab(E(v,1)), w = ab(E(v,2)); int c = 2; if (x > y) { a = 1; b = 0; x = y; } if (x > w) { c = a; } ',
]
print(python:=0)
Y={0:('b','a'),1:('b','a'),2:('b','a'),3:('c','b')}
Z=['o.zero(); E(o,B) = E(v,A); E(o,A) = -E(v,B); ','o.zero(); E(o,A) = E(v,B); E(o,B) = -E(v,A); ']
N=['muls(o, o, vec_splat(isq(hd(o, o)), 0)); ','const V4 l = isq(hd(o, o)); muls(o, o, vec_splat(l, 0)); ']
T=['((UF&)o).i[3] = 0; r = o; ','((UF&)o).f[3] = 0.0f; r = o; ','E(o,3) = 0.0f; r = o; ']
for (a,ac),(b,x),(c,z),(d,n),(e,t) in itertools.product(enumerate(AC),enumerate(X),enumerate(Z),enumerate(N),enumerate(T)):
  z=z.replace('A','@').replace('B','#'); 
  body=x+'W o; '+z.replace('@',Y[b][0]).replace('#',Y[b][1])+n+t
  body=re.sub(r'E\((\w),(\w)\)',lambda m:ac.replace('X',m[1]).replace('I',m[2]),body)
  J.append((s.replace('NRM','').replace('BODY',body),(a,b,c,d,e)))
print(len(J)); ev(J,out='hp/kr1',top=6); raw(open(S+'/hp/kr1.cpp').read(),n=0,m=70)
