exec(open(__import__('os').environ['S']+'/u2/qa4.py').read().split("V=[]\nfor dn in")[0])
V=[]
T=['r = v; *k = c; e->m_8 = 0;','*k = c; r = v; e->m_8 = 0;','*k = c; e->m_8 = 0; r = v;']
D1=['u32 v = e->m_0; %s c = e->m_8;','%s c = e->m_8; u32 v = e->m_0;']
I=['static inline void rd(Es* e, u32* o, u8* k) { *o = e->m_0; *k = e->m_8; e->m_8 = 0; }\n','static inline void rd(Es* e, u32& o, u8& k) { o = e->m_0; k = e->m_8; e->m_8 = 0; }\n','static inline void rd(Es* e, u32& o, u8* k) { *k = e->m_8; o = e->m_0; e->m_8 = 0; }\n']
P0='u32 f(Fq* q, u32* z, u8* k, u32* ix) { fn_0105af08(&q->m_32, 0); %s if (n != q->m_28) { Es* e = &q->m_8[n]; *ix = n; *z = q->m_12; %s } fn_0105af28(&q->m_32); return r; }\n// as ._Z1fP2FqPjPhS1_ 00b33ab4\n'
n='*z = 0; u32 n = (q->m_24 + 1) % q->m_0;'
for ty in ('u8','int','u32','char'):
 for d in D1:
  for t in T: V.append(h+P0%('u32 r = 0; '+n,d%ty+' '+t))
for i in I:
  a='&' if 'u32* o' in i else ''; b='k' if 'u8* k' in i else '*k'
  V.append(h+i+P0%('u32 r = 0; '+n,'rd(e, %sr, %s);'%(a,b))); V.append(h+i+P0%('u32 r = 0; '+n,'u32 v; rd(e, %sv, %s); r = v;'%(a,b)))
# volatile members
hv=h.replace('struct Es { u32 m_0; int m_4; u8 m_8; };','struct Es { u32 m_0; int m_4; volatile u8 m_8; };')
hw=h.replace('struct Es { u32 m_0; int m_4; u8 m_8; };','struct Es { volatile u32 m_0; int m_4; volatile u8 m_8; };')
for hh in (hv,hw):
  for t in ('r = e->m_0; *k = e->m_8; e->m_8 = 0;','u32 v = e->m_0; *k = e->m_8; r = v; e->m_8 = 0;','u32 v = e->m_0; r = v; *k = e->m_8; e->m_8 = 0;'):
    V.append(hh+P0%('u32 r = 0; '+n,t))
r,D=bat.score('00b33ab4',V,fl=['-O2']); print(r)
go('00b33ab4',V)
print('----')
for k in (30,33,34,1): bat.show('00b33ab4',D[k],500)
V=[]
for rt,rd_ in (('void*','(void*)'),('u32','')):
 for hh in (h,hv,hw):
  for t in ('u32 v = e->m_0; asm_ r = %sv; *k = e->m_8; e->m_8 = 0;'%rd_,'r = %s*(volatile u32*)&e->m_0; *k = e->m_8; e->m_8 = 0;'%rd_,'r = %s*(volatile u32*)&e->m_0; *k = *(volatile u8*)&e->m_8; e->m_8 = 0;'%rd_,'u32 v = *(volatile u32*)&e->m_0; r = %sv; *k = e->m_8; e->m_8 = 0;'%rd_,'s64 v = e->m_0; r = %s(u32)v; *k = e->m_8; e->m_8 = 0;'%rd_,'u64 v = e->m_0; *k = e->m_8; r = %s(u32)v; e->m_8 = 0;'%rd_):
   for nn in (n,n.replace('*z = 0;','').strip()+' *z = 0;'):
    V.append(hh+re.sub(r'^u32 f',rt+' f',P0)%('%s r = 0; '%rt+nn,t.replace('asm_','')))
r,D=bat.score('00b33ab4',V,fl=['-O2']); print(r)
