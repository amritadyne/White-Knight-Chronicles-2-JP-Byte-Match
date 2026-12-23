import hz1; from hz1 import *
z=dict(F['00b16bcc'])['0bc']; F.clear()
z=z.replace('u32 z[4]; int c = 0;','u32 z[32]; u32 c = 0;').replace('const u32* z, int c)','const u32* z, u32 c)').replace('for (int i = 0; i < c; i++)','for (u32 i = 0; i < c; i++)')
RD='case %d: { u32 v; r->v16(&v, 4); %s = v; break; }'
ORD={'0':'u32 ty = 0, f4 = 0, kt = 0, vt = 0, f6 = 0;','1':'u32 ty = 0; u32 f4 = 0; u32 kt = 0; u32 vt = 0; u32 f6 = 0;'}
c27='case 27: '; c28='case 28: '
i=z.index('case 27: if'); j=z.index('case 28: if'); k=z.index('break; } } r->lv();',j)
a=z[i:j]; b=z[j:k]+'break; '
y=z[:i]+b+a.rstrip()+z[k+len('break;'):]
FE={'0':'if (vt < 3 || vt > 6) return 0;','1':'if (vt - 3 > 3) return 0;'}
SW2={'a':W2['a'],'b':'static inline u8* sw2(const u8* s, u32 n) { u8* d = (u8*)fn_00bc8b30(n); u32 m = n / 2; for (u32 i = 0; i < m; i++) { d[i * 2] = s[i * 2 + 1]; d[i * 2 + 1] = s[i * 2]; } return d; }\n','c':'static inline u8* sw2(const u8* s, u32 n) { u8* d = (u8*)fn_00bc8b30(n); u32 m = n / 2; for (u32 i = 0; i < m; i++) { const u8* a = s + i * 2; u8* b = d + i * 2; b[0] = a[1]; b[1] = a[0]; } return d; }\n'}
BQ2={'a':BQ,'b':'struct Bq { u8* p; Bq() { p = 0; } ~Bq() { if (p) fn_00bc8190(p); } };\n'}
for n,t in (('z',z),('y',y)):
  for s,sw in SW2.items():
    for g in range(3):
      u=t.replace(W2['a'],sw)
      if g==1: # swap whole into a function
        u=u.replace('Bq q; if (kt == 1) q.p = sw2(p, n);','Bq q; q.p = kt == 1 ? sw2(p, n) : 0;')
      if g==2: u=u.replace('fn_00b234b8(o->a32, q.p, n); }','const u8* w = q.p; fn_00b234b8(o->a32, w, n); }').replace('fn_00b234b8(o->a40, q.p, n); }','const u8* w = q.p; fn_00b234b8(o->a40, w, n); }')
      A_('00b16bcc',n+s+str(g),u)
if __name__=='__main__': main()
