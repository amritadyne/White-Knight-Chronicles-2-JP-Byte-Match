exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
O=[]
dl=''.join('extern "C" %s fn_%s(%s);\n'%x for x in (('void','00a90180','Jq*'),('int','00a916ac','Jq*'),('void','00a91ba8','Jq*'),('void','00a91cf0','Jq*, int, int, u32, u32, int, int, u32, int')))
dl2=''.join(stub(*x) for x in (('void','stub_00a90180','Jq*'),('void','stub_00a916ac','Jq*'),('void','stub_00a91ba8','Jq*'),('void','stub_00a91cf0','Jq*, int, int, u32, u32, int, int, u32, int')))
JD='struct Sw { u32 a, b; }; struct Jb { u64 ea; u16 sz; char z[6]; char z1[32]; Sw w[10]; }; '
TL='int m_17024; int y; s64 cmd[258]; int m_19096, m_19100; char x0[96]; u32 b[256]; int m_20224, m_20228, m_20232, m_20236, m_20240, m_20244; } __attribute__((aligned(128)));\n'
for hd,e,w in ((JD+'struct Jq { union { Jb j[133]; struct { char h[48]; Sw w[2122]; }; }; ','q->j[q->m_17024 + 5]','q->w[(q->m_17024 + 5) * 16 + %d].b'),(JD+'struct Jq { union { Jb j[133]; struct { char h[48]; Sw w[2122]; }; }; ','q->j[q->m_17024 + 5]','q->w[q->m_17024 * 16 + 80 + %d].b'),
 (JD+'struct Jq { Jb j[133]; ','q->j[q->m_17024 + 5]','((Jb*)&((Sw*)&q->j[q->m_17024 + 5])[%d])->w[0].b'),
 (JD+'struct Jq { Jb j[133]; ','(*(Jb*)((char*)q + (q->m_17024 * 128 + 640)))','((Jb*)((char*)q + (q->m_17024 * 128 + 640 + %d * 8)))->w[0].b')):
   for cs in ('fn_','stub_'):
    for od in (0,1,2):
     for uty in ('u32','int'):
      a=[w%k for k in (4,5,6)]
      A='int ea = %s.ea; int sz = %s.sz; '%(e,e); B='%s a4 = %s, a5 = %s, a6 = %s; '%((uty,)+tuple(a)); C='int x = q->m_20240, y = q->m_20244; '
      s={0:A+B+C,1:C+A+B,2:A+C+B}[od]
      O.append((hd+TL+(dl if cs=='fn_' else dl2),'if (q->m_20224 + q->m_20228 + n > 255) { '+s+'@00a90180(q); @00a916ac(q); @00a91ba8(q); @00a91cf0(q, ea, sz, a4, a5, x, y, a6, 0); } '.replace('@',cs)+'q->b[q->m_20224 + q->m_20228++] = (k << 16) | (n & 0xffff); for (int i = 0; i < n; i++) q->b[q->m_20224 + q->m_20228++] = s[i];'))
G('00a92270','Jq* q, int k, const u32* s, int n','P2JqiPKji',O,w=1300)
t=open(S+'/gm/u2_00a9b854.cpp').read()
hh=t[t.index('struct Bt;'):t.index('struct Bt { Ls l;')]
O=[]
P0='g_01534c14_.'
for gd in (1,0):
 for i0 in ('in0','in1','in2'):
  for lp in ('for (int i = 0; i < 16; i++) fn_00a832f0(G.m_92[i]);','for (s16* q = G.m_92[0]; q != G.m_92[16]; q += 3) fn_00a832f0(q);'):
   for w in ('if (G.m_188 && (g_0141b690_[0] & 4)) fn_00aa5b28(" on wave exp\\n");','if (G.m_188) { if (g_0141b690_[0] & 4) fn_00aa5b28(" on wave exp\\n"); }'):
    for m3 in ('G.m_88 * 40','G.m_88 * (int)40'):
     for ns in (0,1):
      h=DL+hh+'struct Gp { int m_0; Hd m_4; Hd m_20; char* m_36; int m_40; Hd m_44; char* m_60; int m_64; Hd m_68; char* m_84; int m_88; s16 m_92[16][3]; int m_188; }; '+('Gp g_01534c14_ = {1};' if gd else 'extern "C" { extern Gp g_01534c14_; }')+'\nextern "C" { void fn_00a832f0(s16*); void fn_00aa5b28(const char*, ...); }\n'
      a='fn_00bc80a0(&G, 0, 192); fn_00aa5bb0((void*)c, "sgx-port-nslot", &G.m_40, 128); fn_00aa5bb0((void*)c, "sgx-port-nunit", &G.m_64, 192); fn_00aa5bb0((void*)c, "sgx-port-nfade", &G.m_88, 128); fn_00aa5bb0((void*)c, "sgx-onwave-exp", &G.m_188, 0); '+w+' '+lp
      s1='G.m_36 = fn_00aa6780(G.m_40 * 192, 1);'; b1='I(&G.m_4); I(&G.m_20); fn_00aa4abc(&G.m_20, G.m_36, G.m_40, 192);'
      s2='G.m_60 = fn_00aa6780(G.m_64 * 408, 1);'; b2='I(&G.m_44); fn_00aa4abc(&G.m_44, G.m_60, G.m_64, 408);'
      s3='G.m_84 = fn_00aa6780(%s, 1);'%m3; b3='I(&G.m_68); fn_00aa4abc(&G.m_68, G.m_84, G.m_88, 40); G.m_0 = 1; return 1;'
      cl='if (G.m_84) fn_00aa47f0(G.m_84); if (G.m_60) fn_00aa47f0(G.m_60); if (G.m_36) fn_00aa47f0(G.m_36); return 0;'
      if ns: b=a+' %s if (G.m_36) { %s %s if (G.m_60) { %s %s if (G.m_84) { %s } } } %s'%(s1,b1,s2,b2,s3,b3,cl)
      else: b=a+' %s if (!G.m_36) goto e; %s %s if (!G.m_60) goto e; %s %s if (!G.m_84) goto e; %s e: %s'%(s1,b1,s2,b2,s3,b3,cl)
      O.append((h,b.replace('G.',P0).replace('&G,','&g_01534c14_,').replace('I(',i0+'(')))
G('00a86cc8','int c','i',O,'int',w=1500)
