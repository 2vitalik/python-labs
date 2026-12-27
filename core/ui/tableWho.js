// who a row is, said short (T510 §1–2): the group as a mark by the name, the name as «Прізвище І.»; each tells its own
// from the others, so both are counted over all the rows, not over the ones a filter left
const often = (list) => {  // the one met most, of equals — the one met first
  const n = new Map()
  for (const x of list) n.set(x, (n.get(x) || 0) + 1)
  return [...n].reduce((a, b) => (b[1] > a[1] ? b : a), ['', 0])[0]
}

// «ПЗПІ-25-3» → «3»; a group that starts unlike most keeps what it differs by: «и-1», «24-1». Two alike — both in full
export function groupShorts(names) {
  const all = [...new Set(names)]
  const startOf = (name) => name.split('-').slice(0, -1)
  const main = often(all.filter((x) => x.includes('-')).map((x) => startOf(x).join('-'))).split('-')
  const short = (name) => {
    const start = startOf(name)
    if (!start.length || start.join('-') === main.join('-')) return name.split('-').at(-1)
    const own = start.map((p, i) => (p === main[i] ? '' : main[i] && p.startsWith(main[i]) ? p.slice(main[i].length) : p)).filter(Boolean)
    return own.length ? [...own, name.split('-').at(-1)].join('-') : name  // a start cut shorter: nothing of its own to show
  }
  const out = Object.fromEntries(all.map((x) => [x, short(x)]))
  const said = Object.values(out)
  return Object.fromEntries(all.map((x) => [x, said.filter((s) => s === out[x]).length > 1 ? x : out[x]]))
}

// { nick: «Коваль А.» }; those who come out alike take more of the first name till they differ: «Коваль Анд.», «Коваль Анн.»
export function nameShorts(rows) {
  const out = {}, people = []
  for (const { nick, name } of rows) {
    const [last, ...rest] = (name || '').trim().split(/\s+/)
    if (rest.length) people.push({ nick, last, first: rest.join(' '), n: 1 })
    else out[nick] = name || nick
  }
  const said = (p) => `${p.last} ${p.first.slice(0, p.n)}`
  for (let grow = people; grow.length;) {
    const n = {}
    for (const p of people) n[said(p)] = (n[said(p)] || 0) + 1
    grow = people.filter((p) => n[said(p)] > 1 && p.n < p.first.length)
    grow.forEach((p) => p.n++)
  }
  for (const p of people) out[p.nick] = said(p) + (p.n < p.first.length ? '.' : '')
  return out
}
