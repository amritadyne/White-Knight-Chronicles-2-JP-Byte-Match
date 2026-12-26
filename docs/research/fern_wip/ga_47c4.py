import nv8; from nv8 import *
Z0=z
def gen(g):
    rc=g.rc
    a=rc(['void*','u32','int','Cx*','Dx*','float','St*']); b=rc(['same','same','u32','void*'])
    gt=rc(['void*','u32','Cx*','u32','int'])
    z_=Z0+'struct Cx; struct Dx; struct St { u32 z; };\n'
    vol=rc(['','','','volatile '])
    if b=='same': b=a; cast=''
    else: cast='(%s)'%a
    if a=='float': b='float'; cast=''
    n=rc([0,1,2,3,4])
    z_+='struct Gm { u32 x[5]; %s%s p20; inline void s(%s q) { p20 = q; } }; '%(a,'' if not vol else ' volatile',a)
    z_+={0:'extern Gm gm __asm__("lbl_01551b58"); ',1:'extern Gm gm __asm__("lbl_01551b58"); ',2:'extern u32 gx[] __asm__("lbl_01551b58"); ',3:'extern Gm gm __asm__("lbl_01551b58"); static inline Gm* gg() { return &gm; } ',4:'extern Gm gm __asm__("lbl_01551b58"); static Gm& gr = gm; '}[n]
    v=rc(['p','s','h'])
    z_+={'p':'extern %s gv __asm__("lbl_01551ac4");\n'%b,'s':'struct Gv { %s v; }; extern Gv gvs __asm__("lbl_01551ac4");\n'%b,'h':'extern %s gv __asm__("lbl_01551ac4"); static inline %s gq() { return gv; }\n'%(b,b)}[v]
    e=cast+{'p':'gv','s':'gvs.v','h':'gq()'}[v]
    st={0:'gm.p20 = %s; ',1:'gm.s(%s); ',2:'*(%s*)&gx[5] = %%s; '%a,3:'gg()->p20 = %s; ',4:'gr.p20 = %s; '}[n]%e
    ct=rc(['gc = 0; i = 0;','i = 0; gc = 0;'])
    tx='struct Tx { D8 d; u8 u[28]; u8 y[32]; %s gc; u32 en; %s i; inline Tx() { %s } inline void rs() { fn_00bc80a0(u, 255, 28); %s} inline void in(%s c, u32 k) { %s} };\n'%(gt,rc(['u32','int']),ct,CY[0],gt,rc([OR[0],OR[0],'gc = c; i = k; en = 1; '])+'rs(); ')
    if rc([0,0,1]): tx=tx.replace('gc = c; i = k; en = 1; rs();','sa(c, k); rs();').replace('inline void in','inline void sa(%s c, u32 k) { gc = c; i = k; en = 1; } inline void in'%gt)
    ini='for (int i = 0; i < 8; i++) a[i].in(c, i); '
    tl='w1288 = 1; fn_00bc80a0(h, 255, 32); '
    w=rc([0,1,2,3])
    il=rc([': c(p) ',': c(p) ',''])
    asn='' if il else 'c = p; '
    if w==0: rs=ini+tl; bd=st+'rs(); '
    elif w==1: rs=st+ini+tl; bd='rs(); '
    elif w==2: rs='for (int i = 0; i < 8; i++) { if (i == 0) %sa[i].in(c, i); } '%st+tl; bd='rs(); '
    else: rs='for (int i = 0; i < 8; i++) { %sa[i].in(c, i); } '%st+tl; bd='rs(); '; 
    k=rc([0,1])
    bd=asn+bd if k else (bd.replace('rs();',asn+'rs();') if asn else bd)
    base=rc([0,0,1])
    cl='struct T { %s c; Tx a[8]; u8 h[68]; u32 w1288; inline void rs() { %s} T(%s p); };\nT::T(%s p) %s{ %s}'%(gt,rs,gt,gt,il,bd)
    if base: cl='struct Bs { %s c; inline Bs(%s p) : c(p) { %s} };\nstruct T : Bs { Tx a[8]; u8 h[68]; u32 w1288; inline void rs() { %s} T(%s p); };\nT::T(%s p) : Bs(p) { rs(); }'%(gt,gt,st,ini+tl,gt,gt)
    if gt=='u32': sg='j'
    elif gt=='int': sg='i'
    elif gt=='Cx*': sg='P2Cx'
    else: sg='Pv'
    if sg!='Pv': cl=re.sub(r'T\((u32|int|Cx\*) p\)','T(void* p_)',cl); cl=re.sub(r'(\)) (: (?:c|Bs))\(p\)',r'\1 \2((%s)p_)'%gt,cl).replace('c = p;','c = (%s)p_;'%gt)
    if sg!='Pv': cl=cl.replace('inline Bs(%s p) : c((%s)p_)'%(gt,gt),'inline Bs(%s p) : c(p)'%gt)
    return z_+tx+cl
