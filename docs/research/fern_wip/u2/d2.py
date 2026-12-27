exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
def J(w): return 'struct Jb { u64 ea; u16 sz; char z[38]; %s w[10]; }; struct Jq { Jb j[133]; int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x0[96]; u32 b[256]; int m_20224, m_20228, m_20232, m_20236, m_20240, m_20244; } __attribute__((aligned(128)));\n'%w
for w,wl in [('struct { u32 a, b; }','gw(q, q->m_17024, %d)'),('struct { u32 a, b; }','gx(q, %d)'),('struct { u32 a, b; }','gy(j, %d)'),('struct { u32 a, b; }','gz(q, q->m_17024 + 5, %d)'),('struct { u32 a, b; }','j->w[%d].b')]:
 for stt in (0,1):
  for et in ('int','u32'):
   for ps in (0,1,2):
    sa={0:'Jb* j = &q->j[q->m_17024 + 5]; int ea = j->ea; int sz = j->sz; u32 a4 = %s, a5 = %s, a6 = %s; int x = q->m_20240, y = q->m_20244; '%(wl%4,wl%5,wl%6),
        1:'int x = q->m_20240, y = q->m_20244; Jb* j = &q->j[q->m_17024 + 5]; u32 a4 = %s, a5 = %s, a6 = %s; int ea = j->ea; int sz = j->sz; '%(wl%4,wl%5,wl%6),
        2:'int ea = q->j[q->m_17024 + 5].ea; int sz = q->j[q->m_17024 + 5].sz; u32 a4 = %s, a5 = %s, a6 = %s; int x = q->m_20240; int y = q->m_20244; '%tuple((wl%k).replace('j->','q->j[q->m_17024 + 5].') for k in (4,5,6))}[ps]
    for n in ('p','i','d'):
     sfx='fn_' if not stt else 'stub_'
     dl=''.join((stub(r,'stub_'+a,g) if stt else 'extern "C" %s fn_%s(%s);\n'%(r,a,g)) for r,a,g in (('void','00a90180','Jq*'),('void','00a916ac','Jq*'),('void','00a91ba8','Jq*'),('void','00a91cf0','Jq*, %s, int, u32, u32, int, int, u32, int'%et)))
     lp={'p':'for (int i = 0; i < n; i++) q->b[q->m_20224 + q->m_20228++] = s[i];','i':'while (n-- > 0) q->b[q->m_20224 + q->m_20228++] = *s++;','d':'for (int i = 0; i < n; i++) add(q, s[i]);'}[n]
     hd={'p':'q->b[q->m_20224 + q->m_20228++] = (k << 16) | (n & 0xffff);','i':'q->b[q->m_20224 + q->m_20228++] = (k << 16) | (u16)n;','d':'add(q, (k << 16) | (n & 0xffff));'}[n]
     O.append((J(w)+dl+'static inline u32 gw(Jq* q, int n, int i) { return q->j[n + 5].w[i].b; } static inline u32 gx(Jq* q, int i) { return q->j[q->m_17024 + 5].w[i].b; } static inline u32 gy(Jb* q, int i) { return q->w[i].b; } static inline u32 gz(Jq* q, int n, int i) { return q->j[n].w[i].b; } static inline void add(Jq* q, u32 v) { q->b[q->m_20224 + q->m_20228] = v; q->m_20228++; }\n','if (q->m_20224 + q->m_20228 + n > 255) { '+sa+'@00a90180(q); @00a916ac(q); @00a91ba8(q); @00a91cf0(q, ea, sz, a4, a5, x, y, a6, 0); } '.replace('@',sfx)+hd+' '+lp))
G('00a92270','Jq* q, int k, const u32* s, int n','P2JqiPKji',O,w=1800)
