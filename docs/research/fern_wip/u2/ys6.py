from alt import *
s=src('00ac076c'); V=[]
D='struct Da { char z[328]; char m_328[40]; char m_368[24]; u32 m_392; Sl m_396[3]; };'; assert D in s
body='g_0141c5d8_.m_8->v4(e->m_0, p->m_392 | 0x10640100, 0, 0);'
def mk(at,use,fl='for (int i = 0; i < 3; i++) {',z='e->m_20 = 0; e->m_0 = 0;'):
  t=s.replace(D,D[:-3]+' '+at+' };')
  return re.sub(r'\nvoid f\(.*',lambda m:'\nvoid f(Da* p) { fn_00adfe40(p->m_328); %s %s if (e->m_0) %s %s } fn_00adfd88(p->m_328); }'%(fl,use,body,z),t)
V+=[mk('Sl* at(int i) { return &m_396[i]; }','Sl* e = p->at(i);'),mk('','Sl* e = (Sl*)(i * 32 + (char*)p + 396);'),mk('','Sl* e = (Sl*)((char*)p->m_396 + i * 32);'),mk('Sl& at(int i) { return m_396[i]; }','Sl& e = p->at(i);').replace('e->','e.')]
V+=[mk('','Dx* e = (Dx*)(i * 32 + (u32)p);').replace('e->m_0','e->x.m_0').replace('e->m_20','e->x.m_20').replace('\nvoid f','\nstruct Dx { char z[396]; Sl x; };\nvoid f')]
V+=[mk('','Dx* e = (Dx*)(i + (u32)p);','for (int i = 0; i != 96; i += 32) {').replace('e->m_0','e->x.m_0').replace('e->m_20','e->x.m_20').replace('\nvoid f','\nstruct Dx { char z[396]; Sl x; };\nvoid f')]
V+=[s.replace('struct Sl { void* m_0; int m_4; int m_8; int m_12; u8 m_16; int m_20, m_24, m_28; };','struct Ky { u8 m_16; int m_20, m_24, m_28; }; struct Sl { void* m_0; int m_4; int m_8; int m_12; Ky q; };').replace('m_20 = 0','q.m_20 = 0')]
run('00ac076c',V,500)
