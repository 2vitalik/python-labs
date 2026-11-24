import { iconOf, kidsOf, kindOf } from './catalog.js'
import { sentence } from './rules.js'
import { HEADS, ZONES } from './sections.js'

// by signs, not UTF-16 units: a cut through the middle of an emoji leaves half of it
const cut = (s, n, signs = Array.from(s)) => (signs.length > n ? `${signs.slice(0, n - 1).join('')}…` : s)

// what a claim is anchored to: { id — where «show me» jumps, text — the anchor in words }; null — a card about the game
// as a whole: it lies in its category's section and has no anchor to name
export function claimPlace(c, { parts, rules, info }) {
  const p = c.part && parts.find((x) => x.id === c.part)
  if (p) return { id: `p-${p.id}`, text: `${iconOf(p)} ${p.title}` }
  const r = c.rule && rules.find((x) => x.id === c.rule)
  const s = r && sentence(r, parts)  // КОЛИ alone names several rules alike («кінець рівня» four times): the effect too, cut once
  if (r) return { id: `r-${r.id}`, text: `правило: ${cut(`${s.when} → ${s.then}`, 30)}`, full: `${s.when} → ${s.then}` }
  if (c.auto && c.task === 'moment-frames') return { id: 'moments', text: '🎞️ як це грається' }  // claimed by a drawn scenario (T276)
  const kind = kindOf(info(c.task))  // unanchored: a level card lives in «Рівні», a game card in its zone, the rest wait in their section's strip
  return kind === 'level' ? { id: 'levels', text: '🪜 рівні' } : kind === 'game' ? null : { id: `c-${c.id}`, text: 'ще без місця' }
}

// every place a catalog card has in a game — for the tick of the catalog: the claim's own row, or the object itself when
// the claim made itself (a type, a parameter) and has no row. `g` — the game: { claims, parts, rules, info } (gameCtx.js)
export function placesOf(slug, g) {
  const t = g.info(slug)
  const zone = ZONES.find((z) => z.zones.includes(t?.zone)) || ZONES[0]
  const section = `${HEADS[zone.id].icon} ${HEADS[zone.id].title}`
  const places = g.claims.filter((c) => c.task === slug).map((c) => ({
    id: c.auto && c.part ? `p-${c.part}` : c.auto && c.rule ? `r-${c.rule}` : `c-${c.id}`,
    text: claimPlace(c, { parts: g.parts, rules: g.rules, info: () => t })?.text || section,
  }))
  // repeats of a card in one place (T291 §13) read alike: the second and later ones say which they are
  const seen = {}
  return places.map((p) => ({ ...p, text: (seen[p.text] = (seen[p.text] || 0) + 1) > 1 ? `${p.text} · ${seen[p.text]}-й раз` : p.text }))
}

// a family's cards in a game, at any depth, each with its places (T291 §7); the family itself too — a claim made before
// the card was split into variants names it, and nothing else in the catalog would show it. `placesIn(slug)` — the game's (gameCtx.js)
export function familyPlaces(task, placesIn, out = []) {
  const places = placesIn(task.slug)
  if (places.length) out.push({ task, places })
  for (const k of kidsOf.value[task.slug] || []) familyPlaces(k, placesIn, out)
  return out
}
