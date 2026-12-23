import x5; from x5 import *
z=dict(F['00b18790'])['a5']; F.clear()
C='if (o->nm() == 0) o->chk("");'; assert C in z
SET='void asg0(const char* s) { if (s) { u32 m = strlen(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { strcpy(q, s); set(q, m); } } } '
z=z.replace('extern "C" { u32 strlen(const char*) throw(); char* strcpy(char*, const char*) throw(); }\n','').replace(CS,SET+CS)
z=z.replace('#include "wkc2.h"\n','#include "wkc2.h"\nextern "C" { u32 strlen(const char*) throw(); char* strcpy(char*, const char*) throw(); }\n',1)
K={'0':C,'1':'if (o->b.p == 0) o->b.asg0("");','2':'if (o->b.cs() == 0) o->b.asg0("");','3':'if (o->b.cs() == 0) o->chk("");','4':'if (o->b.p == 0) o->chk("");','5':'if (o->nm() == 0) o->b.asg0("");','6':'const char* s = o->b.p; if (s == 0) o->b.asg0("");','7':'if (o->nm() == 0) o->b.asg("");','8':'if (!o->b.p) o->b.asg("");','9':'if (((Bf*)((u32)o + 8))->p == 0) o->b.asg0("");'}
W1={'':lambda t:t,'s':lambda t:t.replace('o->f64 = v','o->s64(v)').replace('float f64;','float f64; void s64(float v) { f64 = v; }'),'g':lambda t:t.replace('o->b.asg(r->v19(b))','o->asn(r->v19(b))').replace('float f64;','float f64; void asn(const char* s) { b.asg(s); }'),'h':lambda t:t.replace('o->f16[i] = f','o->a(i) = f').replace('o->f48[i] = f','o->c(i) = f').replace('o->f32[i] = f','o->b2(i) = f').replace('float f64;','float f64; float& a(u32 i) { return f16[i]; } float& b2(u32 i) { return f32[i]; } float& c(u32 i) { return f48[i]; }')}
for k,v in K.items():
  for w,fn in W1.items(): A_('00b18790',k+w,fn(z.replace(C,v)))
if __name__=='__main__': main()
