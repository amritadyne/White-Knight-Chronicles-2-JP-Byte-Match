import re,itertools,os; from ng5 import *
from par import par
F.clear()
z='#include "wkc2.h"\nextern "C" { void* fn_00bc8580(void*, const void*, unsigned long); void* fn_00bc80a0(void*, int, unsigned long); int fn_00b85270(int, int, u8*, u8*); }\n'
D='int nx = (w - 1) / 128 + 1; int ny = (h - 1) / 64 + 1; '
SZ=['int tw = 128, bw = 256; if (nx == 1) { tw = w; bw = w * 2; } int th = 64, bh = 32; if (ny == 1) { th = h; bh = h / 2; } ',
 'int tw, bw, th, bh; if (nx == 1) { tw = w; bw = w * 2; } else { tw = 128; bw = 256; } if (ny == 1) { th = h; bh = h / 2; } else { th = 64; bh = 32; } ',
 'int tw = nx == 1 ? w : 128; int bw = nx == 1 ? w * 2 : 256; int th = ny == 1 ? h : 64; int bh = ny == 1 ? h / 2 : 32; ']
MS=['fn_00bc80a0(a, 0, 8192); fn_00bc80a0(b, 0, 8192); ']
IX=[('&s[y * 64 * tw * nx + x * tw + i * tw * nx]','&s[y * bh * bw * nx + x * bw + i * bw * nx]','&o[y * 64 * tw * nx + x * tw + i * tw * nx]'),
 ('s + (y * 64 + i) * (tw * nx) + x * tw','s + (y * bh + i) * (bw * nx) + x * bw','o + (y * 64 + i) * (tw * nx) + x * tw'),
 ('s + tw * nx * 64 * y + tw * x + tw * nx * i','s + bw * (nx * bh) * y + bw * x + bw * nx * i','o + tw * nx * 64 * y + tw * x + tw * nx * i')]
LC=[0,1]
for sz,ix,lc,ds,dc in itertools.product(SZ,IX,LC,(0,1),(0,1)):
    i1,i2,i3=ix
    if lc:
        mk=lambda q,nm:'const u8* %s = %s; '%(nm,re.sub(r' \+ (i \* \w+ \* nx|\w+ \* nx \* i)','',q)) if 'i *' in q or '* i' in q else None
        a1,a2,a3=mk(i1,'p1'),mk(i2,'p2'),mk(i3,'p3')
        if not a1: continue
        a1=a1.replace('&s[','s + (').replace(']',')'); a2=a2.replace('&s[','s + (').replace(']',')'); a3=a3.replace('&o[','o + (').replace(']',')').replace('const ','')
        pre=a1+a2+a3; i1,i2,i3='p1 + i * (tw * nx)','p2 + i * (bw * nx)','p3 + i * (tw * nx)'
    else: pre=''
    buf='u8 a[8192]; u8 b[8192]; ' if not ds else 'u8 b[8192]; u8 a[8192]; '
    dec=(MS[0]+D) if not dc else (D+MS[0])
    C('00b86724','iiPhS_',z+'int f(int w, int h, u8* s, u8* o) { %s%s%sfor (int y = 0; y < ny; y++) for (int x = 0; x < nx; x++) { %sfor (int i = 0; i < th; i++) fn_00bc8580(a + i * 128, %s, tw); for (int i = 0; i < bh; i++) fn_00bc8580(b + i * 256, %s, bw); fn_00b85270(128, 64, b, a); for (int i = 0; i < th; i++) fn_00bc8580((u8*)%s, a + i * 128, tw); } return 0; }'%(buf,dec,sz,pre,i1,i2,'('+i3+')'))
if __name__=='__main__': r=par('00b86724',F['00b86724'],110); print([(x[0],x[2][-7:-4]) for x in r][:40])
