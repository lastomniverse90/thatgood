# small template swaps. Each asserts it finds exactly one match, so a future build that moves things fails loudly instead of half-applying
R('const starsRow = v => [1, 2, 3, 4, 5].map(','const starsRow = v => `<span class="lb">${Array.from({ length: 10 }, (_, i) => `<i${i < v * 2 ? \' class="on"\' : ""}></i>`).join("")}</span>`, starsRow0 = v => [1, 2, 3, 4, 5].map(')
R(' + (DEMO ? "" : " · tap the wheel to clear")','')
R('${DEMO ? "" : wheelHtml(a.k, m.stars ?? 0)}\n','\n')
R('${starsRow(m.stars ?? 0)}</div>\n','${starsRow(m.stars ?? 0)}</div><div class="whw" aria-hidden="true"><div class="whl" id="whl" style="--f:${window.WHF ?? 0}"></div></div>\n')
R('"#rate, .rwh, .trate, .tracks li.trk.open"','"#rate, .whl, .trate, .tracks li.trk.open"')
R('return rk3Html(r, favFor(L), nicFor(L), p); };','window.GZR = r; return gzRow(p, favFor(L), nicFor(L)); };')
R('const rk3 = (r, p) =>','''const gzD = (v, lab, name, sub, attr = "", mov = true) => { const T = []; for (let i = 0; i <= 30; i++) { const a = (-135 + i * 9) * Math.PI / 180, r1 = i % 5 ? 33 : 30.5, on = i / 30 <= v + .001; T.push(`<path d="M${(50 + r1 * Math.sin(a)).toFixed(1)} ${(50 - r1 * Math.cos(a)).toFixed(1)}L${(50 + 37 * Math.sin(a)).toFixed(1)} ${(50 - 37 * Math.cos(a)).toFixed(1)}"${on ? ' class="on"' : ""}/>`); }
  return `<${attr ? "button" : "div"} class="gz" ${attr}><small class="gzl">${lab}</small><span class="gzd"><svg viewBox="0 0 100 100" aria-hidden="true">${T.join("")}<g class="gzn${mov ? " mv" : ""}" style="--r:${(-135 + 270 * Math.max(0, Math.min(1, v))).toFixed(1)}deg"><path d="M50 53V21"/></g><circle cx="50" cy="50" r="5"/></svg></span><b>${name}</b><small>${sub}</small></${attr ? "button" : "div"}>`; };
let GZT = 0; const gzRow = (p, F, N) => { const r = window.GZR, mv = performance.now() - GZT > 1200 && !natNow(); GZT = performance.now(); const lo = r?.t[2], f = r?.next ? (r.xp - lo) / (r.next[2] - lo) : 1, D = [];
  if (r) D.push(gzD(f, "Rank", tierName(r.t), fmtXp(r.xp) + " XP", `data-xp aria-label="Rank: ${tierName(r.t)}. How XP and ranks work"`, mv)); if (F) D.push(gzD(F.n / F.of, "Genre", esc(F.l), F.f ? esc(F.f) : `${F.n} of ${F.of}`, "", mv)); if (N.v != null) D.push(gzD(N.v / 100, "Niche", NICT[N.i][1], N.v + " of 100", `data-nic="${p ? esc(p.username) : ""}" aria-label="Niche score ${N.v} of 100, ${NICT[N.i][1]}. See how it adds up"`, mv));
  return `<div class="gzs n${D.length}">${D.join("")}</div>${r?.p?.run ? rankLost(r) : ""}${N.v == null && !p ? `<p class="muted nicn">Rate ${N.need} more album${N.need === 1 ? "" : "s"} to get your niche score.</p>` : ""}`; };
const rk3 = (r, p) =>''')
R('}[document.documentElement.dataset.base] || "#000000"; }; __bar();','}[""] || { white: "#d9d2c5", light: "#c3bdb1", gray: "#2c4c57" }[document.documentElement.dataset.base] || "#5d3408"; }; __bar();')
# --- second design: one pick under a lens, engraved lines, hard keys, the Top 5 in a rack
R('const stack3 = list => {','''const DKRYM = a => { const t = rtOf(a) ?? {}; return t.y != null ? (+t.y).toFixed(1) : null; }, dkSc = a => { if (!RT) rtLoad(); const t = RT ? rtOf(a) ?? {} : {}, ao = a.r || t.a, ry = RT ? DKRYM(a) : null, k = !ao && !ry ? rkOf(a) : null; return `${ao ? `<span>AOTY <em>${esc(Math.round(+ao))}</em></span>` : ""}${ry ? `<span>RYM <em>${ry}</em></span>` : ""}${k ? `<span>Rekko <em>${k.v.toFixed(1)}</em></span>` : ""}`; };
const dkDate = on => { const d = dateOf(on), z = n => String(n).padStart(2, "0"); return `${d.toLocaleDateString("en", { weekday: "short" })} ${z(d.getDate())}.${z(d.getMonth() + 1)}.${String(d.getFullYear()).slice(2)}`; };
const DKTICK = Array.from({ length: 120 }, (_, i) => { const b = i % 10 === 0, r1 = b ? 65.4 : 67.6; return `<path d="M100 ${(100 - 71.6).toFixed(1)}V${(100 - r1).toFixed(1)}" transform="rotate(${i * 3} 100 100)"${i ? b ? ' class="b"' : "" : ' class="z"'}/>`; }).join("");
const stack3 = list => { const d = look ?? today();
  return `<div class="dk" id="dk"><div class="dkscr" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="car" id="car" aria-roledescription="carousel" aria-label="Your Big 3">${list.slice(0, 3).map((a, i) => { const m = mine(a), why = tuneWhy(a, d) || qkWhy(a, d) || explainOf(a, d);
    return `<article class="cs ${MEDAL[i]}" aria-label="No. ${i + 1} of 3"><button class="csc" data-a="${a.i}" aria-label="Open ${esc(a.title)} by ${esc(a.artist)}"><span class="cv"></span></button>
    <div class="csi"><b class="cst">${esc(a.title)}</b><p class="csa">${esc(a.artist)}<u>/</u>${esc(a.year)}</p>
    <div class="chips">${[a.genre, ...String(a.sound || "").split(",").map(x => x.trim())].filter((x, j, all) => x && all.findIndex(y => y.toLowerCase() === x.toLowerCase()) === j).slice(0, 3).map(x => `<button class="chip" data-hg="${esc(x.toLowerCase())}" aria-label="See all ${esc(titleCase(x))} albums">${esc(titleCase(x))}</button>`).join("<u>/</u>")}</div>
    <div class="csm">${dkSc(a)}${m.stars ? `<span>You <em>${m.stars.toFixed(1)}</em></span>` : ""}</div>
    ${why ? `<p class="csw">${whyTxt(why, a)}</p>` : ""}<button class="csno ${S.nope?.[a.k] ? "on" : ""}" data-nope="${a.k}" aria-pressed="${!!S.nope?.[a.k]}">${TDN}<span>${S.nope?.[a.k] ? "Less like this tomorrow" : "Not for me"}</span></button></div></article>`; }).join("")}</div>
  <div class="dkl" aria-hidden="true"><div class="dkw">${list.slice(0, 3).map(a => a.art ? `<img src="${esc(srcHi(a))}" alt="" decoding="async">` : `<b>${esc(a.title)}</b>`).join("")}</div><i class="dkf"></i><svg class="dkt" viewBox="0 0 200 200">${DKTICK}</svg><i class="dkg"></i><span class="dkp"><i></i><i></i><i></i></span></div>
  <div class="dkroll"><button class="dkkn" id="dkroll" aria-label="Roll the dice: three wildcards from outside your Top 50"><i></i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5h14v14H5zM9 9h.01M15 15h.01M12 12h.01"/></svg></button><span>Roll</span></div>
  <div class="cdots" aria-hidden="true" title="Hold and slide">${list.slice(0, 3).map((_, i) => `<i class="${MEDAL[i]} ${i ? "" : "on"}"></i>`).join("")}</div></div>${diceCard()}`; };
const stack3old = list => {''')
R('<span class="wmr">${DEMO','<span class="wmr"><span class="dkd">${dkDate(on)}</span>${DEMO')
R('<p class="b3k">${look == null ? "Today · tuned to your last 3 weeks" : "Looking back"}</p>\n','<p class="dkr"><span>${look == null ? "Today" : "Day " + Math.max(1, on - S.start + 1)}<u>/</u>Pick <em id="dkn">01</em> of 0${b3.length || 3}</span><span>${look == null ? "Tuned to last 3 weeks" : "Looking back"}</span></p><i class="gv"></i>\n')
R('<h2 class="b3h">','<h2 class="b3h vh">')
# Top 5 rack
R('const fanLin = n => n <= 3;','const fanLin = n => n <= 1;')
R('const fanT = (i, p, n) => {','''const fanT = (i, p, n) => { let o = i - p; if (n > 1) { o = ((o % n) + n) % n; if (o > n - .5) o -= n; } const ao = Math.abs(o), H = 37, base = (n - 1) * H;
  if (o < 0) return { o, ao, t: `translate3d(0,${(base + ao * 150).toFixed(1)}px,0) scale(${(1 + ao * .06).toFixed(3)})`, z: 120, d: 0, op: Math.max(0, 1 - ao * 2) };
  return { o, ao, t: `translate3d(0,${(base - o * H).toFixed(1)}px,0) scale(${(1 - o * .012).toFixed(4)})`, z: 100 - Math.round(o * 10), d: Math.min(.5, o * .16), op: n > 1 ? Math.max(0, Math.min(1, (n - .5 - o) * 2)) : 1 }; };
const fanT0 = (i, p, n) => {''')
R('id="t5fan">${its.map(','id="t5fan" style="--n:${n}"><i class="rl l"></i><i class="rl r"></i>${its.map(')
R('<span class="fnum f${Math.min(i + 1, 4)}">${i + 1}</span>','<span class="fnum f${Math.min(i + 1, 4)}">0${i + 1}</span>')
R('`<b>#${i + 1} ${esc(a.title)}</b><span> · ${esc(a.artist)}</span>`','`<em>0${i + 1}</em><b>${esc(a.title)}</b><u>/</u><span>${esc(a.artist)}</span>`')
# album card: title and scores on one line, artist / year, rating read-out above the lamps
i=s.index('<p class="muted" id="ratehint">'); j=s.index('</p>\n',i)+5; assert s.count('<p class="muted" id="ratehint">')==1; s=s[:i]+s[j:]
HINT='''<p class="rdo" id="ratehint">${dkHint(m.stars)}</p>
  '''
