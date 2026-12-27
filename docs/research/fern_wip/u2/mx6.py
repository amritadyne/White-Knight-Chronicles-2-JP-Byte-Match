from mx3 import *
from mx4 import U
F1='u8 f1 = *p; if (f1 & 0x80) { e3 = 1; f1 &= 0x7f; } if (f1 == 0) return 2;'
P3='if (fl & 32) { int e3 = 0; '+F1+' x = 0; const u8* q = p + 1; if (e3) { fn_00a401d8(q, &x); q += 2; } u32 m = f1; memcpy(id, q, m); TAIL if (o->m_92) { u32 h = o->m_0; o->m_92(o->m_68, 0, 0, id, m, x, d, K, 11); if (!fn_00a49414(h)) return 52003; } } return 0; }'
T=['const u8* s = q + m; fn_00a401d8(s, &cnt); q = s + 2; LOOP(q)','const u8* s = q + m; fn_00a401d8(s, &cnt); const u8* t = s + 2; LOOP(t)','const u8* s = q + m; fn_00a401d8(s, &cnt); s += 2; LOOP(s)','q += m; fn_00a401d8(q, &cnt); const u8* t = q + 2; LOOP(t)','p = q + m; fn_00a401d8(p, &cnt); p += 2; LOOP(p)','fn_00a401d8(q + m, &cnt); q = q + m + 2; LOOP(q)','fn_00a401d8(q + m, &cnt); const u8* t = q + m + 2; LOOP(t)']
LP=['u16 k = 0; for (u32 i = 0; i < cnt; i++) { fn_00a401d8(Q, &d[i]); Q += 2; k = cnt; }','for (u32 i = 0; i < cnt; i++) { fn_00a401d8(Q, &d[i]); Q += 2; }','u32 k = 0; for (u32 i = 0; i < cnt; i++) { fn_00a401d8(Q, &d[i]); Q += 2; k = cnt; }','u32 k = cnt; for (u32 i = 0; i < k; i++) { fn_00a401d8(Q, &d[i]); Q += 2; k = cnt; }','for (u32 i = 0; i < cnt; i++) fn_00a401d8(Q + i * 2, &d[i]); ','if (cnt) { u32 i = 0; do { fn_00a401d8(Q, &d[i]); Q += 2; } while (++i < cnt); }','u16 k = cnt; for (u32 i = 0; i < k; i++) { fn_00a401d8(Q, &d[i]); Q += 2; k = cnt; }']
V=[];N=[]
for t in range(len(T)):
 for l in range(len(LP)):
  for a in ((0,0),(1,1),(1,0)):
   lv=re.search(r'LOOP\((\w)\)',T[t])
   tl=T[t].replace(lv[0],LP[l].replace('Q',lv[1]))
   V.append(U(HD+A1L[a[0]]+A2L[a[1]]+P3.replace('TAIL',tl).replace('K,','k,' if ' k = ' in LP[l] else 'cnt,'))); N.append((t,l,a))
if __name__=='__main__':
    r,D=bat.score('00a499a8',V,n=12)
    if min(r)==999: bat.score('00a499a8',V[:1],n=1); print(bat.comp.err)
    o=sorted(range(len(r)),key=lambda i:r[i]); print('\n'.join(str((r[i],)+N[i]) for i in o[:12])); bat.show('00a499a8',D[o[0]],2600); open(S+'/u2/last_00a499a8.cpp','w').write(V[o[0]])
