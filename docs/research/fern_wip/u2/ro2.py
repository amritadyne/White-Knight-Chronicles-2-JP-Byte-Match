import tryd,os,re,itertools; S=os.environ['S']
s=open('/home/user/land/src/game/o3_00b23bcc.cpp').read().replace('_00b23bcc','').replace('extern "C" void stub_any();\n','')
i=s.index('struct Cv '); H=s[:i]
def go(a,n):
    V=[];N=[]
    t=[4*k for k in range(9,14 if n==5 else 15)]; last=t[-1]; mid=t[1:-1]
    D=[]
    m=''.join('f%d = 0; '%x for x in mid)
    fl=' '.join('int f%d;'%x for x in t)
    D+=[(fl,'','f36 = 0; f%d = 0; '%last+m),(fl,'','f36 = f%d = 0; '%last+m),(fl,'',''.join('f%d = 0; '%x for x in reversed([36,last]+mid))),(fl,': f36(0)','f%d = 0; '%last+m)]
    arr=len(mid)
    D+=[('int f36; int m[%d]; int e;'%arr,'','f36 = 0; e = 0; for (int i = 0; i < %d; i++) m[i] = 0;'%arr),('int f36; int m[%d]; int e;'%arr,': f36(0)','e = 0; for (int i = 0; i < %d; i++) m[i] = 0;'%arr),('int f36; int m[%d]; int e;'%arr,'','f36 = 0; e = 0; '+''.join('m[%d] = 0; '%k for k in range(arr))),
        ('int m0[1]; int m[%d]; int e;'%arr,'','m0[0] = 0; e = 0; __builtin_memset(m, 0, sizeof(m));'),('int f36; int m[%d]; int e;'%arr,'','f36 = 0; e = 0; __builtin_memset(m, 0, sizeof(m));'),('int m[%d];'%len(t),'','m[0] = 0; m[%d] = 0; for (int i = 0; i < %d; i++) m[1 + i] = 0;'%(len(t)-1,arr))]
    for d,ini,b in D:
     for q in ('virtual ~Cv();','virtual ~Cv() {}',''):
      V.append(H+'struct Cv : B0 { %s Cv(); %s };\nCv::Cv() %s { %s }\n// as ._ZN2CvC1Ev %s\n'%(d,q,ini,b,a)); N.append((d,b,q))
    r=tryd.score(a,V,['-O3']); print(a,[x[0] for x in r]); m=min(range(len(V)),key=lambda i:r[i][0]); print(N[m],'; '.join(r[m][1])[:400])
    if r[m][0]==0: open(S+'/gm/o3_%s.cpp'%a,'w').write(V[m])
go('00b23a90',5);go('00b23cfc',5);go('00b23d9c',6);go('00b23e40',6)
