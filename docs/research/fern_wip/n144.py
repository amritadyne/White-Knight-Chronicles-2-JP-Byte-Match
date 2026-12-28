import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
H=open('src/game/auto_01024e20_sbdtor.cpp').read(); H=H[:H.index('struct _Mutex {')]
J=[]
D='extern "C" void fn_00badbb0(void*)TH; extern s8 g_01552a28_[];\n'
for th in ('',' throw()'):
 for d in ('if (_Stdstr && 0 < --g_01552a28_[_Stdstr]) return; fn_00badbb0(this); delete _Ploc;','if (_Stdstr == 0 || --g_01552a28_[_Stdstr] <= 0) { fn_00badbb0(this); delete _Ploc; }','if (_Stdstr != 0 && --g_01552a28_[_Stdstr] > 0) return; tidy(); delete _Ploc;','cl(this);'):
  for q in (' throw()',''):
   for md in (0,1):
    T='struct ios_base_X { int _Stdstr; u32 z[7]; locale* _Ploc; void tidy() { fn_00badbb0(this); } static void cl(ios_base_X* p) { if (p->_Stdstr && 0 < --g_01552a28_[p->_Stdstr]) return; fn_00badbb0(p); delete p->_Ploc; } virtual ~ios_base_X()%s; static void operator delete(void* p) { fn_00bada68(p); } };\nios_base_X::~ios_base_X()%s { %s }\n'%(q,q,d)
    if md: T=T.replace('g_01552a28_[_Stdstr]','g_01552a28_[_Stdstr + 40]').replace('g_01552a28_[p->_Stdstr]','g_01552a28_[p->_Stdstr + 40]')
    J.append((H+(D.replace('TH',th)+T).replace('_X','_00badf98'),(th,d,q,md)))
for a,s in (('00badf98','D0'),('00bae268','D1'),('00bae118','D2')):
  sy='_ZN17ios_base_00badf98%sEv'%s; R=run(a,sy,J,['-O2']); keep(a,sy,'u2',R,J)
N='struct Node { Node* n; facet* p; Node(Node* a, facet* b) : n(a), p(b) {} ~Node() DT { delete p->_Decref(); } static void operator delete(void* p) { fn_00bada68(p); } static void* operator new(__SIZE_TYPE__ n) NT __asm__("fn_00b900b0"); };\nextern Node* g_01552cc0_; extern "C" int fn_00bb3234(void (*)()) TT; extern "C" void fn_00bb0c8c();\n'
J=[]; K=[]
for dt in ('','throw()'):
  for b in ('_Lockit k(0); while (g_01552cc0_) { Node* n = g_01552cc0_; g_01552cc0_ = n->n; delete n; }','_Lockit k(0); while (g_01552cc0_ != 0) { Node* n = g_01552cc0_; g_01552cc0_ = g_01552cc0_->n; delete n; }','_Lockit k(0); for (Node* n; (n = g_01552cc0_) != 0; ) { g_01552cc0_ = n->n; delete n; }'):
    J.append((H+N.replace('DT',dt).replace('NT','').replace('TT','')+'extern "C" void fn_00bb0c8c() { %s }\n'%b,(dt,b)))
R=run('00bb0c8c','fn_00bb0c8c',J,['-O2']); keep('00bb0c8c','fn_00bb0c8c','u2',R,J)
for nt in ('','throw()'):
 for tt in ('','throw()'):
  for b in ('if (g_01552cc0_ == 0) fn_00bb3234(&fn_00bb0c8c); g_01552cc0_ = new Node(g_01552cc0_, p);','if (g_01552cc0_ == 0) fn_00bb3234(&fn_00bb0c8c); Node* n = new Node(g_01552cc0_, p); if (n) g_01552cc0_ = n;'):
   K.append((H+N.replace('DT','').replace('NT',nt).replace('TT',tt)+'extern "C" void fn_00bb0aa8(facet* p) { %s }\n'%b,(nt,tt,b)))
R=run('00bb0aa8','fn_00bb0aa8',K,['-O2']); keep('00bb0aa8','fn_00bb0aa8','u2',R,K)
