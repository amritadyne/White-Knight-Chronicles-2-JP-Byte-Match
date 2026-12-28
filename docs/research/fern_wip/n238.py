import os,re,sys; S=os.environ['S']; exec(open(S+'/n236.py').read().split("tu='template")[0])
i=b.index('Li_X* f_X(const Lf_X& i'); hd,fn=b[:i],b[i:]
s3=fn[fn.index('if ((c & 8) != 0)'):fn.index('if ((c & 2) != 0)')]; s2=fn[fn.index('if ((c & 2) != 0)'):fn.index('fn_00bbacec')]; s1=fn[fn.index('if (((1 <<'):fn.index('if ((c & 8)')]; s4=fn[fn.index('fn_00bbacec'):fn.index('return p;')]
P_='const Lf_X& i, int c, Li_X* p, const Lc_X* l'
def hp(n,s): return 'static inline void %s_X(%s) { %s }\n'%(n,P_,s)
C_=lambda n:n+'_X(i, c, p, l); '
W=[hd+hp('h2',s2)+fn.replace(s2,C_('h2')),hd+hp('h3',s3)+fn.replace(s3,C_('h3')),hd+hp('h2',s2)+hp('h3',s3)+fn.replace(s2,C_('h2')).replace(s3,C_('h3')),hd+hp('h2',s3+s2)+fn.replace(s3+s2,C_('h2')),
hd+hp('h2',s2+s4)+fn.replace(s2+s4,C_('h2')),hd+hp('h1',s1)+fn.replace(s1,C_('h1')),hd+hp('h1',s1+s3)+fn.replace(s1+s3,C_('h1'))]
# different bodies of the test
u=ueblk
W+=[b.replace('else if (Cc_X::cat(&ps) == (sz)-1) throw bc_X(); else {','else { Cc_X::cat(&ps);').replace('fn_00bb0aa8(ps); }\n','fn_00bb0aa8(ps); }\n'),
 b.replace(cc:='static sz cat(const Fc_X** p = 0) { if (p != 0 && *p == 0) *p = new Cc_X; return 2; }','static sz cat(const Fc_X** p = 0) { if (p != 0 && *p == 0) *p = new Cc_X; return 2; }'.replace('new Cc_X;','new Cc_X(0);'))]
w9=b.replace('init(const Lf_X&) {} static sz','init(const Lf_X& i) { } static sz')
W+=[b.replace('Cc_X(sz r = 0) : Vb_X(r) { Lf_X i("C"); init(i); }','Cc_X(sz r = 0) : Vb_X(r) { { Lf_X i("C"); } }'),b.replace('Cc_X(sz r = 0) : Vb_X(r) { Lf_X i("C"); init(i); }','Cc_X(sz r = 0) : Vb_X(r) { init(Lf_X("C")); }')]
go5('00bb75f4','_Z10f_XRK11Lf_XiP11Li_XPK11Lc_X',W)
