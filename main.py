import json,os,re
w=lambda s:re.findall(r'\w+',s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
T={'happy':'yay, lovely news, tell me more','sad':'so sorry, I am here with you','tired':'time to rest, put your feet up','anxious':'breathe slowly, you are safe','angry':'so unfair, go ahead and vent','excited':'woohoo, thrilling news','lonely':'I am beside you, not alone','bored':'how about a quick game'}
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
i=os.listdir(I)[0]
a,b,h,m=json.load(open(I+'/'+i,encoding='utf8')).values()
u=[x[6:]for x in h if x[0]=='u'];p=[x[11:]for x in h if x[0]=='c']
g={x.lower()for x in w(m)if len(x)>2}
r=[]
for l in u:
 if{x.lower()for x in w(l)if len(x)>2}&g:r+=n(l)
r=[*dict.fromkeys(r)]
t=', I remember '+' and '.join(r)if r else''
q=' '.join(x.lower()for x in w(p[-1]))if p else''
for e in['',', truly']:
 s=a+', '+T[b]+t+e+'.'
 if' '.join(x.lower()for x in w(s))!=q:break
open(O+'/'+i[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':[*dict.fromkeys(n(m))][:10]}))
