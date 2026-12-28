from h1 import *
b=t.replace('typedef u16 E;\n','typedef u16 E;\ntemplate <> inline Bs<u16>::Bs() { T::tidy(this, false, 0); }\n')
if __name__=='__main__': ev([(b,'0')],out='gw2'); show(b,w=170)
