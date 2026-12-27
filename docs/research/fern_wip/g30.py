from gt import *
import itertools
G='/home/user/land/src/game/'
t=open(G+'hklock_00d95c70.cpp').read().replace('_00d95c70',''); 
t=t.replace('struct P { int z[7]; int n; int y[5]; int o; };','struct P { int z[5]; int n; int y[13]; int o; int x[4]; };')
t=t.replace('struct T { int z[5]; u8 b; int y[6]; int bits; Hk<P> p; Hk<u16> k; u8 m; };','struct T { int z[5]; u8 b; int y[38]; int bits; Hk<P> p; int w[2]; Hk<u16> k; u8 m; };').replace('extern "C" void fnf8(','extern "C" int fn_00da39f8(').replace('extern "C" void fn_00da39f8','extern "C" int fn_00da39f8')
i=t.index('extern "C" void fn('); print(t[i:i+60])
O=[]
for rt,ini,st,js,ret in itertools.product(['bool'],['bool r = false;','int r = 0;'],['if (%s == 1) r = %s;','if (%s == 1) { r = %s; }'],[0,1,2],['return r;']):
    a='%s((i << (32 - t->bits)) | q, s, f, &k[%s])'
    tv='true' if 'bool' in ini else '1'
    inner=[ 'for (int i = 0; i < p.n; i++) { int q; for (q = 0; q < p[i].n; q++) { X } j += q; }','for (int i = 0; i < p.n; i++) { int q = 0; for (; q < p[i].n; q++) { X } j = q + j; }','for (int i = 0; i < p.n; i++) { for (int q = 0; q < p[i].n; q++) { X } j += p[i].n; }'][js]
    X=st%(a%('fn_00da39f8','j + q'),tv)
    for f in ['u32 f = m != 5; ','']:
        b='extern "C" bool fn_00d820e0(T* t, void* s, int m) { Hk<P>& p = t->p; int o = 0; for (int i = 0; i < p.n; i++) { p[i].o = o; o += p[i].n; } Hk<u16>& k = t->k; k.ss(o); '+f+ini+' int j = 0; '+inner.replace('X',X if f else X.replace(', f,',', m != 5,'))+' t->m = m; t->b = 1; '+ret+' }\n'
        O.append(t[:i]+b); O.append(t[:i]+b.replace('Hk<P>& p = t->p; ','').replace('p.n','t->p.n').replace('p[i]','t->p[i]'))
V('00d820e0',O,show=1800)
