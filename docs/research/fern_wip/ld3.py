import ld2; from ld2 import *
D={a:dict(v) for a,v in F.items()}; F.clear()
HN={'s':'struct Hn { u16 hi, lo; };\n','b':'struct Hn { u32 hi : 16; u32 lo : 16; };\n','u':'union Hn { u32 v; struct { u16 hi, lo; }; };\n','c':'struct Hn { u16 hi, lo; u32 a() const { return hi; } };\n'}
for a,v in D.items():
  for k,s in v.items():
    if k[0]!='0' or k[2]=='c': continue
    for n,h in HN.items():
      t=s.replace(W0,W0+h).replace('u32 id, u32 i','Hn id, u32 i').replace('Ejj','E2Hnj').replace('(id >> 16)','id.hi').replace('(u16)id','id.lo').replace('u16 lo = id;','u16 lo = id.lo;').replace('u16 lo2 = id;','u16 lo2 = id.lo;')
      A_(a,n+k,t)
      if k[1] in 'bc' and k[2]=='a': A_(a,n+k+'r',t.replace('Hn id, u32 i) { ','Hn id0, u32 i) { Hn id = id0; '))
if __name__=='__main__': main()
