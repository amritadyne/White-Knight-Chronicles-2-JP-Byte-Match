from hv1 import *; import itertools
s=open(S+'/hp/kp8.cpp').read(); init('00cc0700',s); J=[]
tr=re.search(r'inline void R3::tr\(\) \{.*?\}\n',s)[0]
P=[('E(0,1)','E(1,0)'),('E(0,2)','E(2,0)'),('E(1,2)','E(2,1)')]
SW=['t = %s; %s = %s; %s = t; ','{ const float t = %s; %s = %s; %s = t; } ','sw(%s, %s); ','{ const float x_ = %s, y_ = %s; %s = y_; %s = x_; } ','{ const float x_ = %s, y_ = %s; %s = x_; %s = y_; } ','{ float& x_ = %s; float& y_ = %s; const float t = x_; x_ = y_; y_ = t; } ']
def g(k,a,b):
  f=SW[k]; return f%{0:(a,a,b,b),1:(a,a,b,b),2:(a,b),3:(a,b,a,b),4:(a,b,b,a),5:(a,b)}[k]
E1=['col(C).at(R)','((UF*)this)[C].f[R]','((UF&)col(C)).f[R]']; X0=['((float*)this)[%d]','((UF&)a).f[%d]','a.at(%d)','((UF&)*this).f[%d]']
for k in range(6):
  for fl in itertools.product((0,1),repeat=3):
    for (b,x),(c,y) in itertools.product(enumerate(X0),enumerate(E1)):
      for w in range(3):
        if w and k==0: continue
        def f(m):
          r,kk=int(m[1]),int(m[2]); return (x%r) if kk==0 else y.replace('C',str(kk)).replace('R',str(r))
        t='float t; '*(k==0)+''.join(g(k,*(p[::-1] if z else p)) for p,z in zip(P,fl)); t=re.sub(r'E\((\d),(\d)\)',f,t)
        J.append((s.replace(tr,'inline void R3::tr() { '+t+' }\n'),(k,fl,b,c)))
        if w==1: J[-1]=(J[-1][0].replace('tr(); return OK_; ','tr(); Rs r_ = OK_; return r_; '),(k,fl,b,c,'r'))
        if w==2: 
          z=J[-1][0]; j=z.index('Rs R3::inv(float e) {')
          z=z[:j]+z[j:].replace('return FAIL_;','return res;').replace('tr(); return OK_;','tr(); res = OK_; return res;').replace('if (!(e','Rs res = FAIL_; if (!(e',1); J[-1]=(z,(k,fl,b,c,'res'))
print(len(J)); ev(J,out='hp/kp9',top=6); raw(open(S+'/hp/kp9.cpp').read(),n=0,m=70)
