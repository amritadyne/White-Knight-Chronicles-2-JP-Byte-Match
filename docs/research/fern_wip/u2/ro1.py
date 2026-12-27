import tryd,os,re,itertools; S=os.environ['S']
s=open('/home/user/land/src/game/o3_00b23bcc.cpp').read().replace('_00b23bcc','').replace('extern "C" void stub_any();\n','')
i=s.index('struct Cv '); H=s[:i]
def go(a,flds,orders):
    V=[]
    for o in orders:
        V.append(H+'struct Cv : B0 { int %s; Cv(); virtual ~Cv(); };\nCv::Cv() { %s }\n// as ._ZN2CvC1Ev %s\n'%(', '.join('f%d'%x for x in flds),' '.join('f%d = 0;'%x for x in o),a))
    r=tryd.score(a,V,['-O3']); m=min(range(len(V)),key=lambda i:r[i][0]); print(a,sorted(x[0] for x in r)[:6],orders[m],'; '.join(r[m][1])[:500])
    if r[m][0]==0: open(S+'/gm/o3_%s.cpp'%a,'w').write(V[m])
A=[36,52,40,44,48]; go('00b23a90',sorted(A),list(itertools.permutations(A))[:30]+[tuple(reversed(A))])
for a in ('00b23d9c','00b23e40'):
    B=[36,56,40,44,48,52]; go(a,sorted(B),[tuple(B),tuple(reversed(B)),(36,56,52,48,44,40)]+list(itertools.permutations(B))[:20])
