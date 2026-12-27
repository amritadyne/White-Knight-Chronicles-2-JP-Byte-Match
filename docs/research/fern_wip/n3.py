from hj import *
vt=['struct V3 { V4 q; const float& operator()(int i) const { return ((const float*)&q)[i]; } };','struct V3 { V4 q; float operator()(int i) const { return ((const float*)&q)[i]; } };','struct V3 { V4 q; const float& operator()(int i) const { return reinterpret_cast<const float*>(this)[i]; } };','struct V3 { union { V4 q; float f[4]; }; float operator()(int i) const { return f[i]; } };']
op=['struct Op { u8 type; void* ent; float v[3]; };','struct Op { u8 type; struct RB* ent; struct { float x[3]; void set(const V3& a) { x[0] = a(0); x[1] = a(1); x[2] = a(2); } } v; };','struct Op { u8 type; struct RB* ent; V3 v; };','struct OpB { u8 type; }; struct Op : OpB { struct RB* ent; float v[3]; Op() { type = 27; } };','struct Op { u8 type; struct RB* ent; float v[3]; float w; int pad[16]; };']
sv=['o.v[0] = v(0); o.v[1] = v(1); o.v[2] = v(2);','for (int i = 0; i < 3; i++) o.v[i] = v(i);','(struct F3&)o.v = (const struct F3&)v;','const float* p = &v(0); o.v[0] = p[0]; o.v[1] = p[1]; o.v[2] = p[2];','o.v.set(v);','__builtin_memcpy(o.v, &v, 12);']
wt=['W* w;','W* w; W* getWorld() const { return w; }']
L=[]
for a in vt:
  for b in op:
    for c in sv:
      for body in ('if (w && w->crit) { Op o; o.type = 27; o.ent = this; %s w->queue(o); } else { act(); mo()->v16(v); }','if (w && w->crit) { Op o; o.type = 27; o.ent = this; %s w->queue(o); return; } act(); m.v16(v);'):
        for sf in (0,1):
          L.append(HK+a+'\nstruct F3 { float a, b, c; };'+b+'''
struct W { u32 z[36]; int crit; void queue(const Op& o) __asm__("fn_00e05dc8"); };
struct Mo : hkReferencedObject { '''+' '.join('virtual void v%d(const V3&);'%i for i in range(17))+''' };
struct WO : hkReferencedObject { W* w; };
struct RB : '''+('WO { ' if sf else 'hkReferencedObject { W* w; ')+'''u32 z[53]; Mo m; void act() __asm__("fn_00df2d68"); Mo* mo() { return &m; } void g(const V3& v); };
void RB::g(const V3& v) { '''+body%c+' }\n// as ._ZN2RB1gERK2V3 0')
r,D=bat.score('00df6978',L,fl=FL); import collections; print(sorted(collections.Counter(r).items()))
sn=set()
for i in sorted(range(len(r)),key=lambda i:r[i]):
    if r[i] not in sn and len(sn)<3 and r[i]<900: sn.add(r[i]); print(r[i],L[i][-420:]); bat.show('00df6978',D[i],700)
