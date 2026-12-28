import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n655; from n655 import *
LP.clear(); LP.update({'a':"for (n = 0; Z <= p[n] && p[n] <= Q; ++n) ;",
'1':"for (n = 0; (u32)Z <= p[n] && p[n] <= Q; ++n) ;",'2':"for (n = 0; (u32)Z <= (u32)p[n] && p[n] <= Q; ++n) ;",'3':"for (n = 0; (int)p[n] - (int)Z >= 0 && p[n] <= Q; ++n) ;",'4':"for (n = 0; zz <= p[n] && p[n] <= Q; ++n) ;",'5':"for (n = 0; zz <= p[n] && p[n] <= zz + 9; ++n) ;",'6':"for (n = 0; zz <= p[n] && p[n] <= Q; ++n) ;",'7':"for (n = 0; (u16)Z <= (u16)p[n] && p[n] <= Q; ++n) ;",'8':"for (n = 0; !(p[n] < Z || Q < p[n]); ++n) ;",'9':"for (n = 0; !(Z > p[n] || p[n] > Q); ++n) ;",'0':"for (n = 0; ; ++n) { const E& c = p[n]; if (c < Z || Q < c) break; }"})
J=[]
for ks,d in (('znaecpih',DTX),('znae','  ~Bs() { tidy(true); }')):
 for zz in ('E','const E&','const E'):
  for t,n,sy in gen(ai(HB.replace(TD,d),ks),zz):
   if n[-1]=='1' or n[2]=='4': continue
   for m in '05':
    for zt in (('E zz = Z;','const E& zz = Z;','int zz = Z;','u32 zz = Z;','const E zz = Z;') if n[1] in '456' else ('',)):
     for w in ((0,1,2) if zt else (0,)):
      Zd=[x for x in (zz+" Z = mk('0', cv); ",) ][0]
      x=t.replace(MK0,GG+MKX[m])
      if zt:
        z2=zt.replace('Z',"Z")
        anchor={0:'u32 n; ',1:'const E* p = v.my();',2:'bool neg'}[w]
        zz_=re.search(r"(?:const )?E&? Z = mk",x)
        x=x.replace(anchor,zt+' '+anchor,1) if anchor in x else x
      J.append((aisr.app(x,(),'',584),'_'.join((ks,zz,n,m,zt,str(w)))))
if __name__=='__main__':
  print(len(J)); r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:9]); rr=run(a,sy,[J[x[2]] for x in r[:80]],['-O2']); print(rr[:3])
  open(S+'/mp_0103fdec.cpp','w').write(J[r[0][2]][0])
