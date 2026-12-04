import sys,os,json,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=re.compile(r'[^\W_]+')
F=W.findall
N=lambda s:[x for x in F(s)if x!='I'and x[0].isupper()]
a=sys.argv[1]if len(sys.argv)>1 else'/input/'+[f for f in os.listdir('/input')if f.endswith('.in')][0]
d=json.loads(open(a,'rb').read())
if not isinstance(d,dict):raise SystemExit('bad case')
m=str(d.get('message',''));h=[x for x in d.get('history')or[]if isinstance(x,str)];n=str(d.get('name','friend'))
w={x.lower()for x in F(m)if len(x)>2}
r=[]
for l in[x[6:]for x in h if x.startswith('user: ')]:
 if any(y.lower()in w for y in F(l)if len(y)>2):r+=[y for y in N(l)if y not in r]
p='Oh '+n+', '+M.get(d.get('mood'),'warm')+'.'+(' I remember '+', '.join(r)+'.'if r else'')
c=[x[11:]for x in h if x.startswith('companion: ')]
if c and[x.lower()for x in F(p)]==[x.lower()for x in F(c[-1])]:p+=' truly'
o=a.replace('/input/','/output/')[:-3]+'.out'
os.makedirs(os.path.dirname(o)or'.',exist_ok=True)
open(o,'wb').write((json.dumps({'reply':p,'remember':N(m)})+'\n').encode())
