"""Demo 3: the same app in the "dusk" layout. Text changes to the page's own code; colors and shapes are in skin.css, the few extra taps in skin.js."""
import os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
REV = 1  # raise when only the skin changes, so phones pick it up


def skin(s):
    def R(a, b, n=1):
        nonlocal s
        if s.count(a) != n:
            sys.exit(f"demo3: expected {n}, found {s.count(a)} of: {a[:110]}")
        s = s.replace(a, b)

    # it is a demo like /demo/, and always starts from the dark base; the base picked for the other builds is left as saved
    R('const DEMO = /\\/demo\\//.test(location.pathname)', 'const DEMO = true')
    R('h.dataset.base=l.base||"black";h.dataset.acc', 'h.dataset.base="black";let d3="color";try{d3=localStorage.getItem("thatgood-d3bg")||d3}catch(e){}h.dataset.d3=d3;h.dataset.acc')
    R('h.dataset.base = l.base || "black"; h.dataset.acc', 'h.dataset.base = "black"; h.dataset.acc')
    R('void h.offsetWidth; h.dataset.base = l.base; h.dataset.acc = l.acc;', 'void h.offsetWidth; h.dataset.base = "black"; h.dataset.acc = l.acc;')
    R('if (h.dataset.led !== "acc") delete l.acc;\n  try {', 'if (h.dataset.led !== "acc") delete l.acc; l.base = d3base();\n  try {')
    R('JSON.stringify({ base: lookNow().base })', 'JSON.stringify({ base: d3base() })')
    R('const lookNow = () =>', 'const d3base = () => { try { return JSON.parse(localStorage.getItem("thatgood-look") || "{}").base || "black"; } catch { return "black"; } };\nconst lookNow = () =>')
    R('<h4>Base</h4><div class="lkrow">${row(LOOKB, "lkb", l.base)}</div>', '<h4>Background</h4><div class="lkrow d3row">${[["color", "Color"], ["black", "Black"]].map(([v, n]) => { const on = document.documentElement.dataset.d3 === v; return `<button data-d3bg="${v}" class="${on ? "on" : ""}" aria-pressed="${on}"><i class="d3i ${v}"></i>${n}</button>`; }).join("")}</div>')
    # header: a round button on each side, the name in the middle. Feedback is at the foot of every FAQ tab
    a = s.index('<span class="wmr">${DEMO ?'); b = s.index('<button class="cwheel" id="cwheel"', a); e = s.index('${fqTip()}</span></div>', b)
    faq, wheel = '<button class="hdb faqb" id="faqopen" aria-label="FAQ" aria-haspopup="dialog">${FQM}</button>', s[b:e]
    assert faq in s[a:b]
    s = s[:a] + wheel + s[e + len('${fqTip()}</span>'):]
    R('<div class="wmrow"><h1 class="wordmark"', '<div class="wmrow"><span class="wmr">' + faq + '${fqTip()}</span><h1 class="wordmark"')
    R('"Tap the ? or speech bubble on Home."', '"Tap the ? at the top of Home."')
    R('Tap the speech bubble at the top of Home. It goes straight to the developer.', 'Use the feedback button at the bottom of this page. It goes straight to the developer.')
    # Home: date, then The Big 3
    a = s.index('<p class="b3k">${look == null'); b = s.index('</h2>', a) + 5
    s = s[:a] + '<p class="b3k">${look == null ? "" : "Looking back · "}${esc(sayDay(on, { weekday: "long", month: "long", day: "numeric", year: dateOf(on).getFullYear() !== dateOf(d).getFullYear() ? "numeric" : undefined }))}</p>\n  <h2 class="b3h">The Big 3</h2>' + s[b:]
    # the thumbs leave the cards; a set of round buttons per album sits on the dome, and the one for the card in the middle shows
    a = s.index('<div class="csth">'); b = s.index('</div></div></article>`; }).join("")}</div>', a)
    s = s[:a] + s[b + len('</div>'):]
    R('<div class="cdots" aria-hidden="true" title="Hold and slide">', '<div class="dkw"><div class="cdots" aria-hidden="true" title="Hold and slide">')
    R('<i class="${MEDAL[i]} ${i ? "" : "on"}"></i>`).join("")}</div>\n`; };', '<i class="${MEDAL[i]} ${i ? "" : "on"}"></i>`).join("")}</div><div class="dkgs">${list.slice(0, 3).map(a => { const n = !!S.nope?.[a.k], y = !!S.yep?.[a.k], l = !!mine(a).later; return `<div class="dkg" role="group" aria-label="${esc(a.title)}"><button class="dkb csno${n ? " on" : ""}" data-nope="${esc(a.k)}" aria-pressed="${n}" aria-label="Not for me"><i>${TDN}</i><b>Less</b></button><button class="dkb dkl${l ? " on" : ""}" data-hlater="${esc(a.k)}" aria-pressed="${l}" aria-label="Listen list"><i>${DKCK}</i><b>Listen list</b></button><button class="dkb csno csup${y ? " on" : ""}" data-yep="${esc(a.k)}" aria-pressed="${y}" aria-label="I like this"><i>${TUP}</i><b>More</b></button></div>`; }).join("")}</div></div>\n`; };')
    R('const stack3 = list => {', 'const DKCK = `<svg class="dka" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/><path d="M12 7v5l4 2"/></svg><svg class="dkk" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>`;\nconst stack3 = list => {')
    R('.cdots i").forEach((d, i) => d.classList.toggle("on", i === n)); };', '.cdots i").forEach((d, i) => d.classList.toggle("on", i === n)); c.parentElement.querySelectorAll(".dkg").forEach((d, i) => d.classList.toggle("cur", i === n)); };')
    R('list.slice(0, 3).map(a => { const n = !!S.nope', 'list.slice(0, 3).map((a, gi) => { const n = !!S.nope')
    R('return `<div class="dkg" role', 'return `<div class="dkg${gi ? "" : " cur"}" role')
    a = s.index('    <p class="wzl1">Background</p>'); s = s[:a] + s[s.index('\n', a) + 1:]
    # album card: listen list, music app and listened are round; the rest is one slim row. All of it stays in .llrow, so the card's own sizing and motion carry it along
    log = s[s.index('<button class="logmini ${m.logged ? "on" : ""}" id="log"'):]; log = log[:log.index('</button>') + 9]
    a = s.index('  <div class="logrow"><span class="thp">'); b = s.index('</div>\n', a) + 7
    row = s[a:b]; y0 = row.index('<button class="logmini yep'); y1 = row.index('</span><button class="logmini ${m.logged')
    thumbs = row[y0:y1]
    assert log in row and thumbs.count("<button") == 2
    s = s[:a] + s[b:]
    thumbs = thumbs.replace('</span>More like this</button>', '</span></button>').replace('</span>Less like this</button>', '</span></button>').replace('id="yep"', 'id="yep" aria-label="More like this"').replace('id="nope"', 'id="nope" aria-label="Less like this"')
    n0 = s.index('<div class="llrow"><button class="ll${m.later'); R2 = s[n0:].replace('<div class="llrow">', '<div class="llrow dkr"><i class="dkd" aria-hidden="true"></i>', 1)
    R2 = R2.replace('<div class="abar" role="group" aria-label="Album buttons">', log + '<i class="dkbr"></i><div class="abar" role="group" aria-label="Album buttons">', 1).replace('${clBtn(a)}</div></div>', '${clBtn(a)}</div>' + thumbs + '</div>', 1)
    s = s[:n0] + R2
    R('${a.off ? "Find it" : appName()}</a>', '<span class="dkt">${a.off ? "Find it" : appName()}</span></a>')
    R('"Listened " + esc(sayDay(dayOf(new Date(m.logged)), { month: "short", day: "numeric" })) : "Mark as listened"}</button>', '"Listened" : "Log it"}</button>')
    a = s.index('const logTxt = '); b = s.index(';', s.index('"Mark as listened"', a)); s = s[:a] + 'const logTxt = m => m.logged ? "Listened" : "Log it"' + s[b:]
    R('"Perfect score" : "The Needle Drop"', '"Perfect score" : "Needle Drop"')
    # song card
    R('<div class="llrow sgrow">', '<div class="llrow sgrow dkr"><i class="dkd" aria-hidden="true"></i>')
    R('</svg>${appName()}</a><div class="abar" role="group" aria-label="Song buttons">', '</svg><span class="dkt">${appName()}</span></a><div class="abar" role="group" aria-label="Song buttons">')
    # past the ends of the page the phone shows the end colors of the fade
    a = s.index('const ovcSet = () => {'); b = s.index('};', a)
    s = s[:a] + 'const ovcSet = () => { const max = document.documentElement.scrollHeight - innerHeight, on = scrollY <= Math.max(0, max / 2); if (on === ovcOn) return; ovcOn = on; document.documentElement.style.setProperty("--ovc", on ? "var(--fa0)" : "var(--fd3)"); ' + s[b:]
    R('const lookOpen = btn => {', open(os.path.join(here, "skin.js"), encoding="utf-8").read().strip() + '\nconst lookOpen = btn => {')
    i = s.index("</head>") if "</head>" in s else None
    css = "<style>\n" + open(os.path.join(here, "skin.css"), encoding="utf-8").read().strip() + "\n</style>\n"
    j = s.rindex("</style>", 0, s.index('<main id="view"')) + len("</style>")
    s = s[:j] + "\n" + css + s[j:]
    return s


if __name__ == "__main__":
    open(sys.argv[2], "w", encoding="utf-8").write(skin(open(sys.argv[1], encoding="utf-8").read()))
