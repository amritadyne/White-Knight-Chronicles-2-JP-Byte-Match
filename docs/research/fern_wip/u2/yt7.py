from alt import *
F='g_0141c5d8_.m_8->v4(%s, p->m_392 | 0x10640100, 0, 0);'
s=src('00abec00'); L=[]
for a in ('void* r = 0; void* q = Q; if (q) { r = q; if (B) { E %s r = 0; } } return r;'%(F%'q'),'void* r = 0; void* q = Q; if (q) { r = q; if (B) { E %s r = 0; } } return r;'%(F%'r'),'void* q = Q; void* r = 0; if (q) { r = q; if (B) { E %s r = 0; } } return r;'%(F%'r'),'void* r = 0; void* q = Q; if (q) { if (!(B)) r = q; else { E %s } } return r;'%(F%'q')):
  for b in ('((1 << p->m_392) - 1) & (u32)q','(u32)q & ((1 << p->m_392) - 1)','(s32)q & ((1 << p->m_392) - 1)'):
    L.append('void* f(Da* p, void* o, u32 n) { if (o) %s '%(F%'o')+a.replace('Q','g_0141c5d8_.m_8->v0(n, p->m_392 | 0x10640100, 0, 0)').replace('(B)','(%s)'%b).replace('E ','fn_00adea8c("fios dearchiver: allocator did not return a buffer"); ')+' }')
run('00abec00',bodies('00abec00',L),500)
s=src('00abedc8'); L=[]
c='fn_00bc8580(o, e->m_400, 88);'
for n in ('int','u32'):
 for t in ('for (Nd* e = p->m_316; e; e = e->m_0) { if (e->m_396 != n) continue; if (fn_00bcdd80(e->m_140, s, n)) continue; if (o) C return 1; } return 0;','Nd* e = p->m_316; while (e) { if (e->m_396 == n && fn_00bcdd80(e->m_140, s, n) == 0) { if (o) C return 1; } e = e->m_0; } return 0;','int r = 0; for (Nd* e = p->m_316; e; e = e->m_0) if (e->m_396 == n && !fn_00bcdd80(e->m_140, s, n)) { if (o) C r = 1; break; } return r;','bool z = o != 0; for (Nd* e = p->m_316; e; e = e->m_0) if (e->m_396 == n && !fn_00bcdd80(e->m_140, s, n)) { if (z) C return 1; } return 0;','bool z = o == 0; for (Nd* e = p->m_316; e; e = e->m_0) if (e->m_396 == n && !fn_00bcdd80(e->m_140, s, n)) { if (!z) C return 1; } return 0;','Nd* e = p->m_316; if (e) { do { if (e->m_396 == n && !fn_00bcdd80(e->m_140, s, n)) { if (o) C return 1; } e = e->m_0; } while (e); } return 0;'):
  for v in ('Nd* e','Nd* volatile e'):
   if v!='Nd* e': continue
   L.append('int f(Da* p, const char* s, void* o) { %s n = fn_00bc8710(s); %s }'%(n,t.replace('C ',c+' ')))
V=bodies('00abedc8',L); V+=[v.replace('void* fn_00bc8580','void fn_00bc8580') for v in V]
run('00abedc8',V,700)
