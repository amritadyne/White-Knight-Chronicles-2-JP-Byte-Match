import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n511; from n511 import *
for k in list(LP):
  LP[k]=LP[k].replace('*out++ = key; c_++;','out[c_] = key; c_++;'); LP[k+'2']=LP[k].replace('out[c_] = key; c_++; if (c_ >= max)','out[c_] = key; if (++c_ >= max)'); LP[k+'3']=LP[k].replace('out[c_] = key; c_++; if (c_ >= max)','out[c_++] = key; if (max <= c_)')
if __name__=='__main__':
  J=[(mk(*k),'_'.join(k)) for k in itertools.product('x','b',LP,E,G,C_)]
  r=run('01023548',SY3,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:900] if z_[0]>9000 else '') for z_ in r][:22]); open(S+'/w98.cpp','w').write(J[r[0][2]][0])
