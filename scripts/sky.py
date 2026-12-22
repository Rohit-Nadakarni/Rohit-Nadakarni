import os,json,random,urllib.request
repo=os.environ.get('GITHUB_REPOSITORY'); users=[]
if repo:
    q=urllib.request.Request(f'https://api.github.com/repos/{repo}/issues?state=all&per_page=100',headers={'Authorization':'Bearer '+os.environ['GH_TOKEN']})
    for i in json.load(urllib.request.urlopen(q)):
        u=i['user']['login']
        if i['title']=='Add my star' and 'pull_request' not in i and u not in users: users.append(u)
users=users[:40][::-1]
slots=[(c,r) for r in range(5) for c in range(8)]; random.Random(7).shuffle(slots)
pts=[]; body=''
for u,(c,r) in zip(users,slots):
    g=random.Random(u); x=70+c*122+g.randint(-22,22); y=40+r*56+g.randint(-10,10); pts.append(f'{x},{y}')
    body+=f'<g transform="translate({x} {y})"><path d="M0-10Q1-1 10 0Q1 1 0 10Q-1 1-10 0Q-1-1 0-10Z" fill="#f5d0fe"><animate attributeName="opacity" values="1;.35;1" dur="{g.uniform(2,5):.1f}s" repeatCount="indefinite"/></path><text y="24" text-anchor="middle" fill="#c4b5fd" font-size="12">{u[:15]}</text></g>'
if not users:
    body='<circle cx="500" cy="130" r="5" fill="#f5d0fe"><animate attributeName="r" values="3;10;3" dur="2.5s" repeatCount="indefinite"/></circle><text x="500" y="180" text-anchor="middle" fill="#ddd6fe" font-size="20">The sky is empty. Be the first star.</text>'
open('assets/sky.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 320" font-family="Segoe UI,system-ui,sans-serif"><defs><linearGradient id="n" x2="0" y2="1"><stop stop-color="#0d0820"/><stop offset="1" stop-color="#3b0764"/></linearGradient></defs><rect width="1000" height="320" rx="22" fill="url(#n)"/><polyline points="{" ".join(pts)}" fill="none" stroke="#a855f7" stroke-opacity=".3"/>{body}<path d="M0 0l-70-28" stroke="#fff" stroke-width="2" opacity="0"><animateTransform attributeName="transform" type="translate" values="200 40;620 208;620 208" keyTimes="0;.15;1" dur="7s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.05;.15;1" dur="7s" repeatCount="indefinite"/></path></svg>')
