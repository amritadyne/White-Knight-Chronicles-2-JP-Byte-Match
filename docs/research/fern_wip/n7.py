import n3; from n3 import *
o=[(l,s) for l,s in F['00af887c'] if l[0]=='s' and l[1]!='G' and l[2]!='6']; F.clear()
for l,s in o:
    for ix in ('u32','int'):
     for v in range(5):
      t=s.replace('T& operator[](u32 i)','T& operator[](%s i)'%ix).replace(R['n'],R['c'])
      t=t.replace('Q2* q_ = &o.q; Q2& q = *q_;','Q2& q = o.q;')
      if v==1: t=t.replace('Q2& q = o.q;','Q2& q = a[i].q;')
      if v==2: t=t.replace('Q2& q = o.q;','Q2& q = a[i].q;').replace('Ds& o = a[i];','').replace('o.','a[i].')
      if v==3: t=t.replace('Ds& o = a[i];','Ds* o_ = &a[i]; Ds& o = *o_;')
      if v==4: t=t.replace('Q2& q = o.q;','').replace('q.','a[i].q.')
      F.setdefault('00af887c',[]).append((l+ix[0]+str(v),t))
if __name__=='__main__': main()
