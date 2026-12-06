import json,sys,re
W=re.compile(r'\w+').findall
def N(s):return[w for w in W(s)if w!='I'and w[0].isupper()]
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
S=['%s! i am right here, my dear.','%s, my dear, i am listening.','%s! tell me everything, my dear.']
for l in sys.stdin:
 try:
  d=json.loads(l)
  n=d.get('name')or'friend'
  m=d.get('mood')or'happy'
  g=d.get('message')or''
  h=d.get('history')or[]
  u=[x[6:]for x in h if x[:6]=='user: ']
  c=[x[11:]for x in h if x[:11]=='companion: ']
  w={x.lower()for x in W(g)if len(x)>=3}
  b=[x for x in u if any(len(y)>=3and y.lower()in w for y in W(x))]
  r=sorted(set(y for x in b for y in N(x)))
  v=sum(map(ord,g+''.join(h)))%3
  s=' i remember '+' and '.join(r)+'.'if r else''
  t='oh '+n+', '+S[v]%M[m]+s
  if c and[x.lower()for x in W(t)]==[x.lower()for x in W(c[-1])]:t='oh '+n+', '+S[v-2]%M[m]+s
  e=['mentioned '+y for y in sorted(set(N(g)))][:10]
  print(json.dumps({'reply':t,'remember':e}))
 except:print('{"reply":"oh friend, i am here for you, always.","remember":[]}')
