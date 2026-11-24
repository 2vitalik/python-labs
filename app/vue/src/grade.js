import { vocab } from './catalog.js'

// a wallet in one number and the grade it gives (app/api/grading.py, grading T395): coins double from kind to kind, so
// the sum is counted in the cheapest, ☘️; the scale — when the API hands it out — is points with straight lines between

const rules = () => vocab.value.grade || {}
const scale = () => rules().scale || []
const STEP = 5  // the marks a wallet is shown climbing: 60, 65 … 100 (T398)

// {coin: amount} → the sum in ☘️
export const woodOf = (coins) => Object.entries(coins || {}).reduce((s, [c, n]) => s + n * (rules().wood?.[c] || 0), 0)
// → how many gold cards: what opens the part of a grade over 85
export const goldOf = (coins) => Math.floor((coins?.gold || 0) + (coins?.crown || 0))
// everything a game claims, the cards asked for too (T398): what the grade and the pace are counted from
export const allOf = (coins) => Object.fromEntries([...new Set([...Object.keys(coins?.claimed || {}), ...Object.keys(coins?.asked || {})])]
  .map((c) => [c, (coins.claimed?.[c] || 0) + (coins.asked?.[c] || 0)]))
// where grades begin and end on the scale: 60 and 100
const first = () => scale()[1]?.[1], top = () => scale().at(-1)?.[1]

// a grade as the pages write it: whole, and under the first mark not a grade yet
export const gradeText = (g) => (g < first() ? `< ${first()}` : String(Math.floor(g + 1e-9)))

// ☘️ and gold cards → the grade, or null when the viewer is not shown the scale; the part over 85 counts by the gold
export function gradeOf(wood, gold = Infinity) {
  const s = scale(), { over, cards } = rules().gold || {}
  if (!s.length) return null
  const i = s.findIndex(([w]) => wood < w)
  const g = i < 0 ? s.at(-1)[1] : s[i - 1][1] + ((s[i][1] - s[i - 1][1]) * (wood - s[i - 1][0])) / (s[i][0] - s[i - 1][0])
  return g <= over ? g : over + ((g - over) * Math.min(gold, cards)) / cards
}

// the scale read backwards: ☘️ a grade asks for
export function woodFor(grade) {
  const s = scale(), i = s.findIndex(([, g]) => grade <= g)
  if (i < 1) return i ? s.at(-1)[0] : 0
  return s[i - 1][0] + ((s[i][0] - s[i - 1][0]) * (grade - s[i - 1][1])) / (s[i][1] - s[i - 1][1])
}

// where a pace leads: by the deadline of lab k a wallet holds k of the term's `labs` parts — the rest comes the same way
export const paceOf = (wood, gold, lab) => gradeOf((wood * rules().labs) / lab, (gold * rules().labs) / lab)

// the next mark over what the coins alone give — {mark, lack ☘️}; `part` — the share of the term a deadline stands for
// (the ☘️ are then what the wallet lacks by that deadline). null at the top
export function nextMark(wood, part = 1) {
  const g = gradeOf(wood / part)
  if (g === null || g >= top()) return null
  const mark = Math.max(first(), (Math.floor((g + 1e-9) / STEP) + 1) * STEP)
  return { mark, lack: Math.max(1, Math.ceil(woodFor(mark) * part - wood - 1e-9)) }
}
// …in words: the ☘️ the next mark lacks, or — once the coins alone are over 85 and the gold cards are short — that it is
// the gold that holds the grade, not the coins (T398). `pace` — the words of a deadline's row
export function nextWords(wood, gold, part = 1, pace = false) {
  const { over, cards } = rules().gold || {}, coins = gradeOf(wood / part), short = gold / part < cards
  if (coins === null) return ''
  if (coins > over && short) return `монетки ${pace ? 'ведуть на' : 'вже дають'} ${gradeText(coins)}, але понад ${over} рахує золото: карток ${gold} з ${cards}`
  const next = nextMark(wood, part)
  if (!next) return ''
  return `до ${pace ? 'темпу на ' : ''}${next.mark} ще ${next.lack} ☘️` + (next.mark > over && short ? ` · понад ${over} рахуватиме золото: карток ${gold} з ${cards}` : '')
}
