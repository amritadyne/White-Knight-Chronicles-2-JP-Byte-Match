exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
O=[]
e1=EE('sgxsnd.c',1996,'out of filter index (%d)','i'); e2=EE('sgxsnd.c',2039,'unknown fileter mode (%d)\\n','m')
h=DL+'struct Sn { char z[60]; char m_60[508]; s8 m_568[4]; }; extern "C" Sn* fn_00a9c84c(int, const char*);\n'+stub('void','stub_00aa6dcc','void*, int')
A='Sn* s = fn_00a9c84c(id, "SetFilterMode"); if (!s) return; '
for i1 in ('switch (i) { case 0: case 1: case 2: case 3: break; default: %s return; }'%e1,'if ((u32)i > 3) { %s return; }'%e1,'if (i < 0 || i > 3) { %s return; }'%e1):
 for tl in ('switch (m) { case 0: case 1: case 2: case 3: case 4: break; default: %s return; } s->m_568[i] = m; stub_00aa6dcc(s->m_60, i + 26);'%e2,'switch (m) { case 0: case 1: case 2: case 3: case 4: s->m_568[i] = m; stub_00aa6dcc(s->m_60, i + 26); break; default: %s return; }'%e2,'switch (m) { default: %s return; case 0: case 1: case 2: case 3: case 4: s->m_568[i] = m; stub_00aa6dcc(s->m_60, i + 26); }'%e2):
  O.append((h,A+i1+' '+tl)); O.append((h,A+i1+' '+tl.replace('s->m_60, i + 26','&s->m_60, 26 + i').replace('&s','s')))
  O.append((h,A+'s8* q = &s->m_568[i]; '.replace('&s->m_568[i]','0') + i1+' '+tl))
  O.append((h.replace('char m_60[508]; s8 m_568[4];','struct Pm { char z[500]; int k; s8 a[4]; s8 b[4]; } m_60;'),A+i1+' '+tl.replace('s->m_568[i]','s->m_60.b[i]').replace('s->m_60, i','&s->m_60, i')))
  O.append((h.replace('char m_60[508]; s8 m_568[4];','struct Pm { char z[500]; int k; s8 a[4]; s8 b[4]; } m_60;'),A+i1+' '+tl.replace('s->m_568[i]','s->m_60.a[i + 4]').replace('s->m_60, i','&s->m_60, i')))
G('00a9f080','int id, int i, int m','iii',O)
