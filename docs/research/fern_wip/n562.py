import sys,re,itertools,os; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run; import n559
S='/tmp/claude-0/s/551377546439/scratchpad'; a='01031c64'; sy='_ZN11Mp_01031c644initERK11Li_01031c64'
n=open(S+'/qout/sg_0104a720.cpp').read().replace('0104a720',a); w=open(S+'/qout/sg_01033270.cpp').read().replace('01033270',a)
n=re.sub(r'static inline char\* mk\(','static inline char* mkc(',n)
i=n.index('static inline char* mk2('); j=n.index('struct Pt_'); 
wh=w[w.index('struct Mb {'):w.index('static inline u16* mk(')]+n559.gen(0,0,4,'w12',0,'').replace('0103235c',a)+'static inline u16 mcw(char c, u16*, const Cv_%s& v) { u16 w = 0; Mb s; m2w_%s(&w, &c, 1, &s, v.a); return w; }\n'%(a,a)
t=n[:i]+wh+n[j:]
t=re.sub(r'struct Cv_01031c64 \{.*?\n',lambda m:'struct Cv_%s { void* a; int b; Cv_%s() { a = (void*)fn_00b95b68(); b = fn_00b97b68(); } };\n'%(a,a),t,1)
t=t.replace('char dp, ks; char* cs; char* pl; char* mi;','u16 dp, ks; u16* cs; u16* pl; u16* mi;').replace('g = mk(p->mg','g = mkc(p->mg').replace('= mc(','= mcw(')
t=re.sub(r'/\*.*?\*/','',t)
for v in ('cs','pl','mi'): t=re.sub(r'(%s = mk\(.*?)\(char\*\)0'%v,r'\1(u16*)0',t,1)
Z=re.search(r'g = 0;\s*cs = 0;\s*pl = 0;\s*mi = 0;',t).group(0)
J=[]
for p in itertools.permutations(('g','cs','pl','mi')):
  for q in (0,1): J.append((t.replace(Z,' '.join(x+' = 0;' for x in p)).replace('"$+xv"','e2_'+a if q else '"$+xv"'),''.join(p)+str(q)))
if __name__=='__main__':
  r=run(a,sy,J,['-O2']); print([(z[0],z[1][:900] if z[0]>9000 else J[z[2]][1]) for z in r][:12]); open(S+'/mw.cpp','w').write(J[r[0][2]][0])
