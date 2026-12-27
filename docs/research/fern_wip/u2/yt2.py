src0=open(__import__('os').environ['S']+'/u2/yt1.py').read()
src0=src0.replace("h0=h0.replace('u32 pad;','')","").replace('u8 m_244; char y[71];','int m_244; char y[68];').replace('for (int i = 0; i < 8; i++) { p->m_576[i].m_0 = 0; p->m_576[i].m_4 = 0; } ','LOOP ').replace("'bool d","'u8 d").replace('bool d','u8 d').replace('PvS2_bS2_','PvS2_hS2_').replace('S2_bS2_S2_','S2_hS2_S2_')
pre,post=src0.split("O=[];Q=[]")
fin=post[post.index("A('00abf810'"):]
body=post[:post.index("A('00abf810'")]
exec(pre)
O0=[];Q0=[]
for lp in ('for (int i = 0; i < 8; i++) { Lc* q = &p->m_576[i]; q->m_4 = 0; q->m_0 = 0; }','{ Lc* q = p->m_576; int k = 7; do { q->m_4 = 0; q->m_0 = 0; q++; } while (k-- != 0); }','{ Lc* q = p->m_576; for (int k = 7; k != -1; k--) { ic(q); q++; } }','for (int i = 0; i < 8; i++) ic(&p->m_576[i]);'):
 O=[];Q=[]
 exec(body.replace("('fn','stub')","('fn',)").replace("h=h0+VI","h=h0+VI+'static inline void ic(Lc* q) { q->m_4 = 0; q->m_0 = 0; }\\n'"))
 O0+=[(a,b.replace('LOOP',lp)) for a,b in O]; Q0+=[(a,b.replace('LOOP',lp)) for a,b in Q]
O,Q=O0,Q0
exec(fin)
