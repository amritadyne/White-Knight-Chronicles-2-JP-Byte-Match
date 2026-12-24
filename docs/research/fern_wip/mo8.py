import mo7
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
F['00b2ad24']=[(k+str(j)+str(e),y) for k,s in O['00b2ad24'] for j,x in enumerate((s.replace('u8 b;','bool b;'),)) for e,y in enumerate((x,x.replace('t->wr == t->rd','t->eq()').replace('int e, g;','int e, g; bool eq() const { return wr == rd; }'),x.replace('t->wr == t->rd','*w_ == *r_').replace('void f(T* t) {','void f(T* t) { u32* w_ = &t->wr; u32* r_ = &t->rd;')))]
if __name__=='__main__': main()