R('  <div class="stars" id="rate" role="slider"','  '+HINT+'<div class="stars" id="rate" role="slider"')
R('const styleTags = a =>','const dkHint = v => `<span>Rating</span><span>${v ? `<em>${(+v).toFixed(1)}</em>` : "–.–"}<u>/</u>5.0</span>`;\nconst styleTags = a =>')
R('$("ratehint").innerHTML = (DEMO ? starIcons(v) + " · " : "") + v + (v === 1 ? " star" : " stars");','$("ratehint").innerHTML = dkHint(v);')
R('<p class="ht" style="font-size:24px">${esc(a.title)}</p>','<p class="ht" style="font-size:24px">${esc(a.title)}</p><div class="dks">${dkSc(a)}</div><i class="gv"></i>')
R('<span class="av xs" data-pic="${esc(a.artist)}"></span>${esc(a.artist)}<svg','<span class="av xs" data-pic="${esc(a.artist)}"></span>${esc(a.artist)}<u>/</u>${esc(a.year)}<svg')
# profile: engraved header line
R('return `<div class="me"><div class="avw">','return `<p class="dkh"><span>Profile${gxStar(AU?.uid)}</span><span>${P.username ? "@" + esc(P.username) : ""}</span></p><div class="me"><div class="avw">')

R('$("ratehint")' if False else 'const m = document.querySelector("meta[name=theme-color]"); if (m) m.content = {','const m = document.querySelector("meta[name=theme-color]"), H = document.documentElement.dataset; if (m) m.content = H.base === "black" && /profile|activity/.test(H.tab) ? "#2c4c57" : {')
R('.then(j => { RT = j || {}; const els','.then(j => { RT = j || {}; document.querySelectorAll("#car .cs").forEach(c => { const a = A[+c.querySelector(".csc")?.dataset.a], m = c.querySelector(".csm"); if (a && m) { const y = m.querySelector(".you")?.outerHTML ?? ""; m.innerHTML = dkSc(a) + y; } }); if (open) { const q = $("sheet").querySelector(".dks"); if (q) q.innerHTML = dkSc(open); } const els')
R('`<span>You <em>${m.stars.toFixed(1)}</em></span>`','`<span class="you">You <em>${m.stars.toFixed(1)}</em></span>`')
R('$("ratehint").textContent = `Cleared · tap the wheel again to undo`;','$("ratehint").innerHTML = "<span>Cleared</span><span>Tap wheel to undo</span>";')
R('h.textContent = "Tap, slide or turn the wheel · shapes your taste";','h.innerHTML = dkHint(0);')
# colors: the design's own amber + teal is the first choice, and you can always go back to it
R('const LOOKA = [["blue"','const LOOKA = [["two", "Neon", "linear-gradient(135deg,#ff7a1f 50%,#45dcff 50%)"], ["blue"')
R('row(LOOKA, "lka", l.acc)','row(LOOKA, "lka", document.documentElement.dataset.led === "acc" ? l.acc : "two")')
R('if (k === "acc") h.dataset.led = "acc";','if (k === "acc") { if (v === "two") { delete h.dataset.led; h.dataset.acc = "blue"; } else h.dataset.led = "acc"; }')
