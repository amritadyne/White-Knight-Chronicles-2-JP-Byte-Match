import sys,os,re
from so import *
w=sys.argv[1]
H=r'''
struct HV { V4 v; };
struct HTf { HV c0, c1, c2, t; HTf() {} HV& col(int i) { return (&c0)[i]; } const HV& col(int i) const { return (&c0)[i]; } HTf(const HTf& o) { HV* d = &c0; const HV* s = &o.c0; HV x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; } };
struct HSw { HV c0, c1, r0, r1, com; };
struct HMs { HTf tf; HSw sw; HV da; float r, ld, ad; u8 a, b, c; };
struct HB { virtual ~HB() {} };
struct HR : HB { virtual ~HR() {} virtual void st(void*, const void*) const; u16 size, count; };
struct HS : HR { u32 user; int type; virtual ~HS() {} };
struct HSr : HS { virtual ~HSr() {} };
struct HCx : HSr { virtual ~HCx() {} };
struct HSp : HCx { float radius; u32 pad[3]; HSp(float r) __asm__("fn_00d93058"); virtual ~HSp() {} } <AL>;
struct HMu : HS { int n; int z[3]; HV s[8]; const HV* gs() const { return s; } const HV& gi(int i) const { return s[i]; } int gn() const { return n; } };
struct Bd { const HS* s; u32 k; const HMs* m; const Bd* p; <BC> void ss(const HS* a, u32 b) { s = a; k = b; } };
struct Px; struct Pc { virtual void ad(const Px& p) = 0; <RSV> float ed; Pc() { <EI> } <PD> };
struct Pq { hkBool eo; Pq() : eo(false) {} hkBool ge() const { return eo; } virtual void ad(const Bd& a, const Bd& b) = 0; <QD> };
struct In; struct Dp; struct Il;
typedef void (*Fcp)(const Bd& a, const Bd& b, const In& i, Pc& c);
typedef void (*Fpn)(const Bd& a, const Bd& b, const In& i, Pq& c);
typedef void (*Flc)(const Bd& a, const Bd& b, const In& i, Pc& c, Pc* s);
struct Fn { void* cr; Fpn pn; Fcp cp; Flc lc; u32 z; };
struct Dp { u8 z[416]; u8 t[32][32]; u8 u[32][32]; Fn f[4]; Fpn gpn(int a, int b) const { <GF>pn; } Fcp gcp(int a, int b) const { <GF>cp; } Flc glc(int a, int b) const { <GF>lc; } };
struct In { const Dp* d; float z[7]; float tol; };
static inline void tps(HV& o, const HTf& m, const HV& t, const HV& p) { V4 x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); V4 zz = (V4){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, m.col(0).v, zz); y = vec_madd(y, m.col(1).v, x); z = vec_madd(z, m.col(2).v, y); o.v = vec_add(t.v, z); }
<SPD> static inline void sp3(HMs& ms, const HMs& o, const HV& p) { V4 x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); V4 zz = (V4){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, ms.tf.col(0).v, zz); y = vec_madd(y, ms.tf.col(1).v, x); z = vec_madd(z, ms.tf.col(2).v, y); <S3> }
struct FPc : Pc { Pc& c; FPc(Pc& o) : c(o) {} virtual void ad(const Px& p); <PD2> };
struct FPn : Pq { Pq& c; FPn(Pq& o) : c(o) {} virtual void ad(const Bd& a, const Bd& b); <QD2> };
template <class T> struct Ar2 { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct Ag { virtual ~Ag(); virtual void v2(); virtual void v3(); virtual void pn(const Bd&, const Bd&, const In&, Pq&); virtual void cp(const Bd&, const Bd&, const In&, Pc&); virtual void lc(const Bd&, const Bd&, const In&, Pc&, Pc*); virtual void pr(const Bd&, const Bd&, const In&, void*); int ref; void* mgr; };
struct Kp { u32 k; Ag* a; };
struct Mg : Ag { Ar2<Kp> ar; <SG> };
'''
PRE='const HMu* s = <CS>; <OB> HMs ms(*a.m); HSp sh(0.0f); '
O=dict(BC=['Bd(const Bd* q, const HMs* o) : m(o), p(q) {}','Bd(const Bd* q, const HMs* o) { p = q; m = o; }'],SPD=[''],AL=[''],S3=['ms.tf.t.v = vec_add(o.tf.t.v, z); ms.sw.c0.v = vec_add(o.sw.c0.v, z); ms.sw.c1.v = vec_add(o.sw.c1.v, z);', 'ms.tf.t.v = vec_add(z, o.tf.t.v); ms.sw.c0.v = vec_add(z, o.sw.c0.v); ms.sw.c1.v = vec_add(z, o.sw.c1.v);', 'ms.tf.t.v = vec_add(o.tf.t.v, z); ms.sw.c1.v = vec_add(o.sw.c1.v, z); ms.sw.c0.v = vec_add(o.sw.c0.v, z);', 'ms.tf.t.v = vec_add(z, o.tf.t.v); ms.sw.c1.v = vec_add(z, o.sw.c1.v); ms.sw.c0.v = vec_add(z, o.sw.c0.v);', 'ms.sw.c0.v = vec_add(o.sw.c0.v, z); ms.tf.t.v = vec_add(o.tf.t.v, z); ms.sw.c1.v = vec_add(o.sw.c1.v, z);', 'ms.sw.c0.v = vec_add(z, o.sw.c0.v); ms.tf.t.v = vec_add(z, o.tf.t.v); ms.sw.c1.v = vec_add(z, o.sw.c1.v);', 'ms.sw.c0.v = vec_add(o.sw.c0.v, z); ms.sw.c1.v = vec_add(o.sw.c1.v, z); ms.tf.t.v = vec_add(o.tf.t.v, z);', 'ms.sw.c0.v = vec_add(z, o.sw.c0.v); ms.sw.c1.v = vec_add(z, o.sw.c1.v); ms.tf.t.v = vec_add(z, o.tf.t.v);', 'ms.sw.c1.v = vec_add(o.sw.c1.v, z); ms.tf.t.v = vec_add(o.tf.t.v, z); ms.sw.c0.v = vec_add(o.sw.c0.v, z);', 'ms.sw.c1.v = vec_add(z, o.sw.c1.v); ms.tf.t.v = vec_add(z, o.tf.t.v); ms.sw.c0.v = vec_add(z, o.sw.c0.v);', 'ms.sw.c1.v = vec_add(o.sw.c1.v, z); ms.sw.c0.v = vec_add(o.sw.c0.v, z); ms.tf.t.v = vec_add(o.tf.t.v, z);', 'ms.sw.c1.v = vec_add(z, o.sw.c1.v); ms.sw.c0.v = vec_add(z, o.sw.c0.v); ms.tf.t.v = vec_add(z, o.tf.t.v);', 'const V4 t0 = o.tf.t.v, t1 = o.sw.c0.v, t2 = o.sw.c1.v; ms.tf.t.v = vec_add(t0, z); ms.sw.c0.v = vec_add(t1, z); ms.sw.c1.v = vec_add(t2, z);', 'tps(ms.tf.t, ms.tf, o.tf.t, p); tps(ms.sw.c0, ms.tf, o.sw.c0, p); tps(ms.sw.c1, ms.tf, o.sw.c1, p);', 'HV q; q.v = z; ms.tf.t.v = vec_add(o.tf.t.v, q.v); ms.sw.c0.v = vec_add(o.sw.c0.v, q.v); ms.sw.c1.v = vec_add(o.sw.c1.v, q.v);'],RSV=['virtual void rs() { ed = 3.40282e+38f; }'],EI=['rs();','ed = 3.40282e+38f;'],PD=['virtual ~Pc() {}'],PD2=['virtual ~FPc() {}',''],QD=['virtual ~Pq() {}'],QD2=['virtual ~FPn() {}',''],CS=['static_cast<const HMu*>(a.s)'],GF=['return f[t[a][b]].'],SG=[''],VC=['x'],
 OB=['',], TB=['const int tb = b.s->type;'], LP=['for (int i = 0; i < s->n; i++)','for (int i = 0; s->n > i; i++)'],
 ND=['Bd n(&a, &ms);'], P=['const HV& p = s->s[i];','const HV& p = s->gs()[i];'],
 X=['<ND> <TB>','<TB> <ND>'], TY=['sh.type'])
