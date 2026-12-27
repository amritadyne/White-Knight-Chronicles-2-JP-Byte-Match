t=open(__import__('os').environ['S']+'/u2/qb1.py').read()
t=t.replace("u32 d = mem + al(n * 12, 128);","u32 d = al(n * 12, 128) + mem;").replace("TL=[","TL=['TR(mem + tot >= d)'][:0]+[")
t=t.split("A('00b33d60'")[0].replace("HD=['","HD=['b->m_16 = %d; b->m_0 = n; b->m_12 = sz; b->m_8 = (Es*)mem; b->m_4 = mem;','")
t=t.replace("O=[];P=[];Q=[]","O=[];P=[];Q=[];SL=SL[1:]+[SL[2].replace('u32 d','u32 k = al(n * 12, 128); u32 d').replace('= al(n * 12, 128) + mem','= k + mem')]")
t=t.replace("""   Q.append((h+I,'b->m_20 = al(sz, 128) * n""","""   for qq in ('u32 t = n * al(sz, 128) + al(n * 12, 128); b->m_20 = t; u32 m = fn_00b2e4dc(al(t, 128), 128); in(b, m, sz, n, b->m_20);','u32 t = al(n * 12, 128) + n * al(sz, 128); b->m_20 = t; in(b, fn_00b2e4dc(al(t, 128), 128), sz, n, b->m_20);'): Q.append((h+I,qq))
   Q.append((h+I,'b->m_20 = al(sz, 128) * n""")
t+="""
A('00b33d60','Bq* b, u32 mem, u32 sz, u32 n, u32 tot','P2Bqjjjj',O,'void',600)
A('00b34024','Fq* q, u32 mem, u32 sz, u32 n, u32 tot','P2Fqjjjj',P,'void',600)
A('00b33dfc','Bq* b, u32 sz, u32 n','P2Bqjj',Q,'void',800)
A('00b33f08','Fq* b, u32 sz, u32 n','P2Fqjj',[(a,c+' stub_00b32aec(b, n);') for a,c in Q],'void',800)
"""
exec(t)
