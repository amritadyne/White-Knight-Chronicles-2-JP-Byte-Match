from hv1 import *; import gmk
t=H()+'''
struct Ls { void* m_0; virtual void l0(); };
'''
print(t[:200])
for l in open(S+'/hist16.md').read().split('\n')[:3]: print(l[:200])
