import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n471; from n471 import *
C2=['t = in;','{ V4* d = (V4*)&t; const V4* s = (const V4*)&in; for (int k = 0; k < 2; k++) { for (int b = 0; b < 6; b++) d[b] = s[b]; d += 6; s += 6; } }',
'{ V4* d = (V4*)&t; const V4* s = (const V4*)&in; for (int k = 0; k < 12; k++) d[k] = s[k]; }',
'for (int k = 0; k < 4; k++) (&t.m[0][0])[k] = (&in.m[0][0])[k];',
'for (int a = 0; a < 2; a++) { M3* d = t.m[a]; const M3* s = in.m[a]; d[0] = s[0]; d[1] = s[1]; }',
'for (int a = 0; a < 2; a++) t.r[a] = in.r[a];',
'for (int a = 0; a < 2; a++) { const M3* s = in.m[a]; t.m[a][0] = s[0]; t.m[a][1] = s[1]; }',
'for (int a = 0; a < 2; a++) { const M3* s = in.m[a]; for (int b = 0; b < 2; b++) t.m[a][b] = s[b]; }',
'const M3* s = &in.m[0][0]; for (int a = 0; a < 2; a++) for (int b = 0; b < 2; b++) t.m[a][b] = *s++;',
'const M3* s = &in.m[0][0]; for (int a = 0; a < 2; a++) { t.m[a][0] = s[0]; t.m[a][1] = s[1]; s += 2; }',
'const M3* s = &in.m[0][0]; M3* d = &t.m[0][0]; for (int a = 0; a < 2; a++) { d[0] = s[0]; d[1] = s[1]; s += 2; d += 2; }',
'const M3* s = &in.m[0][0]; M3* d = &t.m[0][0]; for (int a = 0; a < 4; a++) { *d++ = *s++; }']
n470.Cs+=C2; JJ=[]
for c in range(5,5+len(C2)):
  for e in range(5):
    t=m2((1,c,e,0,0)); d=('no','ass')
    JJ.append((t,str((c-5,e))))
    if c==5: JJ.append((t.replace('struct M6 { ','struct M6 { void operator=(const M6& o) { for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) m[i][j] = o.m[i][j]; } '),str(('op',e)))); JJ.append((t.replace('  void operator=(const M3& o) {','  void ass(const M3& o) {'),str(('def',e))))
if __name__=='__main__':
  r=run('010213c0','_ZN2M63invERKS_',JJ,HK); print([(z[0],JJ[z[2]][1],z[1][:300] if z[0]>9000 else '') for z in r][:14]); open(S+'/w70.cpp','w').write(JJ[r[0][2]][0])
