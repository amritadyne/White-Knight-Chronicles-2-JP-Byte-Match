from gg import *
x=g('00dd0e58').replace("CB+'","CB.replace('@{tc}','@{tc} Tf(const Tf& o) { hkV* d = c; const hkV* s = o.c; hkV x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; }')+'")
x=opt(x,'tc',['Tf() {}']); print(x)
