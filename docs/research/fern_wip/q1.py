import p9; from p9 import *
F.clear()
CA={'b':'*(bool*)this = false;','u':'*(u8*)this = 0;','w':'*(u8*)this = false;','i':'{ u8* q = (u8*)this; *q = 0; }','v':'*(volatile u8*)this = 0;','V':'*(volatile bool*)this = 0;'}
for c in CA:
  for q in ('spani','psani','pasni','pansi','panis','apnsi','paszz'):
    X['s']=CA[c]
    if q=='paszz': body='p = 0; a.z(); n = 0; int k = -1; %s id = k;'%CA[c]
    else: body=' '.join(X[z] for z in q)
    for g in (0,1,2):
      t=base.replace(m.group(1),'Nd() { %s a.rsv(6); }'%body)
      if g==1: t=t.replace('a.rsv(6);','if (a.cap <= 6) a.rs2(6);').replace('void z()','void rs2(u32 m) { T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; } void z()')
      if g==2: t=t.replace('if (cap > m) return;','if (m < cap) return;')
      F.setdefault('00b28360',[]).append((c+q+str(g),t))
if __name__=='__main__': main()
