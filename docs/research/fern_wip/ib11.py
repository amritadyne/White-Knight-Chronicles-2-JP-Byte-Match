from ib5 import *
x=open(S+'/best/00d8ff90.cpp').read(); init('00d8ff90',x)
fn=x[x.index('static void cvs('):x.index('\nCx::Cx(')]
i=fn.index('const float* v = p;'); hd=fn[:i].replace('static void cvs(','union Up { const float* f; const char* c; unsigned long u; }; static void cvs(')
def L(sh,p): return ' '.join('o[%s].v[%d](i & 3) = %s[%d];'%(sh,k,p,k) for k in range(3))
adv='v = (const float*)((const char*)v + st);'; A='const float* v = p; int i; for (i = 0; i < n; i++) { '+L('i / 4','v')+' '+adv+' } '
F={'u1':A+'Up w; w.f = v; w.c -= st; for (; i < pn; i++) { '+L('i >> 2','w.f')+' } }',
'u2':A+'Up w; w.f = (const float*)((const char*)v - st); for (; i < pn; i++) { '+L('i >> 2','w.f')+' } }',
'u3':'Up w; w.f = p; int i; for (i = 0; i < n; i++) { '+L('i / 4','w.f')+' w.c += st; } w.c -= st; for (; i < pn; i++) { '+L('i >> 2','w.f')+' } }',
'u4':A+'Up w; w.f = (const float*)((const char*)v - st); const float* l = w.f; for (; i < pn; i++) { '+L('i >> 2','l')+' } }',
'u5':A+'Up w; w.f = v; w.u -= st; const float* l = w.f; for (; i < pn; i++) { '+L('i >> 2','l')+' } }',
'u6':A+'Up w; w.f = v; Up y; y.c = w.c - st; const float* l = y.f; for (; i < pn; i++) { '+L('i >> 2','l')+' } }'}
J=[(x,'0')]+[(x.replace(fn,hd+v+' };'),k) for k,v in F.items()]
ev(J,out='hp/ib11'); s=open(S+'/hp/ib11.cpp').read(); show(s); raw(s,n=0,m=30)
