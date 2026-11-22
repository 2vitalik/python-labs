import { vocab } from './catalog.js'

// a wallet in one number and the grade it gives (app/api/grading.py, grading T395): coins double from kind to kind, so
// the sum is counted in the cheapest, 🌱; the scale — when the API hands it out — is points with straight lines between

const rules = () => vocab.value.grade || {}
const scale = () => rules().scale || []

// {coin: amount} → the sum in 🌱
export const woodOf = (coins) => Object.entries(coins || {}).reduce((s, [c, n]) => s + n * (rules().wood?.[c] || 0), 0)
// → how many gold cards: what opens the part of a grade over 85
export const goldOf = (coins) => Math.floor((coins?.gold || 0) + (coins?.crown || 0))
// the grades the scale turns at — 60, 75, 90, 96, 100: the steps a wallet climbs
export const steps = () => scale().slice(1).map(([, g]) => g)

// 🌱 and gold cards → the grade, or null when the viewer is not shown the scale; the part over 85 counts by the gold
export function gradeOf(wood, gold = Infinity) {
  const s = scale(), { over, cards } = rules().gold || {}
  if (!s.length) return null
  const i = s.findIndex(([w]) => wood < w)
  const g = i < 0 ? s.at(-1)[1] : s[i - 1][1] + ((s[i][1] - s[i - 1][1]) * (wood - s[i - 1][0])) / (s[i][0] - s[i - 1][0])
  return g <= over ? g : over + ((g - over) * Math.min(gold, cards)) / cards
}

// the scale read backwards: 🌱 a grade asks for
export function woodFor(grade) {
  const s = scale(), i = s.findIndex(([, g]) => grade <= g)
  if (i < 1) return i ? s.at(-1)[0] : 0
  return s[i - 1][0] + ((s[i][0] - s[i - 1][0]) * (grade - s[i - 1][1])) / (s[i][1] - s[i - 1][1])
}

// where a pace leads: by the deadline of lab k a wallet holds k of the term's `labs` parts — the rest comes the same way
export const paceOf = (wood, gold, lab) => gradeOf((wood * rules().labs) / lab, (gold * rules().labs) / lab)

// a grade as the pages write it: whole, and under the first step not a grade yet
export const gradeText = (g) => (g < steps()[0] ? `< ${steps()[0]}` : String(Math.floor(g + 1e-9)))
