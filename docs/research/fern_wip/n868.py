import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n863 import *
IS="      gs.insert(o -= *q, 1, ',');\n"
X={'0':R(),
'lab':R((IS,"      lb: __asm__ volatile(\"\" : : \"i\"(&&lb));\n"+IS)),
'lab2':R((IS,"      lb: { static void* const lt = &&lb; (void)lt; }\n"+IS)),
'try':R((IS,"      try { gs.insert(o -= *q, 1, ','); } catch (...) { throw; }\n")),
'vol':R((IS,"      __asm__ volatile(\"\");\n"+IS)),
}
if __name__=='__main__':
  J=[(fp(J0,0,lambda t:X[x](V['psg'](t))),x) for x in X]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
