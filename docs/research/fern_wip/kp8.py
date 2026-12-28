from hv1 import *; import itertools
s=open(S+'/hp/kp7.cpp').read(); init('00cc0700',s); J=[]
tr=re.search(r'inline void R3::tr\(\) \{.*?\}\n',s)[0]
src=open(S+'/kp6.py').read(); exec(src[src.index('TRs=['):src.index('Ef=[')])
E0=['a.at(%d)','((UF&)a).f[%d]','((UF&)*this).f[%d]','((float*)this)[%d]','a.fl(%d)','a.q_f()[%d]','X.at(%d)','((UF&)X).f[%d]','Y.f[%d]']
E1=['col(C).at(R)','((float*)&col(C))[R]','((UF*)this)[C].f[R]','(&a)[C].at(R)','((float*)this)[4 * C + R]','col(C).fl(R)','((UF&)col(C)).f[R]','Y_C.at(R)','((UF&)Y_C).f[R]','bc_C.at(R)']
for (a,t),(b,x),(c,y) in itertools.product(enumerate(TRs),enumerate(E0),enumerate(E1)):
  def f(m):
    r,k=int(m[1]),int(m[2]); return (x%r) if k==0 else y.replace('bc_C','bc'[k-1]).replace('C',str(k)).replace('R',str(r))
  pre=('W& X = a; ' if 'X' in x else '')+('UF& Y = (UF&)a; ' if x[0]=='Y' else '')+('W& Y_1 = col(1); W& Y_2 = col(2); ' if 'Y_' in y else '')
  J.append((s.replace(tr,'inline void R3::tr() { '+pre+re.sub(r'E\((\d),(\d)\)',f,t)+' }\n').replace('struct W { V4 q; W() {}','struct W { V4 q; W() {} inline float& fl(int i) { return *((float*)&q + i); } inline float* q_f() { return (float*)&q; }'),(a,b,c)))
print(len(J)); ev(J,out='hp/kp8',top=6); raw(open(S+'/hp/kp8.cpp').read(),n=0,m=70)
