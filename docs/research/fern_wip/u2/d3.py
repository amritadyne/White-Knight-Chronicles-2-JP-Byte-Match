exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=open(S+'/u2/c7.py').read(); t5=open(S+'/u2/c5.py').read(); exec(t5[t5.index("HP='"):t5.index("for kt,mg")])
P2='extern "C" { int fn_00a83444(u16*, int); void fn_00a8e368(int, int, int, int); }\n'
O=[]
for mk in ('s64 m = g(k[0], k[1], k[2]); ','u16* k = (u16*)k_; s64 m = g(k[0], k[1], k[2]); ','s64 m = g(k_[0], k_[1], k_[2]); u16* k = k_; ','s64 m = g(k_[0], k_[1], k_[2]); u16* k = (u16*)(u32)k_; '):
 for l1 in ('int h = ch[j]; if (h >= 0) { int x = fn_00a83444(k, 24); int y = fn_00a83444(k, 25); fn_00a8e368(h, 14, x, y); }','int h = ch[j]; if (h >= 0) { int x = fn_00a83444(k, 24); fn_00a8e368(h, 14, x, fn_00a83444(k, 25)); }'):
  for ps in ('int o = 0, w = 0; if (c && c[i] > 0) { o = c[i]; w = e[i]; } else if (d[i] > 0) { o = d[i]; w = f_[i]; } p[0] = o; p[1] = w;','if (c && c[i] > 0) { p[0] = c[i]; p[1] = e[i]; } else if (d[i] > 0) { p[0] = d[i]; p[1] = f_[i]; } else { p[0] = 0; p[1] = 0; }','if (c && c[i] > 0) { p[0] = c[i]; p[1] = e[i]; } else { if (d[i] <= 0) { p[0] = 0; p[1] = 0; } else { p[0] = d[i]; p[1] = f_[i]; } }'):
   for q in ('int p[5];','struct { int a, b, c, d, e; } p_; int* p = &p_.a;'):
    for order in ('p[2] = fn_00a83444(k, i + 26); p[3] = fn_00a83444(k, i + 30); p[4] = fn_00a83444(k, i + 34);',):
     for ms in ('(((s64)1 << (i + 26)) | ((s64)1 << (i + 30)) | ((s64)1 << (i + 34)))',):
      for t1 in ('m & 0x3000000','(m >> 24) & 3'):
       for out in (0,1):
        O.append((HP+P2,mk+(q if out else '')+' if ('+t1+') { for (int j = 0; j < n; j++) { '+l1+' } } for (int i = 0; i < 4; i++) { if (m & '+ms+') { '+('' if out else q)+' '+ps+' '+order+' for (int j = 0; j < n; j++) if (ch[j] >= 0) fn_00a8e368(ch[j], i + 15, (int)p, 0); } }'))
O1=[o for o in O if 'k_' not in o[1]]; O2=[o for o in O if 'k_' in o[1]]
for L,kn in ((O1,'k'),(O2,'k_')): G('00a83ae4','const s16* ch, int n, const s8* d, const s8* c, const s8* f_, const s8* e, u16* %s'%kn,'PKsiPKaS2_S2_S2_Pt',L,w=2000)
