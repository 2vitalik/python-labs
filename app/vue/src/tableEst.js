import { getVocab } from './api.js'
import { vocab } from './catalog.js'
import { bandOf, capped } from './defensePlan.js'
import { allOf, goldOf, gradeOf, gradeText, woodOf } from './grade.js'
import { WAY } from './tableFacts.js'

// /table, «🧮 Орієнтовно» (T513): where the coins lead — the grade of everything claimed, the requests too, as «Моя гра»
// counts it, under the ceiling the way of defense opens (a fact, else what the student means to do); beneath — by what is
// accepted, once something is. Over the ceiling the cell shows the `bare` grade, grey, and the ceiling — the grade that
// counts — bold under it. An empty wallet leads nowhere: no number
const PLAN = { online: 'online', live: 'online', record: 'async' }  // the way → the plan whose band it opens; none — a demo alone
export const planOf = (s) => PLAN[s.way?.word] || 'demo'
let asked  // /table opened straight has no scale yet: the first cell that needs it asks for the vocab alone, not the whole catalog
const askScale = () => (asked ??= getVocab().then((v) => (vocab.value = v), () => (asked = null)))

// { value, bare, over, sub, hint } of a row's cell; {} — no game, no coins or no scale
export function est(s) {
  if (!s.game.id) return {}
  if (!vocab.value.grade) askScale()
  const all = allOf({ claimed: s.game.coins, asked: s.game.coins_asked }), ok = s.game.coins_accepted
  const claimed = gradeOf(woodOf(all), goldOf(all)), accepted = gradeOf(woodOf(ok), goldOf(ok))
  if (claimed === null || !woodOf(all)) return {}
  const plan = planOf(s)
  const whole = (g) => Math.floor(capped(g, plan) + 1e-9)
  const value = whole(claimed), bare = Math.floor(claimed + 1e-9), over = bare > value
  const took = woodOf(ok) ? `зарах. ${whole(accepted)}` : ''
  const line = (word, c, g) => `${word} ${+woodOf(c).toFixed(1)} ☘️ → ${gradeText(g)}`
  const way = `шлях «${(WAY[s.way?.word] || WAY.none).text}»${!s.way?.fact && s.way?.from ? ', намір,' : ''}`
  return { value, bare, over, sub: over ? { pre: `${took && `${took} · `}стеля `, strong: String(value) } : took,
    hint: [line('заявлено', all, claimed), woodOf(ok) ? line('зараховано', ok, accepted) : 'зараховано ще нічого',
      `${way} відкриває ${bandOf(plan).join('–')}`, over && `без стелі було б ${bare}`].filter(Boolean).join('\n') }
}
