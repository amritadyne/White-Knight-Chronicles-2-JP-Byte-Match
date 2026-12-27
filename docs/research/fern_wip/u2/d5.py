exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
import re
O=[]
dl=''.join('extern "C" %s fn_%s(%s);\n'%x for x in (('void','00a90180','Jq*'),('int','00a916ac','Jq*'),('void','00a91ba8','Jq*'),('void','00a91cf0','Jq*, int, int, u32, u32, int, int, u32, int')))
dl2=''.join(stub(*x) for x in (('void','stub_00a90180','Jq*'),('void','stub_00a916ac','Jq*'),('void','stub_00a91ba8','Jq*'),('void','stub_00a91cf0','Jq*, int, int, u32, u32, int, int, u32, int')))
JS=[('struct Jb { u64 ea; u16 sz; char z[38]; union { u64 u[10]; struct { u32 a, b; } w[10]; u32 a[20]; }; };','q->j[q->m_17024 + 5]',['.w[%d].b','.a[2*%d+1]','.u[%d]']),
('struct Jh { u64 ea; u16 sz; char z[38]; }; union Uw { u64 u[10]; struct { u32 a, b; } w[10]; u32 a[20]; }; struct Jb { Jh h; Uw v; };','q->j[q->m_17024 + 5]',['.v.w[%d].b','.v.a[2*%d+1]']),
('struct Sw { u32 a, b; }; struct Jb { u64 ea; u16 sz; char z[38]; Sw w[10]; };','q->j[q->m_17024 + 5]',['.w[%d].b']),
('union Jb { struct { u64 ea; u16 sz; }; struct { char z0[48]; union { u64 u[10]; struct { u32 a, b; } w[10]; }; }; };','q->j[q->m_17024 + 5]',['.w[%d].b']),
('union Jb { struct { u64 ea; u16 sz; }; struct { char z0[48]; struct { u32 a, b; } w[10]; }; u32 a[32]; };','q->j[q->m_17024 + 5]',['.w[%d].b','.a[2*%d+13]'])]
for hd,ex,ws in JS:
 for w in ws:
  for bs in ('J','P'):
   for cs in ('fn_','stub_'):
    for od in (0,1,2):
     for uty in ('u32','int'):
      e=ex if bs=='J' else '(*j)'
      a=['%s%s'%(e,w%k) for k in (4,5,6)]
      A='int ea = %s.ea; int sz = %s.sz; '%(e,e); B='%s a4 = %s, a5 = %s, a6 = %s; '%((uty,)+tuple(a)); C='int x = q->m_20240, y = q->m_20244; '
      s={0:A+B+C,1:C+A+B,2:A+C+B}[od]
      if bs=='P': s='const Jb* j = &%s; '%ex+s
      O.append((hd+' struct Jq { Jb j[133]; int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x0[96]; u32 b[256]; int m_20224, m_20228, m_20232, m_20236, m_20240, m_20244; } __attribute__((aligned(128)));\n'+(dl if cs=='fn_' else dl2),'if (q->m_20224 + q->m_20228 + n > 255) { '+s+'@00a90180(q); @00a916ac(q); @00a91ba8(q); @00a91cf0(q, ea, sz, a4, a5, x, y, a6, 0); } '.replace('@',cs)+'q->b[q->m_20224 + q->m_20228++] = (k << 16) | (n & 0xffff); for (int i = 0; i < n; i++) q->b[q->m_20224 + q->m_20228++] = s[i];'))
O=[(h.replace('struct Jb { u64 ea; u16 sz; char z[38]; union','struct __attribute__((aligned(128))) Jb { u64 ea; u16 sz; char z[38]; union') if 0 else re.sub(r'(struct|union) Jb \{','\\1 __attribute__((aligned(128))) Jb {',h),b) for h,b in O]
G('00a92270','Jq* q, int k, const u32* s, int n','P2JqiPKji',O,w=1300)
