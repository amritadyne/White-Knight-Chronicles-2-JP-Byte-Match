from iu2 import *
J=[]
for f in ('iu4','iu3'):
  s=open(S+'/hp/%s.cpp'%f).read(); init('00e7ca30',s)
  m=re.search(r'template <class T> struct Aq : Ar<T> \{(.*?)\};\n',s); 
  x=s.replace(m.group(0),'').replace('Aq<','Ar<').replace('  void ss(int k) {',m.group(1).replace('this->','').rstrip()+'\n  void ss(int k) {',1)
  J.append((x,f))
  for h in HD: 
    k=x.index('  Ck* src = ch[0];'); J.append((x[:k]+h+x[x.index('  for (;;)'):],(f,HD.index(h))))
  J.append((x.replace('ch.d[wr] =','ch[wr] ='),f+'cw'))
ev(J,out='hp/iu6',top=5); r=open(S+'/hp/iu6.cpp').read(); show(r,w=170); raw(r,n=0,m=50)
