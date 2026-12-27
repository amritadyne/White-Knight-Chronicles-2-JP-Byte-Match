from alt import *
s=open(S+'/keep/hz_00aa6dcc.cpp').read(); print(s[-330:])
run('00aa6dcc',[re.sub('u64 v = ','s64 v = ',s)]+[re.sub('u64 v = ','s64 v = ',s).replace('(u64)1','(s64)1'),s.replace('u64 v = ','s64 v = ').replace('(u64)*r','(s64)*r')],500)
