from hj import *
B='''struct V3 { V4 q; @{fr} operator()(int i) const { return ((const float*)&q)[i]; } @{fr2} };
struct P3 { @{pd} float& operator()(int i) { return ((float*)this)[i]; } @{ps} };
struct OB { u8 type; @{ob} }; struct RB; struct Op : OB { @{et} ent; @{vt} v; @{oc} };
struct W { u32 z[36]; int crit; void queue(@{qa} o) __asm__("fn_00e05dc8"); };
struct Mo : hkReferencedObject { '''+' '.join('virtual void v%d(const V3&);'%i for i in range(17))+''' };
struct RB : hkReferencedObject { W* w; u32 z[53]; Mo m; void act() __asm__("fn_00df2d68"); Mo* mo() { return &m; } void g(const V3& v); };
static inline void cp(float* d, const V3& v) { @{cp} }
static inline P3 mk(const V3& v) { P3 t; t.x = v(0); t.y = v(1); t.z = v(2); return t; } static inline P3 mk3(float a, float b, float c) { P3 t; t.x = a; t.y = b; t.z = c; return t; }
static inline void s3(P3& d, float a, float b, float c) { @{s3} } static inline void s4(float* d, float a, float b, float c) { d[0] = a; d[1] = b; d[2] = c; }
static inline void s5(Op* o, const V3& v) { o->v = mk(v); }
static inline Op mo2(RB* t, const P3& p) { Op o; o.type = 27; o.ent = t; o.v = p; return o; }
static inline void cp2(P3& d, const V3& v) { d(0) = v(0); d(1) = v(1); d(2) = v(2); }
void RB::g(const V3& v) { if (w && w->crit) { @{A} } else { act(); mo()->v16(v); } }'''
o=dict(s3=['d.x = a; d.y = b; d.z = c;','d(0) = a; d(1) = b; d(2) = c;'],fr=['float','const float&'],fr2=['','void st(float* p) const { p[0] = (*this)(0); p[1] = (*this)(1); p[2] = (*this)(2); }','void st(float* p) const { for (int i = 0; i < 3; i++) p[i] = (*this)(i); }'],
 pd=['float x, y, z;'],ps=['','void operator=(const V3& v) { @{b3} }','P3& operator=(const V3& v) { @{b3} return *this; }','P3() {} P3(const V3& v) { @{b3} }','void set(const V3& v) { @{b3} }'],b3=['(*this)(0) = v(0); (*this)(1) = v(1); (*this)(2) = v(2);','float* d = (float*)this; d[0] = v(0); d[1] = v(1); d[2] = v(2);','for (int i = 0; i < 3; i++) (*this)(i) = v(i);','v.st((float*)this);','cp((float*)this, v);'],
 ob=['','OB(u8 t) : type(t) {}','OB() {}'],et=['RB*','void*'],vt=['P3','float'],oc=['','Op() : OB(27) {}','Op(RB* e, const V3& a) : OB(27), ent(e), v(a) {}','Op(RB* e, const V3& a) : ent(e), v(a) { type = 27; }','Op(RB* e, const V3& a) : OB(27), ent(e) { v = a; }','Op() {}'],qa=['const Op&','const OB&'],
 cp=['d[0] = v(0); d[1] = v(1); d[2] = v(2);','for (int i = 0; i < 3; i++) d[i] = v(i);','int i = 0; do { d[i] = v(i); i++; } while (i < 3);','for (int i = 2; i >= 0; i--) d[i] = v(i);'],
 A=['P3 t; t(0) = v(0); t(1) = v(1); t(2) = v(2); Op o; @{ini} o.v = t; w->queue(o);','P3 t; t.x = v(0); t.y = v(1); t.z = v(2); Op o; @{ini} o.v = t; w->queue(o);','Op o; @{ini} P3 t; t.x = v(0); t.y = v(1); t.z = v(2); o.v = t; w->queue(o);','P3 t = {v(0), v(1), v(2)}; Op o; @{ini} o.v = t; w->queue(o);','P3 t = {v(0), v(1), v(2)}; Op o = {@{t0}, this, t}; w->queue(o);','Op o = {27, this, {v(0), v(1), v(2)}}; w->queue(o);','Op t = {27, this, {v(0), v(1), v(2)}}; Op o = t; w->queue(o);','Op o; @{ini} float x = v(0), y = v(1), z = v(2); o.v.x = x; o.v.y = y; o.v.z = z; w->queue(o);','Op o; @{ini} o.v = mk(v); w->queue(o);','Op o; @{ini} o.v = mk3(v(0), v(1), v(2)); w->queue(o);','Op o = mo2(this, mk(v)); w->queue(o);','Op o; @{ini} s3(o.v, v(0), v(1), v(2)); w->queue(o);','Op o; @{ini} s4((float*)&o.v, v(0), v(1), v(2)); w->queue(o);','Op o; @{ini} s5(&o, v); w->queue(o);'],t0=['27'],
 ini=['o.type = 27; o.ent = this;','o.ent = this;'])
go('00df6978','._ZN2RB1gERK2V3',B,{k:(v if k not in('ps','oc','ob') else v[:1]) for k,v in o.items()},float(sys.argv[1]))
