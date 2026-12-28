import os; S=os.environ['S']; from kp import *
s=open(S+'/w9.cpp').read(); c='{ tidy(); delete loc; }'; assert c in s
X='extern "C" void fn_00badbb0(%s);\n'
J=[(s.replace('struct Lk_',X%t+'struct Lk_',1).replace(c,'{ fn_00badbb0(%s); delete loc; }'%a),n) for n,(t,a) in enumerate([('u32','(u32)this'),('void*','(void*)(u32)this'),('int','(int)this'),('Ib_00bae268*','this'),('u32','(u32)(void*)this')])]
J=[(j[0].replace('Ib_00bae268*);','struct Ib_00bae268*);'),j[1]) for j in J]
J.append((s.replace(c,'{ Ib_00bae268* q = this; q->tidy(); delete loc; }'),10)); J.append((s.replace(c,'{ ((Ib_00bae268*)(u32)this)->tidy(); delete loc; }'),11))
J.append((s.replace('void tidy() __asm__','static void tidy(Ib_00bae268*) __asm__').replace('void tidy()  __asm__','static void tidy(Ib_00bae268*) __asm__').replace(c,'{ tidy(this); delete loc; }'),12))
J.append((s.replace('struct Ib_00bae268 {','template <class D> struct Bx { void tidy() __asm__("fn_00badbb0"); };\nstruct Ib_00bae268 : Bx<int> {',1).replace('void tidy() __asm__("fn_00badbb0"); };\nextern','};\nextern'),13))
J.append((s.replace('struct Ib_00bae268 {','struct Bx { int v; void tidy() __asm__("fn_00badbb0"); };\nstruct Ib_00bae268 {',1).replace(c,'{ ((Bx*)this)->tidy(); delete loc; }'),14))
R=run('00bae268','_ZN11Ib_00bae268D1Ev',J,['-O2']); print([(x[0],J[x[2]][1],x[1] if x[0]>9000 else '') for x in R][:10]); open(S+'/w10.cpp','w').write(J[R[0][2]][0])
