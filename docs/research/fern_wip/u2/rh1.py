from rd8 import *
s=open(S+'/best/00b31514.cpp').read()
i=s.index('struct T { u32 h;'); V=[]
for A,sfx in (('00b31514','D1'),('00b31644','D1')):
  V=[]
  for b in ('fn_01059308(h); fn_01059408(h); fn_00bcdc40(h);','u32 k = h; fn_01059308(k); fn_01059408(h); fn_00bcdc40(h);'):
   for ty in ('Pn<Q8> a[2];','Pn<Q8> a, b;'):
    for d in ('D1','D2'):
     for q in range(8):
      z=s[:i]
      for n,k in enumerate(('fn_01059308(u32)','fn_01059408(u32)','fn_00bcdc40(u32)')):
        if q>>n&1: z=z.replace(k,k+' throw()')
      V.append(z+'struct T { u32 h; '+ty+' ~T(); };\nT::~T() { '+b+' }\n// as ._ZN1T%sEv %s\n'%(d,A))
  V.append(s.replace('00b31514',A))
  r,D=bat.score(A,V,fl=['-O3']); print(r); g3(A,V)
