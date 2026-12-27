exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
rg='struct Rg { u16 a0, b0, c0, a6, b6, c6; s16 v[32]; };\n'
lk='extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
RD=['((M) | ((H) | (L)))','(((M) | (H)) | (L))','(((L) | (M)) | (H))']
WR=['(((M) | (m)) | ((H) | (L)))','((((M) | (H)) | (L)) | (m))','(((M) | ((H) | (L))) | (m))','((m) | ((M) | ((H) | (L))))','(((L) | (M) | (H)) | (m))']
MA=[]
for r in RD:
 for w in WR:
  for ps in (0,1):
   L,M,H='((u16*)t)[k/2]','((u16*)t)[k/2+1] << 16','(u64)((u16*)t)[k/2+2] << 32'
   gm='#define GM(t,k) '+r.replace('M',M).replace('H',H).replace('L',L)
   if ps: l2,m2,h2='*q0','*q1 << 16','(u64)*q2 << 32'; pre='u16* p = (u16*)t; u16* q0 = p + k/2; u16* q1 = p + k/2 + 1; u16* q2 = p + k/2 + 2; '; po='*q0 = z; *q1 = z >> 16; *q2 = z >> 32;'
   else: l2,m2,h2='p[k/2]','p[k/2+1] << 16','(u64)p[k/2+2] << 32'; pre='u16* p = (u16*)t; '; po='p[k/2] = z; p[k/2+1] = z >> 16; p[k/2+2] = z >> 32;'
   MA.append(gm+'\n#define OM(t,k,m) { %ss64 z = %s; %s }\n'%(pre,w.replace('M',m2).replace('H',h2).replace('L',l2),po))
O=[]
for m in MA:
    O.append((rg+m+lk,'if ((u32)(n - 6) <= 31) { s16* q = (s16*)t + n; int b = ((s64)GM(t, 6) >> n) & 1; if (b && *q == x) return; fn_00a92520(); *q = x; OM(t, 6, (u64)1 << n); OM(t, 0, (u64)1 << n); fn_00a91634(); }'))
    O.append((rg+m+lk,'if ((u32)(n - 6) <= 31) { if (((s64)GM(t, 6) >> n) & 1 && ((s16*)t)[n] == x) return; fn_00a92520(); ((s16*)t)[n] = x; OM(t, 6, (u64)1 << n); OM(t, 0, (u64)1 << n); fn_00a91634(); }'))
A('00aa6e64','Rg* t, int n, int x','P2Rgii',O,'void',900)
O=[]
for m in MA:
    O.append((rg+m,'s64 k = GM(q, 6); if (k) { for (int i = 6; i < 38; i++) if ((k >> i) & 1) ((s16*)d)[i] = ((s16*)q)[i]; OM(d, 6, k); } s64 k2 = GM(q, 0); OM(d, 0, k2);'))
A('00aa7214','Rg* d, Rg* q','P2RgS0_',O,'void',900)
