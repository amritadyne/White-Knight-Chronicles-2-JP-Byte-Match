exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
dl=''.join('extern "C" %s fn_%s(%s);\n'%x for x in (('void','00a90180','Jq*'),('int','00a916ac','Jq*'),('void','00a91ba8','Jq*'),('void','00a91cf0','Jq*, int, int, u32, u32, int, int, u32, int')))
dl2=''.join(stub(*x) for x in (('void','stub_00a90180','Jq*'),('void','stub_00a916ac','Jq*'),('void','stub_00a91ba8','Jq*'),('void','stub_00a91cf0','Jq*, int, int, u32, u32, int, int, u32, int')))
JD='struct Sw { u32 a, b; }; struct Ov { char z[52]; u32 b; }; struct Jb { u64 ea; u16 sz; char z[6]; char z1[32]; Sw w[10]; }; '
TL='int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x0[96]; u32 b[256]; int m_20224, m_20228, m_20232, m_20236, m_20240, m_20244; } __attribute__((aligned(128)));\n'
for hd,e,w in ((JD+'struct Jq { Jb j[133]; ','q->j[q->m_17024 + 5]','ov(&q->j[q->m_17024 + 5], %d)'),(JD+'struct Jq { union { Jb j[133]; struct { char h[48]; Sw w[2122]; }; }; ','q->j[q->m_17024 + 5]','q->w[(q->m_17024 + 5) * 16 + %d].b'),(JD+'struct Jq { union { Jb j[133]; struct { char h[48]; Sw w[2122]; }; }; ','q->j[q->m_17024 + 5]','q->w[q->m_17024 * 16 + 80 + %d].b'),
 (JD+'struct Jq { Jb j[133]; ','q->j[q->m_17024 + 5]','((Ov*)&((Sw*)&q->j[q->m_17024 + 5])[%d])->b'),
 (JD+'struct Jq { Jb j[133]; ','(*(Jb*)((char*)q + (q->m_17024 * 128 + 640)))','((Ov*)((char*)q + (q->m_17024 * 128 + 640 + %d * 8)))->b')):
   for cs in ('fn_','stub_'):
    for od in (0,1,2):
     for uty in ('u32','int'):
      a=[w%k for k in (4,5,6)]
      A='int ea = %s.ea; int sz = %s.sz; '%(e,e); B='%s a4 = %s, a5 = %s, a6 = %s; '%((uty,)+tuple(a)); C='int x = q->m_20240, y = q->m_20244; '
      s={0:A+B+C,1:C+A+B,2:A+C+B}[od]
      O.append((hd+TL+'static inline u32 ov(Jb* j, int i) { return ((Ov*)((char*)j + i * 8))->b; }\n'+(dl if cs=='fn_' else dl2),'if (q->m_20224 + q->m_20228 + n > 255) { '+s+'@00a90180(q); @00a916ac(q); @00a91ba8(q); @00a91cf0(q, ea, sz, a4, a5, x, y, a6, 0); } '.replace('@',cs)+'q->b[q->m_20224 + q->m_20228++] = (k << 16) | (n & 0xffff); for (int i = 0; i < n; i++) q->b[q->m_20224 + q->m_20228++] = s[i];'))
G('00a92270','Jq* q, int k, const u32* s, int n','P2JqiPKji',O,w=1300)
