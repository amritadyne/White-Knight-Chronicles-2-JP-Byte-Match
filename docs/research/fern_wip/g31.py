from gt import *
import itertools
exec(open(S+'/g30.py').read().split("O=[]")[0].split('from gt import *',1)[1])
O=[]
L1=['for (int i = 0; i < t->p.n; i++) { t->p.d[i].o = o; o += t->p.d[i].n; }','for (int i = 0; i < t->p.n; i++) { P& e = t->p[i]; e.o = o; o += e.n; }','for (int i = 0; i < t->p.n; i++) { t->p[i].o = o; o += t->p[i].n; }']
for l1,(ty,ini,tv,ret),js,ac,rt in itertools.product(L1,[('int','0','1','r != 0'),('int','0','1','r == 1'),('int','0','1','r'),('bool','false','true','r')],[0,1,3],['t->p[i]','t->p.d[i]'],['bool','int']):
    X='if (fn_00da39f8((i << (32 - t->bits)) | q, s, f, &k[j + q]) == 1) r = %s;'%tv
    inner=[ 'for (int i = 0; i < t->p.n; i++) { int q; for (q = 0; q < A.n; q++) { X } j += q; }','for (int i = 0; i < t->p.n; i++) { int q = 0; while (q < A.n) { X q++; } j += q; }','','for (int i = 0; i < t->p.n; i++) { int q; for (q = 0; q < A.n; q++) { X } j = q + j; }'][js].replace('A',ac)
    O.append(t[:i]+'extern "C" %s fn_00d820e0(T* t, void* s, int m) { int o = 0; '%rt+l1+' Hk<u16>& k = t->k; k.ss(o); u32 f = m != 5; %s r = %s; int j = 0; '%(ty,ini)+inner.replace('X',X)+' t->m = m; t->b = 1; return %s; }\n'%ret)
V('00d820e0',O,show=1800)
