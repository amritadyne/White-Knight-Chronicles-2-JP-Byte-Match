import os,itertools
S=os.environ['S']
from rp1 import *
src=open(S+'/u2/rq23.py').read(); i=src.index('for sg in'); exec(src[:i])
H=H.replace('S& fn_00c6c998(S&, int)','S& fn_00c6c998(S&, u32)').replace('bool operator!=(const It& o) const { return p != o.p; }','bool operator!=(const It& o) const { return p != o.p; } bool operator==(const It& o) const { return p == o.p; }')
L=[]
for c in ('if ((*i).p) stub_00b0f3a0((*i).p, n);','{ void* p = (*i).p; if (p) stub_00b0f3a0(p, n); }','{ if (!(*i).p) continue; stub_00b0f3a0((*i).p, n); }'):
 for dc in ('It i = a.bg(), e = a.en();','It e = a.en(); It i = a.bg();','It i = a.bg(); const It e = a.en();'):
  for lp in ('for (; i != e; ++i) C','for (; e != i; ++i) C','while (i != e) { C ++i; }','for (;;) { if (i == e) break; C ++i; }','if (i != e) do { C ++i; } while (e != i);','for (; !(i == e); ++i) C','for (; !(e == i); ++i) C'):
   if 'continue' in c and '{ C' in lp: continue
   L.append(dc+' '+lp.replace('C',c))
for l in L:
  for r in ('Br& a = ((T*)t)->a;',):
   V.append(H+'extern "C" void fn(T* t, int n) { ind(n); fn_00c6b7a8(fn_00c61740(fn_00c61740(cout_, s1), t->nm)); ind(n); fn_00c6b7a8(fn_00c61740(cout_, s3)); n++; ind(n); fn_00c6b7a8(fn_00c6c998(fn_00c61740(cout_, s4), t->v)); stub_00b10a20(((T*)t)->m, n); stub_00b0fb68(((T*)t)->k, n); %s %s n--; ind(n); fn_00c6b7a8(fn_00c61740(cout_, s5)); }\n// as .fn 00b112d0\n'%(r,l))
go('00b112d0',V)
