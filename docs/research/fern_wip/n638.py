import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n632,n633,n630; from n633 import *
G='''/* the argument string, cleaned up inline on the exception path and by a call on the normal one */
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Gi { Bs<E>* t; bool on; Gi(Bs<E>* p) : t(p), on(true) {} ~Gi() { if (on) t->tidy(true); } };
'''
E1={'1':' { @B Bs<E>* t = new (b_) Bs<E>(s); Gi h(t); Oi_A r = putm(d, i, io, fill, neg, *t); h.on = false; Tr<E>::tidy(t, true, 0); return r; }',
'2':' @B new (b_) Bs<E>(s); Gi h((Bs<E>*)b_); Oi_A r = putm(d, i, io, fill, neg, *(Bs<E>*)b_); h.on = false; Tr<E>::tidy((Bs<E>*)b_, true, 0); return r;'}
BU={'u':'u32 b_[7];','c':'char b_[28] __attribute__((aligned(4)));','s':'struct { u32 w[7]; } b_[1];'}
def conv(t,e,bu):
  A_='_'+t.split('// as ')[1].split(' ')[1].strip()
  return t.replace(' return putm(d, i, io, fill, neg, s);',e.replace('@B',BU[bu]).replace('_A',A_)).replace('bool neg, Bs<E> s) const','bool neg, Bs<E>& s) const').replace('struct Mb ',G+'struct Mb ',1)
if __name__=='__main__':
  J=[]
  for ks in ('','z','za','zc'):
    n632.DT={'0':ai(BASE['0'],ks)}
    for l in 'b':
      for p in '02':
        for en,e in E1.items():
         for bu in BU:
          t,sy=mb(l,'u32','0',p); J.append((conv(t,e,bu),'_'.join((ks,l,p,en,bu))))
  r=shape(a,sy,J,['-O2']); print(len(J),[x[:2] for x in r][:14],str(r[-1])[:300]); open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0]); print(run(a,sy,J,['-O2'])[:3])
