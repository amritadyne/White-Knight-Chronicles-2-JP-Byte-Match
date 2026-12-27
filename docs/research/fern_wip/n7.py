import re
from hj import *
src=open(S+'/keep/hj_00d91960.cpp').read()
import ast
t=open(S+'/n6.py').read(); LL=ast.literal_eval(re.search(r'^LL=(\[.*?\])$',t,re.S|re.M)[1])
k=src.index('static float cal()'); 
R=[]
for l in LL:
    m=re.search(r'static void ini\(\).*?virtual void s3',src,re.S)
    if not m: print('no'); break
    a='static void ini() { if (g_x < 0.0f) { '+l+' } }'
    b='static void ini() { if (g_x < 0.0f) g_x = cal(); } static float cal() { '+l.replace('g_x = 0; return;','return 0;').replace('g_x = 1.0f - x; return;','return 1.0f - x;').replace('g_x = ','return ')+' }'
    for x in (a,b): R.append(src[:m.start()]+x+' Cy(hkFinishLoadedObjectFlag f); virtual void s3'+src[m.end():])
r,D=bat.score('00d91960',R,fl=FL); print(r)
i=min((i for i in range(len(r)) if i//2 in (0,1,2)),key=lambda i:r[i]); print(i,R[i][-900:]); bat.show('00d91960',D[i],1500)
