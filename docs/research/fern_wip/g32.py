from gt import *
import itertools
exec(open(S+'/g30.py').read().split("O=[]")[0].split('from gt import *',1)[1])
O=[]
l1='for (int i = 0; i < t->p.n; i++) { t->p[i].o = o; o += t->p[i].n; }'
C='fn_00da39f8((i << (32 - t->bits)) | q, s, f, &k[%s])'
IN=['for (int q = 0; q < t->p[i].n; q++) { if (%s == 1) R; }'%(C%'j++'),'for (int q = 0; q < t->p[i].n; q++) { if (%s == 1) R; j++; }'%(C%'j'),'for (int q = 0; q < t->p[i].n; q++, j++) { if (%s == 1) R; }'%(C%'j'),'for (int q = 0; q < t->p[i].n; q++) { u16* w = &k[j]; j++; if (%s == 1) R; }'%(C.replace('&k[%s]','w')),
 'int q = 0; for (; q < t->p[i].n; q++) { if (%s == 1) R; } j += q;'%(C%'j + q'),'const int n = t->p[i].n; for (int q = 0; q < n; q++) { if (%s == 1) R; } j += n;'%(C%'j + q'),'u16* w = &k[j]; int q; for (q = 0; q < t->p[i].n; q++) { if (%s == 1) R; } j += q;'%(C.replace('&k[%s]','w + q')),'u16* w = &k[j]; int q; for (q = 0; q < t->p[i].n; q++) { if (%s == 1) R; } j += q;'%(C.replace('&k[%s]','w++')),'u16* w = &k[j]; int q; for (q = 0; q < t->p[i].n; q++) { if (%s == 1) R; } j += q;'%(C.replace('&k[%s]','&w[q]'))]
RT=[('bool','int r = 0;','r = 1','r'),('bool','int r = 0;','r |= 1','r'),('hkR','int r = 0;','r = 1','hkR(r != 0)'),('hkR','bool r = false;','r = true','hkR(r)'),('int','bool r = false;','r = true','r'),('int','int r = 0;','r = 1','r & 1'),('bool','unsigned r = 0;','r = 1','r & 1')]
for x,(rt,ini,R,ret),j0 in itertools.product(IN,RT,['int','u32']):
    O.append(t[:i]+'struct hkR { char v; hkR(bool b) : v(b) {} };\nextern "C" %s fn_00d820e0(T* t, void* s, int m) { int o = 0; '%rt+l1+' Hk<u16>& k = t->k; k.ss(o); u32 f = m != 5; %s %s j = 0; '%(ini,j0)+'for (int i = 0; i < t->p.n; i++) { '+x.replace('R;',R+';')+' } t->m = m; t->b = 1; return %s; }\n'%ret)
V('00d820e0',O,show=1800)
