import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; a='0103235c'; sy='_ZN11Tg_0103235c4initERK11L2_0103235c'
b=open('build/try/sg_0103235c.cpp').read(); mk=re.search(r'static inline u16\* mk\(.*?\n\}\n',b,re.S).group(0)
print(mk)
# positions for s1, w, s2, n: 0 top, 1 after p1/n, 2 in block round first loop, 3 inside loop body (w,n only), 4 after wn, 5 block at second loop
def gen(ps1,pw,ps2,order,cnt2,mbf):
  D={0:'',1:'',2:'',3:'',4:'',5:''}
  it={'1':(ps1,'Mb s1%s;'%mbf),'w':(pw,'u16 w;'),'2':(ps2,'Mb s2%s;'%mbf)}
  for k in order: p,d=it[k]; D[p]+=d+' '
  A,B_=('{ ','}') if D[2] else ('','')
  C,E=('{ ','}') if D[5] else ('','')
  return '''static inline u16* mk(const char* p, u16*, const Cv_0103235c& c) {
  %su32 cnt = sl_(p) + 1; u32 c1 = cnt; u32 wn; const char* p1 = p; int n; %s
  %s%swn = 0; for (; 0 < c1; c1 -= n, p1 += n, ++wn) { %sif ((n = m2w_0103235c(&w, p1, c1, &s1, c.a)) <= 0) break; } %s
  ++wn; u16* q = new u16[wn]; u16* p2 = q; %s
  %s%sfor (; 0 < wn; --wn, p += n, ++p2) if ((n = m2w_0103235c(p2, p, cnt, &s2, c.a)) <= 0) break; 
  *p2 = 0; %s return q;
}
'''%(D[0],D[1],A,D[2],D[3],B_,D[4],C,D[5],E)
J=[];seen=set()
for ps1,pw,ps2,o,mbf in itertools.product((0,1,2),(0,1,2,3),(0,1,4,5),(''.join(x) for x in itertools.permutations('1w2')),('',)):
  t=gen(ps1,pw,ps2,o,0,mbf)
  if t in seen: continue
  seen.add(t); J.append((b.replace(mk,t),'%d%d%d%s'%(ps1,pw,ps2,o)))
if __name__=='__main__':
  print(len(J)); r=run(a,sy,J,['-O2']); print([(z[0],z[1][:200] if z[0]>9000 else J[z[2]][1]) for z in r][:30]); open(S+'/tg1.cpp','w').write(J[r[0][2]][0])
