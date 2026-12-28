from exc import *; from hpre import H
A=H()+'''struct Rt { hkV a, b, c; }; struct Mo { char p[96]; hkV m_96; int a; Rt* m_116; }; struct Ve { hkV a, b; }; extern const V4 kmin, kone; extern const vector unsigned char pa, pb;
static inline V4 zz_() { const V4 z = {0,0,0,0}; return z; }
#define ZERO zz_()
static inline float gx(V4 q) { union { V4 q; float f[4]; } u; u.q = q; return u.f[0]; }
float f_(const Mo* m, const Ve* v) { const Rt* const r = m->m_116; const hkV& vb = v->b; '''
s=[('z','ZERO'),('ra','r->a.q'),('rb','r->b.q'),('rc','r->c.q'),('lo','vec_mergeh(ra, rc)'),('hi','vec_mergel(ra, rc)'),('r0','vec_mergeh(lo, rb)'),('p1','pa'),('r1','vec_perm(lo, rb, (vector unsigned char)p1)'),('p2','pb'),('r2','vec_perm(hi, rb, (vector unsigned char)p2)'),('x','vec_splat(vb.q, 0)'),('y','vec_splat(vb.q, 1)'),('zz','vec_splat(vb.q, 2)'),
('w0','vec_madd(x, r0, z)'),('w1','vec_madd(y, r1, w0)'),('w2','vec_madd(zz, r2, w1)'),('im','m->m_96.q'),('km','kmin'),('q','vec_max(im, km)'),('e0','vec_re(q)'),('ko','kone'),('e1','vec_nmsub(e0, q, ko)'),('e','vec_madd(e1, e0, e0)'),('ww','vec_madd(w2, w2, z)'),('l0','v->a.q'),('ll','vec_madd(l0, l0, z)'),('e3','vec_splat(e, 3)'),('l','vec_madd(ll, e3, z)'),('ew','vec_madd(e, ww, z)'),('s','vec_add(ew, l)'),('t0','vec_sld(s, s, 8)'),('t1','vec_sld(s, s, 4)'),('t2','vec_add(s, t0)'),('t3','vec_add(t2, t1)')]
s=[(a,b.replace('(vector unsigned char)','')) for a,b in s]
import exc
P=dict(p1='const vector unsigned char',p2='const vector unsigned char')
r=None
class T(str): pass
import re
_o=exc.exc
src=open(exc.__file__).read().replace("return pre+' '.join('%s %s = %s;'%(ty,n,tx(n))","return pre+' '.join('%s %s = %s;'%(PT.get(n,ty),n,tx(n))"); ns={}; exec(compile("PT=%r\n"%P+src,'x','exec'),ns)
r=ns['exc']('00ff1ca0',A,' }\n// as ._Z2f_PK2MoPK2Ve 00ff1ca0\n',s,'return gx(t3);',100,int(sys.argv[1]),'hp/jt1_'+sys.argv[1],'const V4'); raw(r,n=0,m=40)
