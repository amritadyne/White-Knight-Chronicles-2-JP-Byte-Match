import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n486; from n486 import *
b2=[t for t,k in n486.J if k=='g6'][0]
print([l for l in b2.split('\n') if 'for (int i' in l or 'void un' in l or 'key()' in l])
M={'m0':[], 'ms':[('extern const VU g_mask[];','struct Mk { VU m[16]; }; extern const Mk g_mask;'),('g_mask[14]','g_mask.m[14]')],
 'mc':[('g_mask[14]','*(&g_mask[0] + 14)')],'mo':[('for (int i = 0; i < k; i++) {','const VU msk = g_mask[14]; for (int i = 0; i < k; i++) {'),('vec_or(m, g_mask[14])','vec_or(m, msk)')],
 'mq':[('extern const VU g_mask[];','extern const struct Mq { VU q; } g_mask[];'),('g_mask[14]','g_mask[14].q')]}
I={'i0':[],'ip':[('for (int i = 0; i < k; i++) {','for (int i = 0; i < k; i++, r++) {'),('r[i].un(','r->un(')],'iw':[('int k = n.cnt; const Pr* r = p + n.w;','const Pr* r = p + n.w; int k = n.cnt;')],'ix':[('const Pr* r = p + n.w;','p += n.w;'),('r[i].un(','p[i].un(')],'iy':[('const Pr* r = p + n.w;',''),('r[i].un(','p[n.w + i].un(')]}
K={'k0':[],'kv':[('u32 key;','u32 key;'),('return (u32)kh << 16 | kl;','return ((u32)kh << 16) + kl;')],'kp':[('return (u32)kh << 16 | kl;','const u16* z = &kh; return (u32)z[0] << 16 | z[4];')],
 'kr':[('u32 key; V mn','V mn'),('un(u32& key, ','un2('),('inline void un2','inline u32 un2'),('r[i].un(key, ','u32 key = r[i].un2('),('key = this->key();','u32 kk = this->key();')],
 'kz':[('(u32)kh << 16 | kl','kl | (u32)kh << 16')],'ke':[('u32 key; V mn','V mn'),('r[i].un(key, ','u32 key = r[i].key(); r[i].un(key, ')]}
J=[]
def ap(t,L):
  for u,w in L:
    if u not in t: return None
    t=t.replace(u,w)
  return t
for (mn,m),(i_,i),(kn,k) in itertools.product(M.items(),I.items(),K.items()):
  t=b2
  for L in (m,k,i):
    if t: t=ap(t,L)
  if t:
    if kn=='kr': t=re.sub(r'(inline u32 un2.*?) \}\n',lambda q:q.group(1)+' return kk; }\n',t,count=1,flags=re.S)
    J.append((t,mn+i_+kn))
if __name__=='__main__':
  r=run('01022dc8',SY,J,HK); print([(z[0],J[z[2]][1],z[1][:100] if z[0]>9000 else '') for z in r][:20]); open(S+'/w82.cpp','w').write(J[r[0][2]][0])
