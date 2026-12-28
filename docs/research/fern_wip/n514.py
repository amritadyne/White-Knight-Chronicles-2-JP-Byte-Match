import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n513; from n513 import *
OL='int k = n.cnt; const Pr* r = p + (n.w & 0x7fffffff); const u16* z = &r->kh;'; OF='for (int i = 0; i < k; i++, z += 8) { '
assert OL in BODY2 and OF in BODY2
ZZ={'0':(OL,OF),'i':('int k = n.cnt; const Pr* r = p + (n.w & 0x7fffffff);','for (int i = 0; i < k; i++) { const u16* z = &r[i].kh; '),
 'j':('int k = n.cnt; u32 j_ = n.w & 0x7fffffff;','for (int i = 0; i < k; i++) { const u16* z = &p[j_ + i].kh; '),
 'k':('u32 j_ = n.w & 0x7fffffff; int k = n.cnt;','for (int i = 0; i < k; i++) { const u16* z = &(p + j_)[i].kh; '),
 'l':('int k = n.cnt; int j_ = n.w & 0x7fffffff;','for (int i = 0; i < k; i++) { const u16* z = &p[j_ + i].kh; '),
 'm':('int k = n.cnt; int j_ = n.w & 0x7fffffff;','for (int i = 0; i < k; i++, j_++) { const u16* z = &p[j_].kh; '),
 'n':('int k = n.cnt; const Pr* r = p + (n.w & 0x7fffffff);','for (int i = 0; i < k; i++, r++) { const u16* z = &r->kh; ')}
WW={'w':W3,'c':'out[c_] = key; c_++; if (c_ >= max) goto done;','e':'out[c_++] = key; if (c_ == max) goto done;'}
def mk3(lp,e,sp,zz,ww):
  t=mk2('x','b',lp,e,sp).replace(OL,ZZ[zz][0]).replace(OF,ZZ[zz][1]); 
  return t.replace(W3,WW[ww])
if __name__=='__main__':
  J=[(mk3(*k),'_'.join(k)) for k in itertools.product(LQ,'acb','5',ZZ,'wc')]
  r=run('01023548',SY3,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:900] if z_[0]>9000 else '') for z_ in r][:40]); open(S+'/w99.cpp','w').write(J[r[0][2]][0])
