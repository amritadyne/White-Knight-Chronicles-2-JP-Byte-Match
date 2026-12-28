import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n473; from n473 import *
b=D['cc']; a1=[l for l in b.split('\n') if 'inline void mul(' in l][0]; a2=[l for l in b.split('\n') if 'inline void addMul(' in l][0]
E={'b':b,'swap':b.replace(a1+'\n'+a2,a2.replace(' };','')+'\n'+a1+' };')}
E['Q2']=b.replace(a1,a1.replace('Qr u','union { V q; float f[4]; } u'))
E['Q3']=b.replace(a2,a2.replace('Qr u','union { V q; float f[4]; } u'))
E['Q4']=E['Q2'].replace(a2,a2.replace('Qr u','union { V q; float f[4]; } u'))
E['decl']=b.replace(a1,a1.replace('Qr u;','V r; Qr u;'))
E['arr1']=b.replace(a1,a1.replace('Qr u; u.f[0] = s;','float u[4] __attribute__((aligned(16))); u[0] = s;').replace('u.q','*(V*)u'))
E['arr2']=b.replace(a2,a2.replace('Qr u; u.f[0] = s;','float u[4] __attribute__((aligned(16))); u[0] = s;').replace('u.q','*(V*)u'))
E['arr3']=E['arr1'].replace(a2,a2.replace('Qr u; u.f[0] = s;','float u[4] __attribute__((aligned(16))); u[0] = s;').replace('u.q','*(V*)u'))
E['decls']=b.replace('float s = 1.0f / t.m[c][c](i, i);','float s = 1.0f / t.m[c][c](i, i); ')
E['tl']=b.replace('for (int c = 0; c < 2; c++) for (int i = 0; i < 3; i++) {','for (int c = 0; c < 2; c++) for (int i = 0; i < 3; i++) { V4& t0 = t.m[0][c].col(i); V4& t1 = t.m[1][c].col(i); V4& r0 = m[0][c].col(i); V4& r1 = m[1][c].col(i);').replace('t.m[0][c].col(i).mul(s); t.m[1][c].col(i).mul(s); m[0][c].col(i).mul(s); m[1][c].col(i).mul(s);','t0.mul(s); t1.mul(s); r0.mul(s); r1.mul(s);')
E['outer']=b.replace('float f = -','f = -').replace('for (int c = 0; c < 2; c++)','float f; for (int c = 0; c < 2; c++)')
JJ=[(t,n) for n,t in E.items()]
if __name__=='__main__':
  r=run('010213c0','_ZN2M63invERKS_',JJ,HK); print([(z[0],JJ[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:34]); open(S+'/w72.cpp','w').write(JJ[r[0][2]][0])
