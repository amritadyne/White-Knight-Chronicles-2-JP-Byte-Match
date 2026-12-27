from alt import *
s=open(S+'/keep/hz_00adfa50.cpp').read()
t=re.sub(r'o->b = 0; (o->a\[0\] = 0;.*?o->a\[7\] = 0;)',r'\1 o->b = 0;',s)
run('00adfa50',[t],400)
