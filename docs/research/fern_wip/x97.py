from alt2 import R
import re,os
S=os.environ['S']
t=open(S+'/keep/hj_00d14500.cpp').read()
v=re.search(r'virtual void s6\(\); *virtual void s7\(\); *',t).group(0)
R('00d14500',[(v,['']),
('Rs Rc::sp(Rc* p) {',['Rs Rc::sp(Rc* p) { Rc* const h = this;','Rs Rc::sp(Rc* p) { Rc* h = this;']),
('ix(a, this)',['ix(a, h)']),('pushBack(this)',['pushBack(h)']),('if (r == this)',['if (r == h)']),
],show=900)
