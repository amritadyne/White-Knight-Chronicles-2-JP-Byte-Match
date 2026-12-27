import tryd,os,re,itertools; S=os.environ['S']
s=open('/home/user/land/src/game/o3_00b23bcc.cpp').read().replace('_00b23bcc','').replace('extern "C" void stub_any();\n','')
i=s.index('struct Cv '); H=s[:i]
s2=open(S+'/gm/o3_00b23a90.cpp').read()
for a in ('00b23cfc','00b23e40','00b23d9c'):
    n=5 if a=='00b23cfc' else 6
    O=[36,52,40,44,48] if n==5 else [36,56,40,44,48,52]
    V=[];N=[]
    F='int '+', '.join('f%d'%x for x in sorted(O))+';'
    st=lambda L:' '.join('f%d = 0;'%x for x in L)
    P=[O]+([O[:1]+O[5:]+O[1:5],O[5:]+O[:5]] if n==6 else [])
    for o in P:
     for k in range(0,n+1):
      for j in range(k,n+1):
       for c0 in ('','volatile'):
        V.append(H+'struct Cv : B0 { %s Cv(); virtual ~Cv(); void i1() %s { %s } void i2() volatile { %s } void i3() %s { %s } };\nCv::Cv() { i1(); i2(); i3(); }\n// as ._ZN2CvC1Ev %s\n'%(F,c0,st(o[:k]),st(o[k:j]),c0,st(o[j:]),a)); N.append((o,k,j,c0))
    r=tryd.score(a,V,['-O3']); print(a,sorted(x[0] for x in r)[:12]); m=min(range(len(V)),key=lambda i:r[i][0]); print(N[m],'; '.join(r[m][1])[:400],flush=True)
    if r[m][0]==0: open(S+'/gm/o3_%s.cpp'%a,'w').write(V[m])
