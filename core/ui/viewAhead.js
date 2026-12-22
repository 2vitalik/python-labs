// the steps of a view as a tree, with no Vue in it: which was touched last, and where «вперед» leads (viewTrail.js)
const later = (a, b) => Date.parse(a.on) - Date.parse(b.on) || a.n - b.n
export const latest = (steps) => steps.reduce((a, s) => (!a || later(s, a) > 0 ? s : a), null)
// what ↷ leads to from step `n`, the next one last: of the steps made from it — the one touched latest, and so on from there.
// After «назад» that is the very way back, and it reads the same out of the steps on the server: a reload keeps it
export function ahead(steps, n) {
  const out = []
  for (let s = latest(steps.filter((x) => x.prev === n)); s && !out.includes(s.n); s = latest(steps.filter((x) => x.prev === s.n))) out.unshift(s.n)
  return out
}
