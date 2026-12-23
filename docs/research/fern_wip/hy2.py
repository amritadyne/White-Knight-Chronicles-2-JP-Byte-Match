import hy1; from hy1 import *
z=dict(F['00b16bcc'])['30u0ui']; F.clear()
i=z.index('static inline u8* swn('); j=z.index('\n',i)+1; old=z[i:j]
B='for (u32 i = 0; i < c; i++) { u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = s[l - 1 - k]; s += l; d += l; }'; assert B in old
BS=['u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = s[l - 1 - k]; s += l; d += l;',
'u32 l = z[i]; const u8* e = s + l; for (u32 k = 0; k < l; k++) d[k] = e[-(int)k - 1]; s = e; d += l;',
'u32 l = z[i]; const u8* e = s + l; const u8* q = e; for (u32 k = 0; k < l; k++) d[k] = *--q; s = e; d += l;',
'u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = *(s + (l - 1 - k)); s = s + l; d = d + l;',
'u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = s[l - k - 1]; s += l; d += l;',
'u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = *(s + l - 1 - k); s += l; d += l;',
'u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = *(s + l - k - 1); s += l; d += l;',
'for (u32 k = 0; k < z[i]; k++) d[k] = s[z[i] - 1 - k]; s += z[i]; d += z[i];',
'for (u32 k = 0; k < z[i]; k++) d[k] = s[z[i] - k - 1]; d += z[i]; s += z[i];',
'u32 l = z[i]; for (u32 k = 0; k < l; k++) *(d + k) = *(s + (l - 1) - k); d += l; s += l;',
'u32 l = z[i]; const u8* e = s + l - 1; for (u32 k = 0; k < l; k++) d[k] = e[-(int)k]; s += l; d += l;',
'u32 l = z[i]; const u8* e = s + l - 1; for (u32 k = 0; k < l; k++) d[k] = *e--; s += l; d += l;',
'u32 l = z[i]; u32 h = l - 1; for (u32 k = 0; k < l; k++) d[k] = s[h - k]; s += l; d += l;',
'u32 l = z[i]; u32 h = l; for (u32 k = 0; k < l; k++) d[k] = s[--h]; s += l; d += l;',
'u32 l = z[i]; u32 h = l - 1; for (u32 k = 0; k < l; k++, h--) d[k] = s[h]; s += l; d += l;',
]
HD=['for (u32 i = 0; i < c; i++)','for (u32 i = 0; i != c; i++)','for (int i = 0; i != (int)c; i++)','for (int i = 0; i < c; i++)']
for a,x in enumerate(BS):
  for b,h in enumerate(HD):
    A_('00b16bcc','%x%d'%(a,b),z.replace(B,h+' { '+x+' }'))
if __name__=='__main__': main()
