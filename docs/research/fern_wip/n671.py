import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n670 import *; import aisr,mkpad
TD='  ~Bs() { T::tidy(this, true, 0); }'; assert TD in HB
AI='__attribute__((always_inline)) '
def cd(h,w):
  i=h.index('  void tidy(bool built = false'); j=h.index('\n  }\n',i)+5
  b=h[i:j].replace('tidy(','tidyd('); k=b.index('{')+1
  b=b[:k]+' u32 q_ = n; '+' '.join('q_ = q_ * %d + 1;'%(3+x) for x in range(w))+b[k:]
  return h[:i]+b+h[i:]
DTX='  ~Bs() { u32 k_ = m_r; k_++; tidy(true); }'
F={'z':'  Bs& operator=(const Bs& s) {','a':'  Bs& assigni(','e':'  Bs& erase(u32 off = 0','p':'  Bs& appendi(','i':'  bool inside(','h':'  void chassign('}
def ai(h,ks):
  for k in ks: assert h.count(F[k])==1,k; h=h.replace(F[k],'  '+AI+F[k][2:])
  return h
DV={'x':HB.replace(TD,DTX),'D':cd(HB,6).replace(TD,'  '+AI+'~Bs() { tidyd(true); }'),'j':HB.replace(TD,'  ~Bs() { tidy(true); }'),'k':HB.replace(TD,'  '+AI+'~Bs() { tidy(true); }')}
def pad(t,n):
  j=t.index('struct Mg_'); t=t[:j]+mkpad.pad(0,0)+'static inline '+AI+'void pad_(u32 x) { %s }\n'%mkpad.stm(n)+t[j:]
  k=t.rindex('const {\n'); return t[:k]+'const {\n  pad_((u32)io);\n'+t[k+8:]
def go(a,sy,J,top=14):
  r=shape(a,sy,J,['-O2']); g={}
  for d,n,i in r:
    nn,ln=n.rsplit(':',1); k=nn.rsplit('_',1); g.setdefault((k[0],d,ln),[]).append(int(k[1]))
  for k in sorted(g,key=lambda k:k[1])[:top]: print(k,min(g[k]),max(g[k]),len(g[k]))
  open(S+'/mg_%s.cpp'%a,'w').write(J[r[0][2]][0]); open(S+'/mg_%s.sy'%a,'w').write(sy); return r
if __name__=='__main__':
  a='01037248'; J=[]
  for dv,h in DV.items():
   for ks in ('','za'):
    t,sy=mk(a,'u16','01034b60','Bs<E>&',BB['0'],h=ai(h,ks))
    for n in range(500,900,8): J.append((pad(t,n),dv+ks+'_%d'%n))
  r=go(a,sy,J); print(run(a,sy,[J[x[2]] for x in r[:30]],['-O2'])[:2])
