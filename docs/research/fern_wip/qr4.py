import re,bat
from rj import *
s=re.sub(r'\n// as.*','',open(S+'/keep/z1df4.cpp').read())
def sub(a,b):
    global s
    assert a in s,a; s=s.replace(a,b,1)
sub('t->cnt++; if (t->cnt > t->mx) t->mx = t->cnt;','@M'); sub('push(&t->hd, h);','@U'); sub('else push(&t->fr, h); h = 0; }','else @W h = 0; }')
sub('if (h) { Fh_tw','if (@A) { Fh_tw'); sub('if (h == 0) { void* q','if (@B) { void* q'); sub('if (unlikely(fresh)) h->fl |= 0x80;','@X'); sub('if (unlikely(fresh)) { fn_00ae268c','if (@Y) { fn_00ae268c')
sub('if (!(0x80 & fl)) h = pop(&t->fr);','@O'); sub('if (unlikely(!fn_00ac85a8(path, &b)))','if (@Z)'); sub('likely(q != 0) ?','@Q ?'); sub('s8 fresh','@R fresh')
s=s.replace('static inline void push(','struct T_tw : T {};\nstatic inline void pu2(Fh** p, Fh* h) { if (likely(h != 0)) { h->nx = *p; *p = h; } }\nstatic inline void pu3(Fh** p, Fh* h) { if (h) { h->nx = *p; *p = h; } }\nstatic inline void push(',1)
P=['%s(&%s, h);'%(p,q) for p in ('push','pu2','pu3') for q in ('t->@',)]
Mx=[]
for a in ('++t->cnt > t->mx','t->mx < ++t->cnt'): Mx+=['if (%s) t->mx = t->cnt;'%a,'if (likely(%s)) t->mx = t->cnt;'%a,'if (unlikely(%s)) t->mx = t->cnt;'%a]
Mx+=['t->cnt++; if (unlikely(t->cnt > t->mx)) t->mx = t->cnt;','t->cnt++; if (likely(t->mx < t->cnt)) t->mx = t->cnt;','t->cnt++; if (t->cnt > t->mx) t->mx = t->cnt;','{ u32 c = ++t->cnt; if (likely(c > t->mx)) t->mx = c; }','{ u32 c = ++t->cnt; if (c > t->mx) t->mx = c; }','++t->cnt; t->mx = mxr(t->mx, t->cnt);']
nz=lambda x:[x,'likely(%s != 0)'%x,'unlikely(%s != 0)'%x,'%s != 0'%x]
o=dict(M=Mx,U=[p.replace('@','hd') for p in P],W=[p.replace('@','fr') for p in P],A=nz('h'),B=['h == 0','unlikely(h == 0)','likely(h == 0)','!h'],X=['if (unlikely(fresh)) h->fl |= 0x80;','if (fresh) h->fl |= 0x80;','if (likely(fresh)) h->fl |= 0x80;'],Y=['unlikely(fresh)','fresh','likely(fresh)'],O=['if (!(0x80 & fl)) h = pop(&t->fr);','if (!(fl & 0x80)) { h = pop(&t->fr); }','if ((fl & 0x80) == 0) h = pop(&t->fr);','if (likely(!(fl & 0x80))) h = pop(&t->fr);'],Z=['unlikely(!fn_00ac85a8(path, &b))','!fn_00ac85a8(path, &b)','!likely(fn_00ac85a8(path, &b))'],Q=['likely(q != 0)','q != 0','q','unlikely(q != 0)'],R=['s8','bool','u8','int'],t=['T* t','T_tw* t'][:1])
def g(c): return re.sub(r'@([A-Z])',lambda m:c[m[1]],s)
import sys
rand('00ad1df4',o,g,float(sys.argv[1]),[k for k in o if k!='t'],seed=int(sys.argv[2]))
