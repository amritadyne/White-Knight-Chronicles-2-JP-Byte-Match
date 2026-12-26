from nv7 import *
Z0=z
def gen(g):
    rc=g.rc
    p1=rc(['tp','(tw * nx)','(nx * tw)','tw * nx']); p2=rc(['bp','(bw * nx)','(nx * bw)','bw * nx'])
    if p1=='tp' or p2=='bp': pass
    pd=''
    if p1=='tp': pd+=rc(['int tp = tw * nx; ','int tp = nx * tw; '])
    if p2=='bp': pd+=rc(['int bp = bw * nx; ','int bp = nx * bw; '])
    ty=rc(['int ','int ','u32 '])
    y1=rc(['y * 64 * %s'%p1,'y * %s * 64'%p1,'%s * 64 * y'%p1,'%s * (y * 64)'%p1,'y * tw * nx * 64'])
    y2=rc(['y * bh * %s'%p2,'y * %s * bh'%p2,'%s * (nx * bh) * y'%'bw','%s * bh * y'%p2,'%s * (y * bh)'%p2])
    x1=rc(['x * tw','tw * x']); x2=rc(['x * bw','bw * x'])
    i1=rc(['i * %s','%s * i'])%p1; i2=rc(['i * %s','%s * i'])%p2
    st=rc([0,1,2,3])
    E=lambda b,y,x,i,n:({0:('const u8* q%d = %s + %s + %s; '%(n,b,y,x),'q%d + %s'%(n,i)),1:('','%s + %s + %s + %s'%(b,y,x,i)),2:('','&%s[%s + %s + %s]'%(b,y,x,i)),3:('const u8* q%d = &%s[%s + %s]; '%(n,b,y,x),'&q%d[%s]'%(n,i))}[st])
    a1,e1=E('s',y1,x1,i1,1); a2,e2=E('s',y2,x2,i2,2); a3,e3=E('o',y1,x1,i1,3)
    pl=[a1,a2,a3]; g.sh(pl)
    lz=rc([0,0,1])
    ai=rc(['a + i * 128','&a[i * 128]']); bi=rc(['b + i * 256','&b[i * 256]'])
    sz=rc(SZ+['int tw = 128; int bw = 256; if (nx == 1) { bw = w * 2; tw = w; } int th = 64; int bh = 32; if (ny == 1) { bh = h / 2; th = h; } ','int tw = 128, th = 64, bw = 256, bh = 32; if (nx == 1) { tw = w; bw = w * 2; } if (ny == 1) { th = h; bh = h / 2; } '])
    I=rc(['int i','int i'])
    cp=lambda d,s_,n:'fn_00bc8580(%s, %s, %s); '%(d,s_,n)
    c1='for (%s = 0; i < th; i++) '%I+cp(ai,e1,'tw'); c2='for (%s = 0; i < bh; i++) '%I+cp(bi,e2,'bw'); c3='for (%s = 0; i < th; i++) '%I+cp('(u8*)('+e3+')',ai,'tw')
    if lz and st in (0,3): b=a1+c1+a2+c2+'fn_00b85270(128, 64, b, a); '+a3+c3
    else: b=''.join(pl)+c1+c2+'fn_00b85270(128, 64, b, a); '+c3
    buf=rc(['u8 a[8192]; u8 b[8192]; ','u8 a[8192], b[8192]; ','u8 a[128 * 64]; u8 b[256 * 32]; '])
    nd=rc([D,'int nx = 1 + (w - 1) / 128; int ny = 1 + (h - 1) / 64; ','int ny = (h - 1) / 64 + 1; int nx = (w - 1) / 128 + 1; '])
    zz=Z0
    if rc([0,0,1]): zz=zz.replace('int, int, u8*, u8*','int, int, const u8*, u8*')
    un=rc(['','','','inl']); 
    lo='for (int y = 0; y < ny; y++) for (int x = 0; x < nx; x++) { '
    if un:
        # inline block copier
        h=rc(['static inline void cb(u8* d, int dp, const u8* s, int sp, int w, int h) { for (int i = 0; i < h; i++) fn_00bc8580(d + i * dp, s + i * sp, w); }\n','static inline void cb(u8* d, int dp, const u8* s, int sp, int w, int h) { for (int i = 0; i < h; i++) { fn_00bc8580(d, s, w); d += dp; s += sp; } }\n'])
        b='cb(a, 128, s + %s + %s, %s, tw, th); cb(b, 256, s + %s + %s, %s, bw, bh); fn_00b85270(128, 64, b, a); cb(o + %s + %s, %s, a, 128, tw, th); '%(y1,x1,p1,y2,x2,p2,y1,x1,p1); zz+=h
    return zz+'int f(int w, int h, u8* s, u8* o) { %s%s%s%s%s%s} return 0; }'%(buf,rc(MS+['memset2; ']).replace('memset2; ',MS[0]),nd,sz,pd,lo+b)
