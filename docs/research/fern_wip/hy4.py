import hy3; from hy3 import *
z1=dict(F['00b16bcc'])['i100u0']; F.clear()
B1='u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = s[l - 1 - k]; s += l; d += l;'; assert B1 in z1
C=['for (u32 k = 0; k < z[i]; k++) d[k] = s[z[i] - 1 - k]; s += z[i]; d += z[i];',
'const u32 l = z[i]; const u8* e = s; e += l; for (u32 k = 0; k < l; k++) d[k] = *(e - 1 - k); s += l; d += l;',
'u32 l = z[i]; const u8* e = s; e += l; const u8* g = e - 1; for (u32 k = 0; k < l; k++) d[k] = *g--; s = e; d += l;',
'u32 l = z[i]; const u8* e = s + l; for (u32 k = 0; k < l; k++) d[k] = *(e - 1 - k); s = e; d += l;',
'u32 l = z[i]; const u8* e = s + l; for (u32 k = 1; k <= l; k++) *d++ = *(e - k); s = e;',
'u32 l = z[i]; u32 h = l; for (u32 k = 0; k < l; k++) { h--; d[k] = s[h]; } s += l; d += l;',
'u32 l = z[i]; for (u32 k = l; k > 0; k--) d[l - k] = s[k - 1]; s += l; d += l;',
'u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = s[(l - 1) - k]; s = (const u8*)((u32)s + l); d += l;',
'rv(d, s, z[i]); s += z[i]; d += z[i];','u32 l = z[i]; rv(d, s, l); s += l; d += l;','s = rv2(d, s, z[i]); d += z[i];',
'rw(d, s, z[i]);']
RV=['static inline void rv(u8* d, const u8* s, u32 l) { for (u32 k = 0; k < l; k++) d[k] = s[l - 1 - k]; }\n',
'static inline void rv(u8* d, const u8* s, u32 l) { const u8* e = s + l - 1; for (u32 k = 0; k < l; k++) *d++ = *e--; }\n',
'static inline void rv(void* a, const void* b, u32 l) { u8* d = (u8*)a; const u8* s = (const u8*)b; for (u32 k = 0; k < l; k++) d[k] = s[l - 1 - k]; }\n']
R2='static inline const u8* rv2(u8* d, const u8* s, u32 l) { for (u32 k = 0; k < l; k++) d[k] = s[l - 1 - k]; return s + l; }\nstatic inline void rw(u8*& d, const u8*& s, u32 l) { for (u32 k = 0; k < l; k++) d[k] = s[l - 1 - k]; s += l; d += l; }\n'
for c,x in enumerate(C):
  for r,v in enumerate(RV):
    if r and 'rv(' not in x: continue
    for q in range(5):
      t=z1.replace(B1,x).replace('static inline u8* swn(',v+R2+'static inline u8* swn(')
      if q==1: t=t.replace('const u8* s = (const u8*)p; u8* d = r;','u8* d = r; const u8* s = (const u8*)p;')
      if q==2: t=t.replace('const u8*','u8*').replace('= (u8*)p','= (u8*)p').replace('sw2(const','sw2(const')
      if q==3: t=t.replace('u32 l =','int l =')
      if q==4: t=t.replace('const u32* z, int c)','u32* z, int c)').replace('const u8* s = (const u8*)p;','const char* s = (const char*)p;')
      A_('00b16bcc','%x%d%d'%(c,r,q),t)
if __name__=='__main__': main()
