from h26 import *
import pickle
R=pickle.load(open(os.environ['S']+'/vl.pkl1','rb')); a=0x18e2fc
y=R[a,'1_lib'][1]; i=y.index('int fn_'); h=y[:i]
D='vec_extract(dot3(a0->f_0, a0->f_0), 0)'
T={}
S1='unk_0018e2fc_a0* a0, float f0'
for k,b in {'a':f'if ({D} <= f0 * f0) return 1; return 0;','b':f'return {D} <= f0 * f0;','c':f'return {D} <= f0 * f0 ? 1 : 0;','d':f'int r = 0; if ({D} <= f0 * f0) r = 1; return r;','e':f'if (!({D} <= f0 * f0)) return 0; return 1;','f':f'float d = {D}; return d <= f0 * f0;','g':f'bool r = {D} <= f0 * f0; return r;','h':f'return vec_extract(vec_and((vector unsigned int)vec_cmple(dot3(a0->f_0, a0->f_0), (vector float)dot3(a0->f_0, a0->f_0)), (vector unsigned int){{1,1,1,1}}), 0);'}.items():
    for ty in ('int','bool','u32','s16','s8','long long'):
        T[k+' '+ty]=h+f'{ty} fn_0018e2fc({S1}) {{ {b} }}\n}}\n'
        T[k+' inl '+ty]=h+f'static inline bool q({S1}) {{ {b} }}\n{ty} fn_0018e2fc({S1}) {{ return q(a0, f0); }}\n}}\n'
        T[k+' inli '+ty]=h+f'static inline int q({S1}) {{ {b} }}\n{ty} fn_0018e2fc({S1}) {{ return q(a0, f0); }}\n}}\n'
for z in E3(a,T)[:5]: print(z)
def save(a,t): open(os.environ['S']+f'/ok2/{a:08x}.cpp','w').write(t); print('saved %08x'%a)
def go(a,T,n=4):
    r=E3(a,T)
    for z in r[:n]: print(z)
    if r[0][0]==0: save(a,T[r[0][1]])
go(0x18e2fc,T,1)
a=0x9968e0; y=R[a,'1_lib'][1]; print(re.search(r'if \(!\(.*',y).group()); i=y.index('u32 fn_'); h=y[:i]
C=re.search(r'if \(!\((.*)\)\) \{',y).group(1).replace('vec_madd(v1, v1','vec_madd(vec_splat(v0, 0), vec_splat(v0, 0)').replace('vec_madd(v2, v2','vec_madd(vec_splat(v0, 1), vec_splat(v0, 1)').replace('vec_madd(v3, v3','vec_madd(vec_splat(v0, 2), vec_splat(v0, 2)')
T={}
for k,b in {'a':'if (C) return 1; return 0;','b':'return C;','e':'if (!(C)) return 0; return 1;','n':'if (C) return 0; return 1;'}.items():
  for q in ('bool','int'):
    for ty in ('bool','int','u32'):
      for neg in ('!q(q0, q1, f0)','q(q0, q1, f0)','!q(q0, q1, f0) & 1'):
        T[f'{k} {q} {ty} {neg}']=h+f'static inline {q} q(vector float q0, vector float q1, float f0) {{ vector float v0 = vec_sub(q1, q0); {b.replace("C",C)} }}\n{ty} fn_009968e0(vector float q0, vector float q1, float f0) {{ return {neg}; }}\n}}\n'
go(a,T)
a=0xe896cc; y=R[a,'1_lib'][1]; w=re.search(r'vec_sel\(a0->f_60, (\(vector float\)\{[^}]*\}), (.*?)\);',y); one,mask=w.group(1),w.group(2)
y2=re.sub(r'    v6 = .*;\n.*;\n.*;',f'    a0->f_50 = rc(v4, a0->f_60);',y); y2=re.sub(r'    v15 = .*;\n.*;\n.*;',f'    a0->f_80 = rc(v13, a0->f_90);',y2)
T={}
Z={'a':'vector float m = (vector float)M; vector float o = O; vector float s = vec_sel(b, o, (vector unsigned int)m); vector float r = vec_re(s); return vec_add(a, vec_madd(vec_nmsub(r, s, o), r, r));',
'b':'vector float o = O; vector float s = vec_sel(b, o, M); vector float r = vec_re(s); return vec_add(a, vec_madd(vec_nmsub(r, s, o), r, r));',
'c':'b = vec_sel(b, O, M); vector float r = vec_re(b); return vec_add(a, vec_madd(vec_nmsub(r, b, O), r, r));',
'd':'vector unsigned int m = M; vector float s = vec_sel(b, O, m); vector float r = vec_re(s); return vec_add(a, vec_madd(vec_nmsub(r, s, O), r, r));'}
for k,b in Z.items():
    y3=y2[:y2.index('void fn_00e896cc')]+'static inline vector float rc(vector float a, vector float b) { '+b.replace('M',mask).replace('O',one)+' }\n'+y2[y2.index('void fn_00e896cc'):]
    T[k]=y3
print(mask); go(a,T)
