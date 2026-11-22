import { ai } from './ai.js'

// how long the helper usually thinks (T400): the server's line a + b·size + c·things with its band (`ai.eta`; things — how
// many parts and rules the game has: the model reads them all), said in round words, and how long it did think — a draft's `took`
const round5 = (s) => Math.max(5, Math.round(s / 5) * 5)
export function secs(s) {
  const t = Math.round(s), m = Math.floor(t / 60), r = t % 60
  return m ? `${m} хв${r ? ` ${r} с` : ''}` : `${t} с`
}
export const clock = (s) => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`

// {lo, hi} seconds for a step (outline · cards · direct) of `size` characters; null — nothing to tell it by
export function etaOf(step, size) {
  const e = ai.eta?.[step]
  if (!e || !size) return null
  const t = e.a + e.b * size + (e.c || 0) * (ai.things || 0), lo = round5(t * e.lo)
  return { lo, hi: Math.max(round5(t * e.hi), lo + 5) }
}
export const span = (e) => (e.hi < 60 ? `${e.lo}–${e.hi} с` : `${secs(e.lo)} – ${secs(e.hi)}`)
// before a step is asked: what to expect for the text as it is now; '' — nothing to tell it by
export const expect = (step, size) => { const e = etaOf(step, size); return e ? `помічник думатиме ≈ ${span(e)}` : '' }

// the bar under the clock: straight to 80 % at four fifths of the usual upper bound, then slower and slower — never full,
// for the answer may come later than usual
export const fillOf = (s, hi) => (s < 0.8 * hi ? s / hi : 0.97 - 0.17 * Math.exp(-(s - 0.8 * hi) / (0.4 * hi)))

// «конспект 18 с · картки 42 с»; '' — a draft made before the time was measured
export const tookLine = (d) => [['outline', 'конспект'], ['cards', 'картки']].filter(([k]) => d.took?.[k])
  .map(([k, w]) => `${w} ${secs(d.took[k])}`).join(' · ')
