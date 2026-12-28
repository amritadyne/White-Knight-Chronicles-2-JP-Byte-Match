import os,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/loc/mx.cpp').read(); s=s[:s.index('extern Id_loc g_0157f588')]
s='\n'.join(l for l in s.split('\n') if not re.match(r'struct (Cb|Vb|Tv|Vc)_loc',l))
s=s.replace('struct Li_loc : Fc_loc {','struct F2_loc;\nstruct Li_loc : Fc_loc { static void add(Li_loc* t, F2_loc* f, sz id) __asm__("fn_00bb6d64");',1)
AI='__attribute__((always_inline)) '
s+='''
extern Id_loc g_01552f40, g_0157f4e0, g_0157f4e4, g_0157f4e8, g_0157f4ec, g_0157f4f0, g_0157f4f4, g_0157f4f8, g_0157f4fc, g_0157f500, @TPX g_01552ccc;
extern const Fc_loc *g_0157f508, *g_0157f50c, *g_0157f514, *g_0157f518, *g_0157f51c, *g_0157f520, *g_0157f52c, *g_0157f530, *g_0157f480;
extern "C" { int fn_00bc0098(); u32 fn_00bc110c(); extern void* g_01435074; extern void* g_014351b8; extern void* g_014351bc; }
struct Vc_loc { int a; u32 b; };
static inline Vc_loc gc_loc() { Vc_loc t; t.a = fn_00bc0098(); t.b = fn_00bc110c(); return t; }
struct Tv_loc { void *a, *b, *c; int d; }; static inline Tv_loc gt_loc() { Tv_loc t; t.a = g_01435074; t.b = g_014351b8; t.c = g_014351bc; t.d = 0; return t; }
struct F2_loc { virtual ~F2_loc() __asm__("fn_0102b574"); u32 m_r; F2_loc(u32 r = 0) : m_r(r) {} };
'''
def cls(n,base,mem,ini,cat,ext=''): return 'struct %s_loc : %s { %s %s_loc(const Lf_loc& i, sz r = 0) : %s(r)%s { init(i); } virtual ~%s_loc(); %s static sz cat(const Fc_loc** p = 0) __asm__("fn_%s"); };\n'%(n,base,mem,n,base,ext,n,ini,cat)
CV='void init(const Lf_loc& i) { v = fn_0102b580(&i); }'
def bs(n,base,d): return 'struct %s : %s { %s(u32 r = 0) : %s(r) {} virtual ~%s()%s };\n'%(n,base,n,base,n,d)
s+=bs('Cb_loc','F2_loc',' __asm__("fn_0102be88");')+bs('Vb_loc','F2_loc',' __asm__("fn_0102be2c");')+bs('Mb_loc','F2_loc',' {}')+bs('Tb_loc','F2_loc',' {}')+bs('Mm_loc','F2_loc',' __asm__("fn_0102bc94");')
s+=cls('Ct','Cb_loc','Tv_loc t; Cv_loc v;','void init(const Lf_loc& i) { t = gt_loc(); v = fn_0102b580(&i); }','0102b000')
s+=cls('Ng','F2_loc','Cv_loc v;',CV,'0102eda0')+cls('Np','F2_loc','Cv_loc v;',CV,'0102ec50')
s+=cls('Pu','F2_loc','u32 z[4];','void init(const Lf_loc& i) __asm__("fn_01032698");','01032b44')
s+=cls('Co','F2_loc','Vc_loc v;','void init(const Lf_loc&) { v = gc_loc(); }','0102bca0')
s+=cls('Ms','Mb_loc','','void init(const Lf_loc&) {}','0102be94')
s+=cls('Mg','F2_loc','Cv_loc v;',CV,'0102eb00')+cls('Mp','Fc_loc','Cv_loc v;',CV,'0102e9b0')
s+='struct Mu_loc : Mm_loc { u32 z[8]; bool b; u32 w[2]; '+AI+'Mu_loc(const Lf_loc& i, sz r, bool x) : Mm_loc(r), b(x) { init(i); } virtual ~Mu_loc(); void init(const Lf_loc& i) __asm__("fn_01031c64"); };\n'
for n,x in (('U0','false'),('U1','true')): s+='struct %s_loc : Mu_loc { %s%s_loc(const Lf_loc& i, sz r = 0) : Mu_loc(i, r, %s) {} virtual ~%s_loc(); static sz cat() { return 3; } };\n'%(n,AI,n,x,n)
s+=cls('Tg','Tb_loc','u32 z[5];','void init(const Lf_loc& i) __asm__("fn_0103235c");','01033270')
s+=cls('Tp','F2_loc','Lv_loc t; Cv_loc v;','void init(const Lf_loc& i) { v = fn_0102b580(&i); t = i.tn(); }','0102eef0',', t(*fn_00bbe51c())')
s+=cls('Cc','Vb_loc','Cv_loc v;',CV,'0102e85c')
s+='extern "C" { '+' '.join('const %s_loc& fn_%s(const Lc_loc&);'%x for x in (('Ct','0103bdb0'),('Pu','01039114'),('U0','0103491c'),('U1','010346e0')))+' }\n#define CAT(F) (((1 << F::cat()) >> 1 & c) != 0)\n'
def ad(F,i,v): F+='_loc'; return 'if CAT(%s) { if (l == 0) Li_loc::add(p, new %s(i), g_%s); else Li_loc::add(p, (Fc_loc*)&uf_loc<%s>(*l, g_%s, g_%s), g_%s); } '%(F,F,i,F,i,v,i)
def au(F,i,f,cond=None): F+='_loc'; return 'if %s { if (l == 0) Li_loc::add(p, new %s(i), g_%s); else Li_loc::add(p, (Fc_loc*)&fn_%s(*l), g_%s); } '%(cond or 'CAT(%s)'%F,F,i,f,i)
U=['if ((c & 4) != 0) { if (l == 0) { Li_loc::add(p, new U0_loc(i), g_0157f4fc); Li_loc::add(p, new U1_loc(i), g_0157f500); } else { Li_loc::add(p, (Fc_loc*)&fn_0103491c(*l), g_0157f4fc); Li_loc::add(p, (Fc_loc*)&fn_010346e0(*l), g_0157f500); } } ',
 au('U0','0157f4fc','0103491c')+au('U1','0157f500','010346e0'),
 'if ((c & 4) != 0) { '+au('U0','0157f4fc','0103491c','(1)')+au('U1','0157f500','010346e0','(1)')+'} ']
