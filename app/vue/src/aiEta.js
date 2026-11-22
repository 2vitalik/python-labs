import { ai } from './ai.js'

// how long the helper usually thinks (T400): the server's line a + b·size with its band (`ai.eta`), said in round words,
// and how long it did think — a draft's `took`
const round5 = (s) => Math.max(5, Math.round(s / 5) * 5)
export const secs = (s) => (s < 60 ? `${Math.round(s)} с` : `${Math.floor(s / 60)} хв ${String(Math.round(s % 60)).padStart(2, '0')} с`)

// {lo, hi} seconds for a step (outline · cards · direct) of `size` characters; null — nothing to tell it by
export function etaOf(step, size) {
  const e = ai.eta?.[step]
  if (!e || !size) return null
  const t = e.a + e.b * size, lo = round5(t * e.lo)
  return { lo, hi: Math.max(round5(t * e.hi), lo + 5) }
}
export const span = (e) => (e.hi < 60 ? `${e.lo}–${e.hi} с` : `${secs(e.lo)} – ${secs(e.hi)}`)

// «конспект 18 с · картки 42 с»; '' — a draft made before the time was measured
export const tookLine = (d) => [['outline', 'конспект'], ['cards', 'картки']].filter(([k]) => d.took?.[k])
  .map(([k, w]) => `${w} ${secs(d.took[k])}`).join(' · ')
