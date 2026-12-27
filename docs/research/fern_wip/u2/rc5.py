s0=open(__import__('os').environ['S']+'/u2/rc4.py').read(); exec(s0[:s0.index("s=open(S+'/keep/qz_00b07e74")])
s=open(S+'/keep/qz_00b07e74.cpp').read(); V=[]
s=re.sub(r'extern Gg lbl_01550424;|extern int lbl_01550424\[\];','DECL',s)
print(re.findall(r'struct Mt.*DECL|struct Gg.*DECL',s)[:1], re.findall(r'fn_0105ab88\([^;]*;',s))
c=re.findall(r'fn_0105ab88\([^;]*;',s)[-1]
for d in ('extern Gg lbl_01550424;','Gg lbl_01550424;','Gg lbl_01550424 = {{1}};','static Gg lbl_01550424;','static Gg lbl_01550424 = {{1}};'):
 for cc in ('fn_0105ab88((void*)&lbl_01550424.m);','fn_0105ab88((void*)&((Gg*)&lbl_01550424)->m);','Gg* gp = &lbl_01550424; fn_0105ab88((void*)&gp->m);','fn_0105ab88((void*)((u32)&lbl_01550424 + 16));','lbl_01550424.w();','wk(&lbl_01550424);','wr(lbl_01550424);'):
  i=s.rindex(c); y=s[:i]+cc+s[i+len(c):]
  y=re.sub(r'void fn_0105ab88\([^)]*\);','void fn_0105ab88(void*);',y)
  y=re.sub(r'struct Mt.*?DECL','struct Gg { int z[4]; int m[2]; void w() { fn_0105ab88((void*)m); } }; '+d+'\nstatic inline void wk(Gg* g) { fn_0105ab88((void*)&g->m); }\nstatic inline void wr(Gg& g) { fn_0105ab88((void*)&g.m); }',y,flags=re.S)
  V.append(y)
r,D=bat.score('00b07e74',V,fl=['-O2']);print(r); go('00b07e74',V)
