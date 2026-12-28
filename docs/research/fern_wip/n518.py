import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n516; from n516 import *
M='(n.w & 0x7fffffff)'
ZZ.update({
 'p':('int k = n.cnt;','for (int i = 0; i < k; i++) { const u16* z = &p['+M+' + i].kh; '),
 'q':('int k = n.cnt;','for (int i = 0; i < k; i++) { int j_ = '+M+'; const u16* z = &p[j_ + i].kh; '),
 'r':('int k = n.cnt; const u16* z = 0;','for (int i = 0; i < k; i++) { if (i == 0) z = &p['+M+'].kh; else z += 8; '),
 's':('int k = n.cnt;','int j_ = '+M+'; for (int i = 0; i < k; i++) { const u16* z = &p[j_ + i].kh; '),
 't':('int k = n.cnt;','const Pr* r = p + '+M+'; for (int i = 0; i < k; i++) { const u16* z = &r[i].kh; '),
 'u':('int k = n.cnt;','for (int i = 0; i < k; i++) { const u16* z = &(p + '+M+')[i].kh; '),
 'v':('int k = n.cnt;','if (k > 0) { const u16* z = &p['+M+'].kh; int i = 0; do { '),
 'w':('int k = n.cnt;','const u16* z0 = &p['+M+'].kh; for (int i = 0; i < k; i++) { const u16* z = z0 + i * 8; '),
 'x':('int k = n.cnt;','for (int i = 0; i < k; i++) { const u16* z = &p['+M+'].kh + i * 8; '),
 'y':('int k = n.cnt;','for (int i = 0; i < k; i++) { const u16* z = &p->kh + ('+M+' + i) * 8; '),
 'z':('int k = n.cnt;','for (int i = 0; i < k; i++) { const u16* z = (const u16*)((u32)p + ('+M+' + i) * 16 + 6); '),
})
PZ={'0':[],'l':[('*(const VS*)(z_ - 3)','((const Pr*)(z_ - 3))->vs()'),('struct Pr {','struct Pr { VS vs() const { return *(const VS*)this; }')]}
if __name__=='__main__':
  J=[(mk3(*k),'_'.join(k)) for k in itertools.product('dma','ac','6','pqstuwxyzj','w')]
  r=run('01023548',SY3,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:900] if z_[0]>9000 else '') for z_ in r][:30]); open(S+'/w101.cpp','w').write(J[r[0][2]][0])
