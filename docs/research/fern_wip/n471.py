import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n470; from n470 import *
n470.Es+=['col(0) = o.col(0); col(1) = o.col(1); col(2) = o.col(2);','for (int i = 0; i < 3; i++) col(i) = o.col(i);','V a = o.col(0).q, b = o.col(1).q, c = o.col(2).q; col(0).q = a; col(1).q = b; col(2).q = c;']
n470.Cs+=['for (int a = 0; a < 2; a++) { t.m[a][0] = in.m[a][0]; t.m[a][1] = in.m[a][1]; }','for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) (&t.m[a][0])[b] = (&in.m[a][0])[b];','for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) t.e(a, b) = in.e(a, b);','for (int a = 0; a < 2; a++) { t.e(a, 0) = in.e(a, 0); t.e(a, 1) = in.e(a, 1); }']
def m2(q): return mk(*q).replace('struct M6 { M3 m[2][2];','struct M6 { M3 m[2][2]; M3& e(int r, int c) { return m[r][c]; } const M3& e(int r, int c) const { return m[r][c]; }')
if __name__=='__main__':
  J=[(m2(q),str(q)) for q in itertools.product((0,1),range(5),range(5),(0,),(0,))]
  r=run('010213c0','_ZN2M63invERKS_',J,HK); print([(z[0],J[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:14]); open(S+'/w70.cpp','w').write(J[r[0][2]][0])
