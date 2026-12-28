from hv1 import *; from pm import PM2 as A; import itertools,random
s=A.replace('struct Tf4 { W c0, c1, c2, c3;','struct Tf4 { W c0, c1, c2, c3; inline Tf4& operator=(const Tf4& o) { CPY return *this; }')+'''
extern "C" void qfr(W* q, const Tf4& r) __asm__("fn_01057564");
static inline void rv(W& o, const M3& t, const W& v) { RV }
static inline void tq(W& o, const Tf4& t, const W& v) { TQ }
struct St { W a, b, q0, q1, e; INI };
struct Ms { Tf4 t; St s; W m_144; };
void f_(const Tf4& t, Ms* m) { BD }
// as ._Z2f_RK3Tf4P2Ms 00fd0bd4
'''
init('00fd0bd4',re.sub(r'CPY|INI|RV|TQ|BD','',s))
CPY=['c0 = o.c0; col(1) = o.col(1); col(2) = o.col(2); c3 = o.c3;','c0 = o.c0; col(1) = o.col(1); col(2) = o.col(2); col(3) = o.col(3);','(M3&)*this = (const M3&)o; c3 = o.c3;','const V4 x = o.c0.q, y = o.col(1).q, z = o.col(2).q, w = o.c3.q; c0.q = x; col(1).q = y; col(2).q = z; c3.q = w;','const W& o1 = o.col(1); const W& o2 = o.col(2); c0 = o.c0; c1 = o1; c2 = o2; c3 = o.c3;']
RV=['V4 r = vec_madd(vec_splat(v.q, 0), t.a.q, ZERO()); r = vec_madd(vec_splat(v.q, 1), t.col(1).q, r); r = vec_madd(vec_splat(v.q, 2), t.col(2).q, r); o.q = r;','const V4 a = vec_splat(v.q, 0), b = vec_splat(v.q, 1), c = vec_splat(v.q, 2); V4 r = vec_madd(a, t.a.q, ZERO()); r = vec_madd(b, t.col(1).q, r); r = vec_madd(c, t.col(2).q, r); o.q = r;','V4 r = vec_madd(vec_splat(v.q, 0), t.col(0).q, ZERO()); r = vec_madd(vec_splat(v.q, 1), t.col(1).q, r); r = vec_madd(vec_splat(v.q, 2), t.col(2).q, r); o.q = r;']
TQ=['rv(o, (const M3&)t, v); o.add(t.c3, o);','W r; rv(r, (const M3&)t, v); o.add(t.c3, r);','rv(o, (const M3&)t, v); o.add(o, t.c3);','rv(o, (const M3&)t, v); o.q = vec_add(t.c3.q, o.q);']
WS={'f0':'c.at(3)','p':'((float*)&c)[3]'}
CC=['const float w = a.at(3); W c; tq(c, t, e); a = c; b = c; a.at(3) = w; ((int&)b.at(3)) = 0; ',
'const float w = a.at(3); tq(a, t, e); b = a; a.at(3) = w; b.at(3) = 0.0f; ',
'const float w = a.at(3); W c; tq(c, t, e); a = c; b = c; a.at(3) = w; b.at(3) = 0.0f; ',
'W c; tq(c, t, e); const float w = a.at(3); a = c; b = c; a.at(3) = w; ((int&)b.at(3)) = 0; ',
'const float w = a.at(3); tq(a, t, e); b = a; a.at(3) = w; ((int&)b.at(3)) = 0; ',
'float& w_ = a.at(3); const float w = w_; W c; tq(c, t, e); W& b_ = (&a)[1]; a = c; b_ = c; w_ = w; ((int&)b_.at(3)) = 0; ',
'W& b_ = (&a)[1]; const float w = a.at(3); W c; tq(c, t, e); a = c; b_ = c; a.at(3) = w; ((int&)b_.at(3)) = 0; ',
'W& b_ = (&a)[1]; const float w = a.at(3); tq(a, t, e); b_ = a; a.at(3) = w; ((int&)b_.at(3)) = 0; ']
QQ=['q0 = q; q1 = q; ','(&a)[2] = q; (&a)[3] = q; ','((M3*)this)->col(2) = q; ((M3*)this)->col(3) = q; ']
BD=['m->m_144.zero(); W q; qfr(&q, t); m->t = t; m->s.in(q, t);','m->m_144.zero(); W q; qfr(&q, t); m->t = t; St& s = m->s; s.in(q, t);','W q; m->m_144.zero(); qfr(&q, t); m->t = t; St* const s = &m->s; s->in(q, t);']
X=list(itertools.product((4,),range(3),range(4),range(8),range(3),range(3)))
def mk(x): return s.replace('CPY',CPY[x[0]]).replace('{ RV }','{ '+RV[x[1]]+' }').replace('{ TQ }','{ '+TQ[x[2]]+' }').replace('INI','inline void in(const W& q, const Tf4& t) { '+QQ[x[4]]+CC[x[3]]+'}').replace('{ BD }','{ '+BD[x[5]]+' }')
random.seed(2); random.shuffle(X)
R=ev([(mk(x),x) for x in X[:900]],out='hp/le2',top=5); raw(open(S+'/hp/le2.cpp').read(),n=0,m=60)
