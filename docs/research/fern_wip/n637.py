import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n632,n633,n630; from n633 import *
H3=BASE['0'].replace(TD+'\n','')
G='''/* cleanup on the exception path only: the normal path calls tidy itself */
struct Gc { Bs<E>* t; bool on; Gc(Bs<E>* p) : t(p), on(true) {} ~Gc() { if (on) Tr<E>::tidy(t, true, 0); } };
struct Gi { Bs<E>* t; bool on; Gi(Bs<E>* p) : t(p), on(true) {} ~Gi() { if (on) t->tidy(true); } };
'''
END=' { Bs<E> t(s); @T h(&t); Oi_A r = putm(d, i, io, fill, neg, t); h.on = false; Tr<E>::tidy(&t, true, 0); g.on = false; Tr<E>::tidy(&s, true, 0); return r; }'
END2=' Bs<E> t(s); @T h(&t); Oi_A r = putm(d, i, io, fill, neg, t); h.on = false; Tr<E>::tidy(&t, true, 0); g.on = false; Tr<E>::tidy(&s, true, 0); return r;'
def conv(t,gs,gt,e,decl):
  e=e.replace('@T',gt).replace('_A','_'+t.split('// as ')[1].split(' ')[1].strip())
  assert decl in t,decl
  t=t.replace(decl,decl+' %s g(&s);'%gs,1).replace(' return putm(d, i, io, fill, neg, s);',e).replace('bool neg, Bs<E> s) const','bool neg, Bs<E>& s) const').replace('struct Mb ',G+'struct Mb ',1)
  return t
if __name__=='__main__':
  J=[]
  for ks in ('','z','za'):
    n632.DT={'0':ai(H3,ks)}
    for l in 'bh':
      for p in '02':
        for en,e in (('1',END),('2',END2)):
          t,sy=mb(l,'u32','0',p); J.append((conv(t,'Gc','Gi',e,'Bs<E> s(p, n);'),'_'.join((ks,l,p,en))))
  r=shape(a,sy,J,['-O2']); print(len(J),[x[:2] for x in r][:14],str(r[-1])[:300]); open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0]); print(run(a,sy,J,['-O2'])[:3])
