import np3; from np3 import *
Z=[body(s) for l,s in F['00b752a0']]; z=Z[17]
i=z.index('typedef u8 Fl'); print(z[-700:])
F.clear()
j=z.index('r = efi(s, q->z + 384')
z0=z.replace('q->r.d, 256','q->r.d, 256')
LV=[]
for it in ('u32','int'):
 for d in ('u8* p = (u8*)q + 512 + i * 128;','u8 (*p)[128] = &q->slots[i];','u8* p = q->slots[i];','volatile u8* p = q->slots[i];','Fl* p = (Fl*)q->slots + i;','u8* p = (u8*)((u32)q + 512 + i * 128);','u8* p = (u8*)&((Fl*)q)[i + 4];','u8* p = ((Fl*)q)[i + 4].z;'):
  for c in ('r = efi(s, p, 0, 1); if (r) return r; r = efa(p); if (r) return r;','u64 k = (u32)p; r = fn_010592a8((u32)s, 0, k, 0, 1); if (r) return r; r = fn_01059348(k); if (r) return r;','r = fi(s, (void*)p); if (r) return r;'):
   LV.append('for (%s i = 0; i < 16; i++) { %s %s }'%(it,d,c.replace('efi(s, p','efi(s, (void*)p').replace('efa(p)','efa((void*)p)')))
MS=['fn_00bc80a0((u32)q, 0, 2688);','mz(q, 2688);']
X='struct Fl { u8 z[128]; };\nstatic inline void mz(void* p, u32 n) { fn_00bc80a0((u32)p, 0, n); }\nstatic inline int fi(Sp* s, void* p) { int r = efi(s, p, 0, 1); if (r) return r; return efa(p); }\n'
for lv in LV:
  C('00b752a0','P1QjjP2SptPKhjbjjj',(z[:i]+lv+' '+z[j:]).replace('int f(',X+'int f('))
if __name__=='__main__': print(len(F['00b752a0'])); par('00b752a0',F['00b752a0'],80)
