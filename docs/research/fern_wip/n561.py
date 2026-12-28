import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n560 import *
J2=[(s.replace('u32 r; u16* m_8;','u32 r; char* m_8;').replace('m_8 = (u16*)mkc(','m_8 = mkc('),n) for s,n in J if n[0] in 'AB' and n[-1]=='a']
if __name__=='__main__':
  r=run(a,sy,J2,['-O2']); print([(z[0],z[1][:300] if z[0]>9000 else J2[z[2]][1]) for z in r][:16]); open(S+'/np1.cpp','w').write(J2[r[0][2]][0])