BODY=PRE+'<X> <LP> { <P> tps(ms.tf.t, ms.tf, a.m->tf.t, p); sh.radius = ((const float*)&p)[3]; n.ss(&sh, i); <CL> }'




MB=PRE+'<MX> for (int i = ar.n - 1; i >= 0; i--) { <PM> <SPP> sh.radius = ((const float*)&p)[3]; n.ss(&sh, i); <CL> e++; }'
A1=dict(PM=['const HV& p = s->s[e->k];'],MX=['<E0> <ND>','<ND> <E0>'],SPP=['tps(ms.tf.t, ms.tf, a.m->tf.t, p);'],E0=['Kp* e = &ar[0];','Ar2<Kp>& ar = this->ar; Kp* e = &ar[0];'])
fcp='static inline void fcp(const Bd& a, const Bd& b, const In& in, Pc& c) { '+BODY.replace('<CL>','in.d->gcp(<TY>, tb)(n, b, in, c);')+' }'
fpn='static inline void fpn(const Bd& a, const Bd& b, const In& in, Pq& c) { '+BODY.replace('<CL>','in.d->gpn(<TY>, tb)(n, b, in, c); if (c.ge()) break;')+' }'






HL=H.replace("struct In { const Dp* d; float z[7]; float tol; };","struct In { const Dp* d; float z[7]; float tol; }; struct Iz { const Dp* d; float z[7]; float tol; u32 w[27]; }; struct Li : <LB> { <LBZ> HV path; float mx, len; void* cf; };")
HL=HL.replace('struct Ag {','struct Ag {').replace('virtual void lc(const Bd&, const Bd&, const In&, Pc&, Pc*)','virtual void lc(const Bd&, const Bd&, const Li&, Pc&, Pc*)').replace('typedef void (*Flc)(const Bd& a, const Bd& b, const In& i','typedef void (*Flc)(const Bd& a, const Bd& b, const Li& i').replace('struct In; struct Dp;','struct In; struct Li; struct Dp;')
HL=HL.replace('template <class T> struct Ar2','struct FL : Pc { HV ph; Pc& c; <FLC> virtual void ad(const Px& p); <PD3> }; template <class T> struct Ar2',1)
OL=dict(O,LB=['Iz'],LBZ=[''],FLC=['FL(Pc& o, const HV& p) : ph(p), c(o) {}','FL(Pc& o, const HV& p) : c(o) { ph = p; }'],PD3=['','virtual ~FL() {}'],
 I2=['Li i2; i2 = in;','Li i2(in);'],NG=['i2.path.v = vec_sub(ZR, in.path.v);','{ const V4 z = ZR; i2.path.v = vec_sub(z, in.path.v); }'],ZR=['(V4){0.0f, 0.0f, 0.0f, 0.0f}'],FO=['<I2> <NG> FL f(c, in.path);','FL f(c, in.path); <I2> <NG>','<I2> FL f(c, in.path); <NG>'],
 BR=['if (st) { FL g(*st, in.path); <CALL>(b, a, i2, f, &g); } else <CALL>(b, a, i2, f, 0);','if (!st) <CALL>(b, a, i2, f, 0); else { FL g(*st, in.path); <CALL>(b, a, i2, f, &g); }'])
