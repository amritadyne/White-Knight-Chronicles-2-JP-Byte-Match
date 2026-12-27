from lv import *
for a in (0xdfea98,0xe013ac,0xe015d0,0xe051a8,0xf23324,0xd957cc):
    print('%08x'%a)
    for e in events(a):
        if e[0]=='info' and e[2].get(12,(0,))[0]=='vt': print('   ',{k:(hex(v[1]) ,v[2:]) if v and v[0]=='g' else v for k,v in e[2][12][1].items()},e[2][12][2:])
