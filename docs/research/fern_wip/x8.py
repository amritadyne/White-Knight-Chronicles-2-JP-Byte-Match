import x7; from x7 import *
F.clear()
V='o->f64 = v'
Q={'0':V,'1':'*(float*)((u32)o + 64) = v','2':'float& q = o->f64; q = v','3':'float* q = &o->f64; *q = v','4':'o->f48[4] = v','5':'o->f16[12] = v','6':'fn_cp(&o->f64, v)'}
K={'0':C,'3':'char** w = &o->b.p; if (!*w) o->b.asg0("");','v':'ld(o);','x':'{ Oo* w = o; if (!w->b.p) w->b.asg0(""); }','y':'if (!o->nb().p) o->nb().asg0("");'}
B1=B0.replace('void f(','static inline void ld(Oo* o) { %s }\nstatic inline void fn_cp(float* q, float v) { *q = v; }\nvoid f('%C).replace('float f64;','float f64; Bf& nb() { return b; }')
for k,v in K.items():
  for q,w in Q.items():
    A_('00b18790',k+q,B1.replace('@@',v).replace(V,w))
    if q in '01': A_('00b18790',k+q+'L',B1.replace('@@',v).replace(V,w).replace('u16 k, x, b; float v;','u16 k, x, b; float v; Oo* u = o;').replace(w,w.replace('o->','u->').replace(')o',')u')))
if __name__=='__main__': main()
