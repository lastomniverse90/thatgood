#!/usr/bin/env python3
"""Rekko demo 2 (/thatgood/demo2/): the same app wearing the Blade Runner skin.
usage: build.py IN.html OUT.html   Takes the finished app page, turns glass into metal in its CSS, swaps a few drawings, and adds theme.css + theme.js"""
import re,sys,os
H=os.path.dirname(os.path.abspath(__file__)); s=open(sys.argv[1],encoding='utf-8').read()
def R(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# saves under its own keys, so it never touches the main app or the first demo
R('if(!/\\/demo\\//.test(location.pathname))return;','if(!/\\/demo2\\//.test(location.pathname)&&!window.D2T)return;'); R('?"demo:"+x:x','?"demo2:"+x:x')
R('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">','<link rel="preload" href="a/mm.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="a/navs_n.webp" as="image"><link rel="preload" href="a/dial_n.webp" as="image">')
s=re.sub(r'(<meta name="apple-mobile-web-app-title" content=")[^"]*',r'\1Rekko 2',s)
# css: no blur anywhere, square-shouldered corners
def css(m):
    c=m.group(2); c=re.sub(r'(?:-webkit-)?backdrop-filter:[^;}]*;?','',c); c=re.sub(r'border-radius:999px','border-radius:var(--rr)',c)
    c=re.sub(r'border-radius:(1[4-9]|2\d|3\d)px(?=[;}!])',lambda q:'border-radius:var(--rl)' if int(q.group(1))>17 else 'border-radius:var(--rm)',c); return m.group(1)+c+'</style>'
s,n=re.subn(r'(<style[^>]*>)(.*?)</style>',css,s,flags=re.S); assert n>=1
exec(open(os.path.join(H,'patch.py'),encoding='utf-8').read())
i=s.index('</head>'); s=s[:i]+'<style id="d2">'+open(os.path.join(H,'theme.css'),encoding='utf-8').read()+open(os.path.join(H,'deck.css'),encoding='utf-8').read()+'</style>\n'+s[i:]
R('<main id="view"','<div id="plate" aria-hidden="true"></div>\n<main id="view"')
R('\n}\n</script>\n<script>\nwindow.THATGOOD_BUILD','\n'+open(os.path.join(H,'theme.js'),encoding='utf-8').read()+'\n}\n</script>\n<script>\nwindow.THATGOOD_BUILD')
open(sys.argv[2],'w',encoding='utf-8').write(s); print(os.path.basename(sys.argv[2]),len(s))