b=lambda u:'void w_loc(const Lf_loc& i, int c, Li_loc* p, const Lc_loc* l) { '+au('Ct','01552f40','0103bdb0','((c & 2) != 0)')+ad('Ng','0157f4e0','0157f508')+ad('Np','0157f4e4','0157f50c')+au('Pu','0157f4e8','01039114')+ad('Co','0157f4ec','0157f514')+ad('Ms','0157f4f0','0157f518')+ad('Mg','0157f4f4','0157f51c')+ad('Mp','0157f4f8','0157f520')+u+ad('Tg','tid','0157f52c')+ad('Tp','TPX','0157f530').replace('g_TPX','TPX')+ad('Cc','01552ccc','0157f480')+'}\n'
s=s.replace('@TPX','').replace('struct Vc_loc','static Id_loc g_tid, g_tpx;  /* the ids of time_get and time_put: defined in this file, so both are reached from one address */\n#define TPX g_tpx\nstruct Vc_loc',1)
J=[(s+b(u),(n,)) for n,u in enumerate(U)]
if __name__=='__main__':
  R=run('00bb5750','_Z5w_locRK6Lf_lociP6Li_locPK6Lc_loc',J,['-O2']); print([(x[0],J[x[2]][1],x[1][:900] if x[0]>9000 else '') for x in R]); open(S+'/w22.cpp','w').write(J[R[0][2]][0])
