import sys; sys.argv=['x']
exec(open('/tmp/claude-0/s/551377546439/scratchpad/n370.py').read().split("if __name__")[0])
AI='__attribute__((always_inline)) '
t=J[0][0].replace("{ if (p != 0 && *p == 0) *p = new U1_loc(Lf_loc(\"C\")); return 3; }","{ return 3; }"); J2=[]
def mu(t): return t.replace(' Mu_loc(const Lf_loc& i, sz r, bool x)',' '+AI+'Mu_loc(const Lf_loc& i, sz r, bool x)').replace(' U0_loc(const',' '+AI+'U0_loc(const').replace(' U1_loc(const',' '+AI+'U1_loc(const')
a=mu(t); b=a.replace('static inline Vc_loc gc','static inline '+AI+'Vc_loc gc')
c=re.sub(r' ((?:Co|Ms|Mg|Mp|Tg|Tp)_loc\(const)',lambda m:' '+AI+m[1],b)
d=re.sub(r'void init\((const Lf_loc&(?: i)?)\) \{',lambda m:AI+'void init('+m[1]+') {',c)
e=d.replace('Lv_loc tn()',AI+'Lv_loc tn()').replace(' Fc_loc(u32 r = 0)',' '+AI+'Fc_loc(u32 r = 0)').replace(' Mb_loc(u32',' '+AI+'Mb_loc(u32').replace(' Tb_loc(u32',' '+AI+'Tb_loc(u32')
f=e.replace('static inline const F& uf_loc','static inline '+AI+'const F& uf_loc')
f2=a.replace('v = gc_loc();','v.a = fn_00bc0098(); v.b = fn_00bc110c();')
f3=a.replace('v = gc_loc();','int x = fn_00bc0098(); u32 y = fn_00bc110c(); v.a = x; v.b = y;')
f4=f3.replace('const Lf_loc&) { int x',' const Lf_loc&) { int x').replace(' Co_loc(const',' '+AI+'Co_loc(const')
J2=[(x,(n,)) for n,x in zip('abcdefghi',(a,b,c,d,e,f,f2,f3,f4))]
R=run('00bbacec','_Z5x_locRK6Lf_lociP6Li_locPK6Lc_loc',J2,['-O2']); print([(x[0],J2[x[2]][1],x[1][:900] if x[0]>9000 else '') for x in R]); open(S+'/w21.cpp','w').write(J2[R[0][2]][0])
