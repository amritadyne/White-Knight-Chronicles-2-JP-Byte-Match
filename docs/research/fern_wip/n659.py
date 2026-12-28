import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n654,n658; from n658 import *
AT={k:AT[k] for k in 'wxyu'}
AT['X']='static inline '+AI+'E at(const E* p) { union { E e; int i; } c; c.i = *p; return c.e; }'
AT['Y']='static inline '+AI+'E at(const E* p) { union { E e[2]; int i; } c; c.i = *p; return c.e[1]; }'
AT['Z']='static inline '+AI+'int at(const E* p) { union { int e; u32 i; } c; c.i = *p; return c.e; }'
AT['Q']='static inline '+AI+'u32 at(const E* p) { union { int e; u32 i; } c; c.e = *p; return c.i; }'
LP.clear()
for i,c1 in enumerate(('Z <= at(@)','(u32)Z <= (u32)at(@)','!(at(@) < Z)')):
 for j,c2 in enumerate(('% <= Q','at(@) <= Q')):
  LP['a%d%d'%(i,j)]="for (n = 0; C1 && C2; ++n) ;".replace('C1',c1).replace('C2',c2).replace('@','p + n').replace('%','p[n]')
  LP['b%d%d'%(i,j)]="const E* q = p; for (n = 0; C1 && C2; ++q) ++n;".replace('C1',c1).replace('C2',c2).replace('@','q').replace('%','*q')
  LP['c%d%d'%(i,j)]="n = 0; for (const E* q = p; C1 && C2; ++q, ++n) ;".replace('C1',c1).replace('C2',c2).replace('@','q').replace('%','*q')
  LP['d%d%d'%(i,j)]="n = 0; while (C1 && C2) ++n;".replace('C1',c1).replace('C2',c2).replace('@','&p[n]').replace('%','p[n]')
  LP['e%d%d'%(i,j)]="for (n = 0; C1; ++n) if (!(C2)) break;".replace('C1',c1).replace('C2',c2).replace('@','p + n').replace('%','p[n]')
def gg(h,zz):
 for l in LP:
  body=zz+" Z = mk('0', cv); bool neg = false; "+PTT['0']+' u32 n; '+LP[l]+' Bs<E> s(p, n); if (n == 0) s.appendi(1, Z); return putm(d, i, io, fill, neg, s);'
  body=re.sub(r'\bQ\b','Z + 9',re.sub(r'\bM\b',"mk('-', cv)",body)); t,sy=mk(a,'u16','01037b64','const Bs<E>& v',body,h=h); yield t,l,sy
J=[]
for ks,d in (('znaecpih',DTX),('znae','  ~Bs() { tidy(true); }')):
 for zz in ('E','const E&'):
  for t,n,sy in gg(ai(HB.replace(TD,d),ks),zz):
   for an,at in AT.items(): J.append((aisr.app(t.replace(MK0,W+at+'\n'+MK0),(),'',584),'_'.join((ks,zz,n,an))))
if __name__=='__main__':
  print(len(J)); r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:9]); rr=run(a,sy,[J[x[2]] for x in r[:80]],['-O2']); print(rr[:3])
  open(S+'/mp_0103fdec.cpp','w').write(J[r[0][2]][0])
