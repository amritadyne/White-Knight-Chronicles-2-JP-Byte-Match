from hj import *
H=HK+'''struct V3 { float x, y, z, w; };
struct W { u32 z[36]; int crit; void queue(const struct Op& o) __asm__("fn_00e05dc8"); };
struct Mo : hkReferencedObject { '''+' '.join('virtual void v%d(const V3&);'%i for i in range(17))+''' };
struct Op { u8 type; void* ent; float v[3]; };
struct RB : hkReferencedObject { W* w; u32 z[53]; Mo m; void act() __asm__("fn_00df2d68"); Mo* mo() { return &m; } void g(const V3& v); };
'''
OP=['Op o; o.type = 27; o.ent = this; o.v[0] = v.x; o.v[1] = v.y; o.v[2] = v.z; w->queue(o);','Op o; o.v[0] = v.x; o.v[1] = v.y; o.v[2] = v.z; o.type = 27; o.ent = this; w->queue(o);']
E_='act(); mo()->v16(v);'
B=['if (w) { if (w->crit) { @O return; } } @E','if (w == 0 || w->crit == 0) { @E } else { @O }','if (w == 0 || w->crit == 0) { @E return; } @O','bool c = false; if (w && w->crit) c = true; if (c) { @O return; } @E','bool c = w && w->crit; if (!c) { @E } else { @O }','if (w && w->crit) goto q; @E return; q: ; { @O }','int c = w ? w->crit : 0; if (c) { @O } else { @E }','int c = 0; if (w) c = w->crit; if (c != 0) { @O } else { @E }','if ((w ? w->crit : 0)) { @O } else { @E }','if (w && w->crit) { @O } else { @E }']
L=[b.replace('@O',o).replace('@E',E_) for b in B for o in OP]
bat.CUR[0]='fn_00df6978'
r,D=bat.score('00df6978',[H+'void RB::g(const V3& v) { '+x+' }\n// as ._ZN2RB1gERK2V3 0' for x in L],fl=FL)
print(r, bat.comp.err if max(r)>900 else '')
sn=set()
for i in sorted(range(len(r)),key=lambda i:r[i]):
    if r[i] not in sn and len(sn)<3: sn.add(r[i]); print(r[i],L[i][:90]); bat.show('00df6978',D[i],800)
