import os,re,itertools
t=open(os.environ['S']+'/u2/e1.py').read(); exec(t[:t.index("E('00aa2938'")])
H=H.replace('extern "C" {','extern "C" { int fn_00a9fa18(int*, void*, int); void fn_00a9db64(void*, int); int fn_00a9c1c4(void*); void fn_00aa6dcc(void*, int);',1).replace('int z','int z')
cl='int q = -128; if (x > -129) { q = x; if (x > 128) q = 128; } '
fx=['int v; if (!(x < 1.0f)) v = 4096; else if (x < -1.0f) v = -4096; else v = (int)(x * 4096.0f); fn_00a9e26c(b, n, v, y);','int v = 4096; if (x < 1.0f) { v = -4096; if (!(x < -1.0f)) v = (int)(x * 4096.0f); } fn_00a9e26c(b, n, v, y);']
E('00a9e2f4','float x, float y','ff',al('fn_00a9c218(b, 0)',fx[0])+al('fn_00a9c218(b, 0)',fx[1]))
E('00a9fb60','void* k, float x, float y','Pvff',al('fn_00a9fa18(b, k, 0)',fx[0])+al('fn_00a9fa18(b, k, 0)',fx[1]))
E('00a9e3e0','int x, float v','if',al('fn_00a9c218(b, 0)',cl+'fn_00a9e26c(b, n, fn_00a9c3ac(q), v);'))
E('00a9fc54','void* k, int x, float v','Pvif',al('fn_00a9fa18(b, k, 0)',cl+'fn_00a9e26c(b, n, fn_00a9c3ac(q), v);'))
H=H.replace('int m_40; }','int m_40; int y[163]; int m_696; }').replace('fn_00a9c1c4(void*)','fn_00a9c1c4(Sn**)').replace('extern "C"','struct Sn { char z[60]; char m_60; };\nextern "C"',1).replace('fn_00aa6dcc(void*, int)','fn_00aa6dcc(void*, int)')
O=[]
for body in ['for (int i = 0; i < n; i++) CALL(b[i]);','for (int i = 0; i < n; i++) CALL(*b++);','for (int i = 0; i < n; i++, b++) CALL(*b);']: O.append(body)
for al_ in ['Sn** b = (Sn**)__builtin_alloca(g_01538b14_.m_40 * 4);']:
    E('00a9dd18','int k','i',['fn_00a92520(); if (g_01538b14_.m_696 != k) { '+x+al_.replace('Sn** b =','b =')+y+' int n = fn_00a9c1c4(b); '+o.replace('CALL(*b++)','fn_00a9db64(*b++, 0)').replace('CALL(*b)','fn_00a9db64(*b, 0)').replace('CALL(b[i])','fn_00a9db64(b[i], 0)')+' } fn_00a91634();' for o in O for x,y in (('Sn** b; g_01538b14_.m_696 = k; ',''),('Sn** b; ',' g_01538b14_.m_696 = k;'))])
    E('00a9ea8c','','v',['fn_00a92520(); '+al_+' int n = fn_00a9c1c4(b); fn_00a91634(); '+o.replace('CALL(*b++)','fn_00aa6dcc(&(*b++)->m_60, 8)').replace('CALL(*b)','fn_00aa6dcc(&(*b)->m_60, 8)').replace('CALL(b[i])','fn_00aa6dcc(&b[i]->m_60, 8)') for o in O])
