import sys; exec(open(__import__('os').environ['S']+'/x119.py').read().split('# 00c93590')[0])
a='00e05118'; t=open(S+'/keep/hj_00e05118.cpp').read()
AR='template <class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} };\n'; assert AR in t
W=AR+'struct A1 : Ar<int> { A1() {} };\nstruct A2 : A1 { A2() {} };\nstruct A3 { Ar<int> q; };\nstruct A4 { Ar<int> q; A4() {} };\nstruct A5 { int* d; int n; int c; A5(int* p, int x, int y) : d(p), n(x), c(y) {} A5() : d(0), n(0), c(0x80000000) {} };\nstruct A6 : A5 { A6() : A5(0, 0, 0x80000000) {} };\nstruct A7 { int* d; int n; int c; A7() { init(); } void init() { d = 0; n = 0; c = 0x80000000; } };\nstruct A8 { int* d; int n; int c; A8() { d = 0; n = 0; c = 0x80000000; } };\n'
T=['Ar<int>','A1','A2','A3','A4','A6','A7','A8']
O=[];lab=[]
for x,y,z in itertools.product(T,T,T):
    O.append(t.replace(AR,W).replace('Ar<int> a, b;','%s a; %s b;'%(x,y)).replace('Ar<int> c;',z+' c;')); lab.append((x,y,z))
r=[]
for i in range(0,len(O),40): x,d=bat.score(a,O[i:i+40]); r+=x
print(sorted((v,lab[i]) for i,v in enumerate(r))[:6]); k=min(range(len(r)),key=lambda i:r[i]); 
if r[k]<20: go(a,[O[k]])
