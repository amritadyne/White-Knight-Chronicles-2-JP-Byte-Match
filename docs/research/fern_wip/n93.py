from n87 import *
t=['*(void***)%s = %s;','*(void**)%s = (void*)%s;','*(u32*)%s = (u32)%s;']
V=[]
t=t+['*(const void**)%s = %s;','*(int*)%s = (int)%s;','*(void* const**)%s = (void* const*)%s;']
HT=['unsigned long long h = (u32)this;','long long h = (u32)this;','u32 h = (u32)this;']
W_=['(u32)h','(int)h','h']
for ht,hw in ((HT[0],'(u32)h'),(HT[1],'(u32)h'),(HT[2],'h')):
 for a in t:
  for b in t:
   for c in t:
     A='struct A : L { ~A() { %s %s clear(); } };\n'%(ht,a%(hw,'g_A'))
     V.append(A+'struct M : A { ~M() { %s } };\nextern "C" void FN(M* b) { %s b->M::~M(); _ZdlPv(b); }\n'%(b%('this','g_M'),c%('b','g_B')))
print(len(V)); tryall('00bcf5ec',V,'0137bc18','0137bce8','0137bbd8')
