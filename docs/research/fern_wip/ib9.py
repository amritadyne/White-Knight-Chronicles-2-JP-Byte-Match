from ib5 import *
x=open(S+'/hp/cds.cpp').read(); init('00d8ff90',x)
fn=x[x.index('static void cvs('):x.index('\nCx::Cx(')]
a1='const float* v = p; int i; for (i = 0; i < n; i++) {'; assert a1 in fn
i0=fn.index(a1); L1=fn[i0+len(a1):fn.index(' v = (const float*)((const char*)v + st); }')]
hd=fn[:i0]; L2=fn[fn.index('for (; i < pn; i++) {')+len('for (; i < pn; i++) {'):fn.rindex('} } };')]
sub='((const char*)v - st)'
J=[(x,'0')]
F={}
F['l']=a1+L1+' v = (const float*)((const char*)v + st); } const float* const l = (const float*)%s; for (; i < pn; i++) {'%sub+L2.replace('v[0];','l[0];').replace('v[1];','l[1];').replace('v[2];','l[2];')+'} } };'
F['c']='const char* v = (const char*)p; int i; for (i = 0; i < n; i++) { const float* l = (const float*)v;'+L1.replace('= v[','= l[')+' v += st; } v -= st; for (; i < pn; i++) { const float* l = (const float*)v;'+L2.replace('= v[','= l[')+'} } };'
F['c2']=F['c'].replace('v -= st; for (; i < pn; i++) { const float* l = (const float*)v;','const float* l = (const float*)(v - st); for (; i < pn; i++) {')
F['w']=fn[i0:].replace('for (; i < pn; i++) {','while (i < pn) {').replace(L2+'}',L2+' i++; }')
F['do']=fn[i0:].replace('for (; i < pn; i++) {','if (i < pn) do {').replace(L2+'}',L2+' } while (++i < pn);')
F['u']=a1+L1+' v = (const float*)((unsigned long)v + st); } v = (const float*)((unsigned long)v - st); for (; i < pn; i++) {'+L2+'} } };'
F['idx']=a1+L1+' v = &v[0] ; v = (const float*)((const char*)v + st); } v = (const float*)&((const char*)v)[-st]; for (; i < pn; i++) {'+L2+'} } };'
F['last']=a1.replace('int i;','const float* l = p; int i;')+L1+' l = v; v = (const float*)((const char*)v + st); } for (; i < pn; i++) {'+L2.replace('= v[','= l[')+'} } };'
F['f']=a1+L1+' v = (const float*)((const char*)v + st); } pd(o, i, pn, (const float*)%s); } static inline void pd(Ar<FV>& o, int i, int pn, const float* v) { for (; i < pn; i++) {'%sub+L2+'} } };'
F['blk']=a1.replace('int i;','int i = 0;').replace('for (i = 0;','for (;')+L1+' v = (const float*)((const char*)v + st); } { const float* const l = (const float*)%s; while (i < pn) {'%sub+L2.replace('= v[','= l[')+' i++; } } } };'
F['j']=a1+L1+' v = (const float*)((const char*)v + st); } const float* l = (const float*)%s; for (int j = i; j < pn; j++) {'%sub+L2.replace('= v[','= l[').replace('i >> 2','j >> 2').replace('i & 3','j & 3')+'} } };'
F['j0']='int i = 0; const float* v = p; for (int j = 0; j < n; j++, i++) {'+L1+' v = (const float*)((const char*)v + st); } const float* l = (const float*)%s; for (; i < pn; i++) {'%sub+L2.replace('= v[','= l[')+'} } };'

F={}
A=a1+L1+' v = (const float*)((const char*)v + st); } '
F['phi']=A+'v = (const float*)%s; for (; i < pn; i++) {'%sub+L2+' v = (const float*)((const char*)v + 0); } } };'
F['ref']=A+'v = (const float*)%s; pd(o, i, pn, v); } static inline void pd(Ar<FV>& o, int i, int pn, const float*& v) { for (; i < pn; i++) {'%sub+L2+'} } };'
F['int']=A+'const int a = (int)v - st; for (; i < pn; i++) { const float* l = (const float*)a;'+L2.replace('= v[','= l[')+'} } };'
F['ul']=A+'const unsigned long a = (unsigned long)v - st; for (; i < pn; i++) { const float* l = (const float*)a;'+L2.replace('= v[','= l[')+'} } };'
F['il']=a1+L1+' v = (const float*)((int)v + st); } const int a = (int)v - st; for (; i < pn; i++) { const float* l = (const float*)a;'+L2.replace('= v[','= l[')+'} } };'
F['ncl']=A+'float* const l = (float*)%s; for (; i < pn; i++) {'%sub+L2.replace('= v[','= l[')+'} } };'
F['q']=A+'if (n < pn) { v = (const float*)%s; for (; i < pn; i++) {'%sub+L2+'} } } };'
F['sst']=A+'st = -st; v = (const float*)((const char*)v + st); for (; i < pn; i++) {'+L2+'} } };'
F['adr']=A+'for (; i < pn; i++) { const float* l = (const float*)%s; '%sub+L2.replace('= v[','= l[')+'} } };'
F['stp']=A+'const char* const c = (const char*)v; const float* const l = (const float*)(c - st); for (; i < pn; i++) {'+L2.replace('= v[','= l[')+'} } };'
F['V4']=A+'const Fl3& l = *(const Fl3*)%s; for (; i < pn; i++) {'%sub+L2.replace('= v[','= l.f[')+'} } };'
F['dbl']='int i = 0; const float* v = p; '+a1.split('int i; ')[1].replace('i = 0','')+L1+' v = (const float*)((const char*)v + st); } v = (const float*)%s; for (; i < pn; i++) {'%sub+L2+'} } };'
F['lx']=A.replace('i < n','i < n')+'const float* l = (const float*)%s; for (; i < pn; i++) { const float* q = l;'%sub+L2.replace('= v[','= q[')+' l = q; } } };'
F['m']=a1.replace('int i;','int i; int c = n;').replace('i < n','i < c')+L1+' v = (const float*)((const char*)v + st); } v = (const float*)%s; for (; i < pn; i++) {'%sub+L2+'} } };'
x=x.replace('static void cvs(','struct Fl3 { float f[3]; }; static void cvs(')
for k,v in list(F.items()):
  J.append((x.replace(fn,hd+v),k));  J.append((x.replace(fn,(hd+v).replace('i < pn','pn > i')),k+'r'))
ev(J,out='hp/ib9',top=8); s=open(S+'/hp/ib9.cpp').read(); show(s); raw(s)
