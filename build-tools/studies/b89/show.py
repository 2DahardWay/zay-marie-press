import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kjvlib as K
for ref in sys.argv[1:]:
    print('##',ref)
    for k in K.parse(ref): print('  %s %d:%d %s'%(k[0],k[1],k[2],K.V[k]))
