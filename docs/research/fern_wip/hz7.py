import hz6; from hz6 import *
D=dict(F['00b16bcc']); F.clear()
OLD='switch (ty) { case 1: z[0] = 4; z[1] = 4; z[2] = 4; z[3] = 4; c = 4; break; case 2: case 3: case 4: z[0] = 4; z[1] = 4; z[2] = 4; c = 3; break; } if (c) '
A1='z[0] = 4; z[1] = 4; z[2] = 4; z[3] = 4; c = 4; break; '; A3='z[0] = 4; z[1] = 4; z[2] = 4; c = 3; break; '
SWS={'0':OLD,'1':'switch (ty) { case 2: case 3: case 4: %scase 1: %s} if (c) '%(A3,A1),'2':'switch (ty) { case 2: case 3: case 4: %scase 1: %s} if (c != 0) '%(A3,A1),
'3':'switch (ty) { case 0: break; case 1: %scase 2: case 3: case 4: %s} if (c) '%(A1,A3),
'4':'switch (ty) { case 1: c = 4; for (int i = 0; i < 4; i++) z[i] = 4; break; case 2: case 3: case 4: c = 3; for (int i = 0; i < 3; i++) z[i] = 4; break; } if (c) ',
'5':'switch (ty) { case 1: z[c++] = 4; z[c++] = 4; z[c++] = 4; z[c++] = 4; break; case 2: case 3: case 4: z[c++] = 4; z[c++] = 4; z[c++] = 4; break; } if (c) ',
'6':'switch (ty) { case 1: z[c++] = 4; case 2: case 3: case 4: z[c++] = 4; z[c++] = 4; z[c++] = 4; break; } if (c) '}
QS={'0':lambda t:t,
'1':lambda t:t.replace('Bq q; switch (kt)','u8* q = 0; try { switch (kt)').replace('q.p','q'),
'2':lambda t:t.replace('case 27: ','case 27: ').replace('Bq q; ','Bq q(0); ')}
CV={'0':OD['1'],'x':'u32 ty = 0, f4 = 0, kt = 0, vt = 0, f6 = 0;','y':'u32 ty = 0, vt = 0, kt = 0, f4 = 0, f6 = 0;','w':'u32 ty = 0, f6 = 0, f4 = 0, kt = 0, vt = 0;','v':'u32 ty = 0, f6 = 0, kt = 0, vt = 0, f4 = 0;'}
for b in ('200u','230u','210u','200i','214u'):
 z=D[b]; assert OLD in z
 for s in SWS:
  for c in ('x','w'):
   for q in ('0','2'):
    if q=='2' and s!='0': continue
    A_('00b16bcc',b+s+c+q,QS[q](z.replace(OLD,SWS[s]).replace(OD['1'],CV[c])))
if __name__=='__main__': main()
