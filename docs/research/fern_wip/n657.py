import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n654; from n654 import *
LP.clear(); LP.update({'a':"for (n = 0; Y <= p[n] && p[n] <= Q; ++n) ;",'l':"n = 0; while (Y <= p[n] && p[n] <= Q) ++n;"})
YS={'s':('struct Wz { E v; };',"Wz z_ = { mk('0', cv) };",'z_.v','z_.v'),'S':('struct Wz { E v; };',"Wz z_; z_.v = mk('0', cv);",'z_.v','z_.v'),'a':('',"E z_[1]; z_[0] = mk('0', cv);",'z_[0]','z_[0]'),
'i':('static inline __attribute__((always_inline)) E id_(E a) { return a; }',"E z_ = mk('0', cv);",'z_','id_(z_)'),'I':('static inline E id_(const E& a) { return a; }',"E z_ = mk('0', cv);",'z_','id_(z_)'),'j':('static inline __attribute__((always_inline)) int id_(int a) { return a; }',"const E z_ = mk('0', cv);",'z_','id_(z_)'),'p':('',"E z_ = mk('0', cv); const E* y_ = &z_;",'z_','*y_'),'q':('',"E z_ = mk('0', cv); const E& y_ = z_;",'z_','y_')}
J=[]
for ks,d in (('znaecpih',DTX),('znae','  ~Bs() { tidy(true); }'),('zn','  ~Bs() { tidy(true); }')):
  for t,n,sy in gen(ai(HB.replace(TD,d),ks),'E'):
   if n[-1]=='1' : continue
   for y,(de,ini,z,yy) in YS.items():
    k=t.rindex('const {\n'); u=t[k:].replace("E Z = mk('0', cv);",ini); u=re.sub(r'\bY\b',yy,u); u=re.sub(r'\bZ\b',z,u)
    if n[3]!='0': continue
    tt=t[:k].replace('struct Oi_',de+'\nstruct Oi_',1)+u
    for pd in (582,585,588): J.append((aisr.app(tt,(),'',pd),'_'.join((ks,n,y,str(pd)))))
if __name__=='__main__':
  print(len(J)); r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:9]); rr=run(a,sy,[J[x[2]] for x in r[:80]],['-O2']); print(rr[:3])
  open(S+'/mp_0103fdec.cpp','w').write(J[rr[0][2]][0]) if 0 else open(S+'/mp_0103fdec.cpp','w').write(J[r[rr[0][2]][2]][0])
