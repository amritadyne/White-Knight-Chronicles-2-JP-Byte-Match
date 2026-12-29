exec(open('/tmp/claude-0/xt14.py').read().split("best([('swap'")[0])
a='b = 0; X* x = fn_003f4904(k, q->k28);'; assert a in s
L=[('comma',s.replace(a,'X* x = fn_003f4904(k, (b = 0, q->k28));')),('extern',s.replace(a,'X* x = fn_003f4904((b = 0, k), q->k28);')),('int',s.replace('u8 b; if','u32 b; if').replace('fn_0013e294(E2*, u8*)','fn_0013e294(E2*, u32*)')),('idlast',s.replace('u32 id = e->k4; '+a,a+' u32 id = e->k4;')),('q',s.replace('E2* q = &e->q; u32 id = e->k4; '+a,'u32 id = e->k4; b = 0; X* x = fn_003f4904(k, e->q.k28); E2* q = &e->q;'))]
for t in ('void*','u32','E2* const'): L.append((t,s.replace('fn_0013e294(E2*,','fn_0013e294(%s,'%t).replace('fn_0013e294(q,','fn_0013e294((%s)q,'%t)))
L.append(('memb',s.replace(a,'q->rs(&b); X* x = fn_003f4904(k, q->k28);').replace('struct E2 { char p[28]; int k28; };','struct E2 { char p[28]; int k28; void rs(u8* b) { *b = 0; } };')))
best(L); open('build/heron/uk/0010f794.cpp','w').write(s)