OL['NG']=[x.replace('ZR','(V4){0.0f, 0.0f, 0.0f, 0.0f}') for x in OL['NG']]; del OL['ZR']
flc='static inline void flc(const Bd& a, const Bd& b, const Li& in, Pc& c, Pc* st) { '+BODY.replace('<CL>','in.d->glc(<TY>, tb)(n, b, in, c, st);')+' }'
MB1=PRE+'<MX> for (int i = <ARN> - 1; i >= 0; i--) { <PM> <SPP> sh.radius = ((const float*)&p)[3]; n.ss(&sh, i); <CL> }'
A2=dict(PM=['const HV& p = s->s[i];','const HV& p = ((const HV*)((const char*)s + 32))[i];','const HV& p = *(const HV*)((const char*)s + 32 + i * 16);'],MX=['<E0> <ND>','<ND> <E0>'],SPP=['tps(ms.tf.t, ms.tf, a.m->tf.t, p);'],E0=['Ar2<Kp>& ar = this->ar; Kp* e = &ar[0];','Kp* e = &ar[0];'],ARN=['ar.n'],CLL=['e->a->lc(n, b, in, c, st);'])
Z='(V4){0.0f, 0.0f, 0.0f, 0.0f}'
OL['NG']+=['ng(i2.path, in.path);','const HV& pq = in.path; i2.path.v = vec_sub(%s, pq.v);'%Z,'i2.path.ng(in.path);','i2.path.ng2(in.path);','i2.ip(in);']
OL['FO']=['<I2> <NG> FL f(c, in.path);','<I2> const HV& pp = in.path; { i2.path.v = vec_sub(%s, pp.v); } FL f(c, pp);'%Z,'FL f(c, in.path); <I2> <NG>']
HL=HL.replace('struct HV { V4 v; };','struct HV { V4 v; void ng(const HV& a) { v = vec_sub(%s, a.v); } void ng2(const HV& a) { const V4 z = %s; v = vec_sub(z, a.v); } }; static inline void ng(HV& o, const HV& a) { o.v = vec_sub(%s, a.v); }'%(Z,Z,Z)).replace('void* cf; };','void* cf; void ip(const Li& o) { path.ng(o.path); } };')
OL['FLC']+=['FL(Pc& o, const HV& p) : c(o) { ph.v = p.v; }']
G=dict(OL)
if w=='1':
  G=dict(OL,**A2); G['CALL']=['mlc']; G['SG']=['void glc(const Bd& a, const Bd& b, const Li& in, Pc& c, Pc* st); inline void mlc(const Bd& a, const Bd& b, const Li& in, Pc& c, Pc* st) { '+MB1.replace('<CL>','<CLL>')+' }']
  solve('00dc35d8','_ZN2Mg3glcERK2BdS2_RK2LiR2PcPS6_',HL+' void Mg::glc(const Bd& a, const Bd& b, const Li& in, Pc& c, Pc* st) { <FO> <BR> }',**G)
if w=='2':
  G['CALL']=['flc']
  solve('00dc30d8','_Z3glcRK2BdS1_RK2LiR2PcPS5_',HL+flc+' void glc(const Bd& a, const Bd& b, const Li& in, Pc& c, Pc* st) { <FO> <BR> }',**G)
