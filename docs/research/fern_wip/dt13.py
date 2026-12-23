import dtt
from dt9 import *
Z='struct Z_ { ~Z_() {} };\n'
b1=R12+BK(1,12)
W={
'ref-base':Z+b1.replace('struct Ref {','struct Ref : Z_ {'),
'bk-dtor':b1.replace('It e[1];','It e[1]; ~Bk() {}'),
'bk-base':Z+b1.replace('struct Bk {','struct Bk : Z_ {'),
'it-base':Z+b1.replace('struct It {','struct It : Z_ {'),
'arr-base':Z+b1.replace('struct Arr {','struct Arr : Z_ {'),
'it-dtor':b1.replace('Arr a; }','Arr a; ~It() {} }'),
'D-base':b1,'D-2':b1}
for k,h in W.items():
    d='struct D { Ref r; ~D(); };\nD::~D() {}\n'
    if k=='D-base': h=Z+h; d='struct D : Z_ { Ref r; ~D(); };\nD::~D() {}\n'
    if k=='D-2': d='struct D { Ref r; ~D(); };\nD::~D() { r.free(); }\n'
    print(k,end=' '); D('0052f048',h+d,D1)
