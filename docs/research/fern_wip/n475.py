import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n473; from n473 import *
b=D['cc']; E={'b':b}
MU='t.m[0][c].col(i).mul(s); t.m[1][c].col(i).mul(s); m[0][c].col(i).mul(s); m[1][c].col(i).mul(s);'
SD='float s = 1.0f / t.m[c][c](i, i); '; assert SD+MU in b
F='float f = -t.m[c][d](i, j); '; assert F in b
def dj(t): return t.replace('for (int d = 0;','int d, j; for (d = 0;').replace('for (int j = 0;','for (j = 0;')
E['blk']=b.replace(SD+MU,'{ '+SD+MU+' }')
E['blk2']=b.replace(SD+MU,SD+'{ '+MU+' }')
E['dj']=dj(b)
E['djf']=dj(b).replace(F,'f = '+F[10:]).replace(SD,SD+'float f; ')
E['djfb']=E['djf'].replace(SD+'float f; '+MU,'float f; { '+SD+MU+' }')
E['djb']=E['dj'].replace(SD+MU,'{ '+SD+MU+' }')
E['nof']=b.replace(F,'').replace('addMul(f,','addMul(-t.m[c][d](i, j),')
G=b[b.index('for (int d = 0;'):]; g=G[:G.rindex('} }')]
hs='  void el(M6& t, int c, int i) { %s }\n'%g
E['inl_el']=b.replace(g,'el(t, c, i); ').replace('void inv(',hs+'  void inv(')
hs2='  void sc(M6& t, int c, int i) { %s }\n'%(SD+MU)
E['inl_sc']=b.replace(SD+MU,'sc(t, c, i);').replace('void inv(',hs2+'  void inv(')
E['inl_2']=E['inl_sc'].replace(g,'el(t, c, i); ').replace('  void inv(',hs+'  void inv(')
hs3='  void sc(M6& t, int c, int i, float s) { %s }\n'%(MU)
E['inl_s']=b.replace(MU,'sc(t, c, i, s);').replace('void inv(',hs3+'  void inv(')
hm='  void ms(int c, int i, float s) { m[0][c].col(i).mul(s); m[1][c].col(i).mul(s); } void am(int d, int j, float f, int c, int i) { m[0][d].col(j).addMul(f, m[0][c].col(i)); m[1][d].col(j).addMul(f, m[1][c].col(i)); }\n'
AM=body[len('float f = -t.m[c][d](i, j); '):]; assert AM in b
E['ms']=b.replace(MU,'t.ms(c, i, s); ms(c, i, s);').replace('void inv(',hm+'  void inv(')
E['am']=b.replace(AM,'t.am(d, j, f, c, i); am(d, j, f, c, i);').replace('void inv(',hm+'  void inv(')
E['msam']=E['ms'].replace(AM,'t.am(d, j, f, c, i); am(d, j, f, c, i);')
E['q']=b.replace(SD,SD+'').replace(MU,'{ Qr u; u.f[0] = s; }'+MU)
JJ=[(t,n) for n,t in E.items()]
if __name__=='__main__':
  r=run('010213c0','_ZN2M63invERKS_',JJ,HK); print([(z[0],JJ[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:34]); open(S+'/w72.cpp','w').write(JJ[r[0][2]][0])
