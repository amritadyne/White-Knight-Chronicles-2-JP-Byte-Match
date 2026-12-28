import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
src=open(S+'/n144.py').read(); src=src[src.index("H=open("):src.index("N='struct Node")]
src=src.replace('extern s8 g_01552a28_[];','struct St_X { u32 z[10]; s8 m_40[8]; }; extern St_X g_01552a28_;').replace('--g_01552a28_[','--g_01552a28_.m_40[').replace("'g_01552a28_[_Stdstr]','g_01552a28_[_Stdstr + 40]'","'fn_00badbb0(this);','fn_00badbb0(this);'")
src=src.replace("('00bae268','D1')","('00bae268','D2')").replace("('00bae118','D2')","('00bae118','D1')")
exec(src)
N='struct Node { Node* n; facet* p; };\nstruct id { u32 v; id(u32 x = 0) : v(x) {} }; '
J=[]
for g in ('Node* g_01552cc0; u32 pad0; id ida; id idb; locale L;','Node* g_01552cc0; id ida; id idb; locale L;','id ida; id idb; locale L;','id idb; id ida; locale L;','locale L; id ida; id idb;','struct Al { Node* h; u32 z; id a, b; locale l; } g_01552cc0;'):
  for u in ('','extern "C" u32 use1() { return ida.v + idb.v + (u32)&L; }'):
    if 'Al' in g: u=''
    J.append((H+N+g+'\n'+u+'\n',(g,u)))
R=run('00bb0db8','_Z41__static_initialization_and_destruction_0ii',J,['-O2']); keep('00bb0db8','_Z41__static_initialization_and_destruction_0ii','u2',R,J)
