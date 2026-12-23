import hz8; from hz8 import *
D=dict(F['00b16bcc']); F.clear()
CK='if (dm == 3) { if (vt < 3 || vt > 6) return 0; } else if (vt != dm) return 0;'
H={'0':('',CK),
'a':('static inline bool ck(u32 v, u32 d) { if (d == 3) { return v >= 3 && v <= 6; } return v == d; }\n','if (!ck(vt, dm)) return 0;'),
'b':('static inline bool ck(u32 v, u32 d) { switch (d) { case 3: return v >= 3 && v <= 6; } return v == d; }\n','if (!ck(vt, dm)) return 0;'),
'c':('static inline bool ck(u32 v, u32 d) { if (d == 3) { switch (v) { case 3: case 4: case 5: case 6: return true; } return false; } return v == d; }\n','if (!ck(vt, dm)) return 0;'),
'd':('','if (dm == 3) { switch (vt) { case 3: case 4: case 5: case 6: break; default: return 0; } } else { if (vt != dm) return 0; }'),
'e':('','if (dm != 3) { if (vt != dm) return 0; } else if (vt < 3 || vt > 6) return 0;'),
'f':('','if (!(dm == 3 && vt >= 3 && vt <= 6) && vt != dm) return 0;'),
'g':('','if (!(dm == 3 ? (vt >= 3 && vt <= 6) : vt == dm)) return 0;'),
'h':('','switch (dm) { case 3: if (vt < 3 || vt > 6) return 0; break; default: if (vt != dm) return 0; break; }'),
'i':('','if (dm == 3) { if (vt >= 3 && vt <= 6) break; return 0; } if (vt == dm) break; return 0;'),
}
R0={'0':lambda t:t,'1':lambda t:t.replace('u32 v; r->v16(&v, 4); vt = v; ','u32 v; r->v16(&v, 4); vt = v; ',1),
'2':lambda t:t.replace('Rd* r, u32 dm)','Rd* r, int dm)').replace('vt != dm','(int)vt != dm').replace('vt == dm','(int)vt == dm').replace('ck(vt','ck((int)vt')}
for b in ('0x0','0w0'):
 z=D[b]; assert CK in z
 for k,(h,c) in H.items():
  for r,g in R0.items():
   if r=='1': continue
   A_('00b16bcc',b+k+r,g(z.replace(CK,c)).replace('stub_K* f(',h+'stub_K* f('))
if __name__=='__main__': main()
