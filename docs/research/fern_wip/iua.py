from iu2 import *
s=open(S+'/hp/iu8.cpp').read(); init('00e7ca30',s)
s1=s.replace('rs(k < c2 ? c2 : k, sizeof(T))','rsf(this, k < c2 ? c2 : k, sizeof(T))')
s2=s1.replace('struct Ar : AB {','struct Ar { void rm(int s) __asm__("fn_00c86620");')
s3=s.replace('struct Ar : AB {','struct Ar { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700");')
J=[(s2,'nobase-f'),(s3,'nobase-m')]
hd=s[s.index('  Ck* src = '):s.index('  for (;;)')]
inn=['char* in = src->bg();','char* end = src->en();','int rd = 1, wr = 0;','Ck* sp = 0;','char* beg = dst->bg();','char* out = beg;']
hs=['  Ck* src = ch[0]; char* end = src->en(); Ck* dst = nk(); char* in = src->bg(); char* out = dst->bg(); int rd = 1; int wr = 0; Ck* sp = 0; char* beg = out;\n','  Ck* src = ch[0]; char* in = src->bg(); char* end = src->en(); Ck* dst = nk(); char* out = dst->bg(); int rd = 1; int wr = 0; Ck* sp = 0; char* beg = out;\n','  Ck* src = ch[0]; char* in = src->bg(); char* end = src->en(); int rd = 1; int wr = 0; Ck* sp = 0; Ck* dst = nk(); char* beg = dst->bg(); char* out = beg;\n','  int wr = 0; int rd = 0; Ck* sp = 0; Ck* src = ch[rd++]; char* in = src->bg(); char* end = src->en(); Ck* dst = nk(); char* beg = dst->bg(); char* out = beg;\n']
for x,n in ((s,'s'),(s2,'nf'),(s3,'nm')):
  for i,h in enumerate(hs): J.append((x.replace(hd,h),(n,i)))
  y=x.replace('Wa w = *a;','Wa w; w = *a;'); J.append((y,n+'w'))
  y=x.replace(' const Wa* a)',' const Wa& a_)').replace('Wa w = *a;','Wa w(a_);'); J.append((y,n+'wr'))
  y=x.replace('struct Wa { u32 w[8]; };','struct Wa { u32 a, b, c, d, e, f, g, h; };'); J.append((y,n+'wf'))
ev(J,out='hp/iua',top=8); r=open(S+'/hp/iua.cpp').read(); show(r,w=170); raw(r,n=0,m=40)
