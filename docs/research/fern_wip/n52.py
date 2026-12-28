import os,itertools,swd,bat
S=os.environ['S']; n=0
def t(a,sy,x):
    global n; n+=1
    q=swd.compf(sy,n,x,['-O2']); return bat.sc(bat.target(a),q[1]) if q!='x' else 9999
s=open(S+'/ty/00b48040_001.cpp').read(); R=[]
for ty in ('u32','int','u16','s16','const u32','volatile u32'):
  for m in ('mp(u32 v)','mp(int v)','mp(u16 v)','mp(u8 v)'):
    for w in (0,1): 
        x=s.replace('u16 y =',ty+' y =').replace('mp(u32 v)',m)
        if w: x=x.replace('u32 x =','u16 x =')
        R.append((t('00b48040','_Z1fP2Txjjj',x),ty,m,w,x))
R.sort(); print([r[:4] for r in R[:4]])
if R[0][0]==0: open(S+'/ty/00b48040_000.cpp','w').write(R[0][4])
s=open(S+'/ty/00a5c38c_002.cpp').read(); R=[]
for h in ('u32 h__ = (u32)k;','u32 h__ = (u32)k; long q = (long)k;','unsigned long h__ = (unsigned long)k;','long h__ = (long)k;'):
  for k in ('void* k = g_','unsigned long k = g_','unsigned long k = (unsigned long)g_','long long k = g_'):
    for r in ('void* (*m_40)(u32)','unsigned long (*m_40)(u32)','long long (*m_40)(u32)','int (*m_40)(u32)'):
      for c in ('if (((void*)h__) == 0)','if (h__ == 0)','if (k == 0)','if (q == 0)'):
        for u in ('s.a = ((void*)h__);','s.a = (void*)k;'):
          x=s.replace('u32 h__ = (u32)k;',h).replace('void* k = g_',k).replace('void* (*m_40)(u32)',r).replace('if (((void*)h__) == 0)',c).replace('s.a = ((void*)h__);',u)
          R.append((t('00a5c38c','_Z1fP1P',x),h,k,r,c,u,x))
R.sort(); print([r[:6] for r in R[:4]])
if R[0][0]==0: open(S+'/ty/00a5c38c_000.cpp','w').write(R[0][6])
