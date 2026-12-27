import re,rp1
src=open('rq10.py').read() if 0 else open(__import__('os').environ['S']+'/u2/rq10.py').read()
src=src[:src.index('for a in sys.argv')]; exec(src)
for a in ('00b3f87c','00b3fbc8'):
  L=[]
  for v in V[a]:
    for o in ('r->busy = 0; r->sz = 0;','r->sz = 0; r->busy = 0;'):
     if o in v:
      w=v.replace(o,'').replace('cm(r, n);','cm(r, n); XX')
      w=w.replace('XX p = (u32)q;','p = (u32)q; '+o) 
      if 'XX' in w: w=w.replace('XX',o)
      L.append(w)
      L.append(w.replace('p = (u32)as(r, n, 50); cm(r, n);','p = (u32)as(r, n, 50); R* r = this->r; cm(r, n);').replace('void* q = as(r, n, 50); cm(r, n);','void* q = as(r, n, 50); R* r = this->r; cm(r, n);'))
  L=list(dict.fromkeys(L)); go(a,L)
