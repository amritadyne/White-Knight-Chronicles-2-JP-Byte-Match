import bat,os,re
S=os.environ['S']; t=open(S+'/keep/hj_00e0a100.cpp').read()
def g(T,m,pre=''):
    u=t.replace('struct Op;',pre+'struct Op;').replace('Op* o',T+' o'); return re.sub(r'// as \S+','// as ._ZN2Wo2reE'+m+'P2En',u)
L=[('u64','y',''),('long','l',''),('unsigned long long','y',''),('const Op&','RK2Op',''),('PS','2PS','struct PS { u32 a; }; '),('PS','2PS','struct PS { u64 a; }; '),('PS','2PS','struct PS { u32 a, b; }; '),('PS','2PS','enum PS { A, B = 0x7fffffff }; '),('PS','2PS','enum PS { A, B = -1 }; '),('PS','2PS','struct PS { Op* a; PS(Op* p) : a(p) {} PS(const PS& p) : a(p.a) {} }; '),('PS','2PS','struct Op; struct PS { Op* a; }; ')]
V=[g(*x) for x in L]
r,D=bat.score('00e0a100',V); print(r)
for i,x in enumerate(L):
    if r[i]==22 and x[0]=="u64": print(x); bat.show('00e0a100',D[i],1500)
