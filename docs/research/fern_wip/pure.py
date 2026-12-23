import re
def pure(s):
    s=re.sub(r'(fn_00bc97a0\((?:const char\*, const char\*|void\*, void\*)\))(?: throw\(\))?;',r'\1 throw() __attribute__((pure));',s)
    s=re.sub(r'(fn_00bc8710\((?:const char\*|const void\*|void\*)\))(?: throw\(\))?;',r'\1 throw() __attribute__((pure));',s)
    return s
