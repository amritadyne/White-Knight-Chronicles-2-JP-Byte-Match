import hz5; from hz5 import *
D=dict(F['00b16bcc']); F.clear()
z=D['axvtktf6f4'].replace('u32 ty = 0, vt = 0, kt = 0, f6 = 0, f4 = 0;','u32 ty = 0, f4 = 0, kt = 0, vt = 0, f6 = 0;')
i=z.index('static inline u8* swn('); j=z.index('\n',i)+1; old=z[i:j]
H='static inline u8* swn(%s, u32 n, const u32* z, %s c) { %s%s%s%s return r; }\n'
P=['const u8* s','const u8* p','const void* p']
SUM=['u32 t = 0; for (%s i = 0; i < c; i++) t += z[i]; ']
OUT=['u32 m = n / t; for (u32 j = 0; j < m; j++) ','for (u32 j = 0; j < n / t; j++) ','int m = n / t; for (int j = 0; j < m; j++) ','n /= t; for (u32 j = 0; j < n; j++) ','for (int m = n / t; m; m--) ']
IN=['{ for (%s i = 0; i < c; i++) { u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = s[l - 1 - k]; s += l; d += l; } }',
'{ for (%s i = 0; i < c; i++) { u32 l = z[i]; const u8* e = s + l; for (u32 k = 0; k < l; k++) d[k] = e[-1 - (int)k]; d += l; s = e; } }',
'{ for (%s i = 0; i < c; i++) { u32 l = z[i]; const u8* e = s + l; for (u32 k = 0; k < l; k++) d[k] = *--e; d += l; s += l; } }',
'{ for (%s i = 0; i < c; i++) { for (u32 k = 0; k < z[i]; k++) d[k] = s[z[i] - 1 - k]; s += z[i]; d += z[i]; } }',
'{ for (%s i = 0; i < c; i++) { const u8* e = s + z[i]; const u8* q = e; u8* w = d; for (u32 k = 0; k < z[i]; k++) *w++ = *--q; s = e; d += z[i]; } }']
AL='u8* r = (u8*)fn_00bc8b30(n); '
n=0
for a,p in enumerate(P):
 for b,o in enumerate(OUT):
  for c,q in enumerate(IN):
   for t in ('u32','int'):
    lo='' if a==0 else 'const u8* s = p; ' if a==1 else 'const u8* s = (const u8*)p; '
    ds='u8* d = r; '
    k='%d%d%d%s'%(a,b,c,t[0])
    A_('00b16bcc',k,z.replace(old,H%(p,t,AL,SUM[0]%t,lo+ds,o+q%t)))
if __name__=='__main__': main()
