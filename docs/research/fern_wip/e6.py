S='/tmp/claude-0/s/551377546439/scratchpad/'
t=open(S+'p27.py').read()
def rp(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
rp("struct attach { union { u16 slot; u32 all; }; u32 id; attach() {} attach(int) { all = 0; id = 0; } attach(int, int) { id = 0; all = 0; } };","union attach { struct { u16 slot; u32 id; }; u32 w[2]; attach() {} attach(int) { w[0] = 0; w[1] = 0; } attach(int, int) { w[1] = 0; w[0] = 0; } };")
rp("'attach m; m.id = 0; m.all = 0;','attach m; m.all = 0; m.id = 0;','attach m; m.all = m.id = 0;'","'attach m; m.w[0] = m.w[1] = 0;','attach m; for (int i = 0; i < 2; i++) m.w[i] = 0;'")
rp("'__builtin_altivec_stvx(__builtin_altivec_lvx(0, (int*)&d), 320, (int*)m);')","'__builtin_altivec_stvx((__vector signed int)d.v, 320, (int*)m);')")
i=t.index("for x in ('flag_info* f = (flag_info*)g_res.info;"); 
t=t[:i]+"for gg in ('','game_globals* g = &g_res;') "+t[i:]
rp("    char* m = (char*)g_res.set->f_8;\n","    '''+gg+'''\n    char* m = (char*)g_res.set->f_8;\n")
rp("E['005047f0']=[x.replace(","E['005047f0']=[(re.sub(r'(?<=g = &g_res;)(.*)',lambda m:m[1].replace('g_res.','g->'),x,flags=re.S) if 'g = &g_res;' in x else x).replace(")
open(S+'p27.py','w').write(t)
