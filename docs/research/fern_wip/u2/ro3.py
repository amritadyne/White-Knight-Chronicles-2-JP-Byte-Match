import tryd,os,re,itertools; S=os.environ['S']
s=open('/home/user/land/src/game/o3_00b23bcc.cpp').read().replace('_00b23bcc','').replace('extern "C" void stub_any();\n','')
i=s.index('struct Cv '); H=s[:i]
def go(a,n):
    V=[];N=[]
    O=[36,52,40,44,48] if n==5 else [36,56,40,44,48,52]
    F='mutable int '+', '.join('f%d'%x for x in sorted(O))+';'
    st=lambda L:' '.join('f%d = 0;'%x for x in L)
    for k in range(0,n):
     for qual in ('','const','volatile'):
      for rev in (0,1):
       L=O if not rev else O
       x,y=O[:k],O[k:]
       for inv in (0,1):
        a1,b1=(st(x),st(y))
        body=(a1+' ini();') ; ini=b1
        if inv: body='ini(); '+b1; ini=a1
        FF=F if qual!='volatile' else F
        V.append(H+'struct Cv : B0 { %s Cv(); virtual ~Cv(); void ini() %s { %s } };\nCv::Cv() { %s }\n// as ._ZN2CvC1Ev %s\n'%(FF,qual,ini,body,a)); N.append((k,qual,inv))
        if rev: V[-1]=V[-1].replace('Cv::Cv() {','Cv::Cv() : B0() {'); 
    # static init function taking pointers
    for pt in ('Cv*','const Cv*','volatile Cv*','void*','int*','u32'):
     for k in range(0,n):
      x,y=O[:k],O[k:]
      V.append(H+'struct Cv : B0 { %s Cv(); virtual ~Cv(); static void ini(%s q) { Cv* c = (Cv*)q; %s } };\nCv::Cv() { %s ini((%s)this); }\n// as ._ZN2CvC1Ev %s\n'%(F,pt,' '.join('c->f%d = 0;'%z for z in y),st(x),pt,a)); N.append((k,pt))
    r=tryd.score(a,V,['-O3']); print(a,sorted(x[0] for x in r)[:12]); m=min(range(len(V)),key=lambda i:r[i][0]); print(N[m],'; '.join(r[m][1])[:400])
    if r[m][0]==0: open(S+'/gm/o3_%s.cpp'%a,'w').write(V[m])
    return V[m]
go('00b23a90',5);go('00b23d9c',6)
