import sys; sys.argv=['x']
exec(open('/tmp/claude-0/s/551377546439/scratchpad/n370.py').read().split("if __name__")[0])
AI='__attribute__((always_inline)) '
J2=[]
for t,k in J:
  a=t.replace(' Mu_loc(const Lf_loc& i, sz r, bool x)',' '+AI+'Mu_loc(const Lf_loc& i, sz r, bool x)'); J2.append((a,k+('ai',)))
  J2.append((a.replace(': Fc_loc(r), b(x) { init(i); }',': Fc_loc(r) { b = x; init(i); }'),k+('ai2',)))
  J2.append((a.replace(' U0_loc(const',' '+AI+'U0_loc(const').replace(' U1_loc(const',' '+AI+'U1_loc(const'),k+('ai3',)))
  J2.append((t.replace('sz r, bool x) : Fc_loc(r), b(x) { init(i); }','sz r, bool x) : Fc_loc(r), b(x) {}').replace('Mu_loc(i, r, false) {}','Mu_loc(i, r, false) { init(i); }').replace('Mu_loc(i, r, true) {}','Mu_loc(i, r, true) { init(i); }'),k+('in',)))
R=run('00bbacec','_Z5x_locRK6Lf_lociP6Li_locPK6Lc_loc',J2,['-O2']); print([(x[0],J2[x[2]][1],x[1][:900] if x[0]>9000 else '') for x in R]); open(S+'/w21.cpp','w').write(J2[R[0][2]][0])
