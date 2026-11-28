import { ref, watch } from 'vue'

import { putMyDefense } from './api.js'
import { vocab } from './catalog.js'
import { woodFor } from './grade.js'

// how the student means to defend (T423, the page «Бали» #defense): the band of grades it opens. Its ceiling caps the
// grade the coins give; its floor is what the deadlines want in pace — k/4 of the floor's ☘️ by the deadline of lab k.
// Not chosen yet — counted as a demo alone: without a defense that is what the course gives
export const PLANS = [
  { id: 'demo', word: 'лише демка', tip: 'Без захисту: лише відео-демка гри' },
  { id: 'async', word: 'асинхронний', tip: 'Відео, де пояснюєш свій код' },
  { id: 'online', word: 'онлайн', tip: 'Захист наживо: питання по коду' },
]
export const wordOf = (plan) => PLANS.find((p) => p.id === (plan || 'demo')).word
export const bandOf = (plan) => vocab.value.grade?.defense?.[plan || 'demo'] || [60, 69]

// the grade a band lets through: under 70 means up to 69,9 — the page writes it 69
export const capOf = (plan) => {
  const [, ceil] = bandOf(plan)
  return ceil >= 100 ? 100 : ceil + 0.999
}
export const capped = (grade, plan) => (grade === null ? null : Math.min(grade, capOf(plan)))

// ☘️ a deadline wants of this plan: k/4 of what its band's floor costs
export const needFor = (plan, lab) => Math.ceil((woodFor(bandOf(plan)[0]) * lab) / (vocab.value.grade?.labs || 4) - 1e-9)

// a grade and what missing deadlines would leave of it: −3 each (the page «Бали» #deadlines)
export const missed = (grade) => [1, 2, 3].map((n) => ({ n, grade: Math.max(0, grade - 3 * n) }))

// the plan of the game in the editor (ed.js): the owner's pick is saved with the game at once; the teacher (reading or
// editing the game) and a sample's sandbox look at another without saving — the plan is the student's word
export function usePlan(ed) {
  const plan = ref(ed.game?.defense || '')
  watch(() => ed.game?.defense, (d) => (plan.value = d || ''))
  const saving = ref(false)
  async function pick(id) {
    plan.value = id
    if (!ed.editable || ed.sandbox || ed.teacher) return
    saving.value = true
    try {
      ed.game.defense = (await putMyDefense(id)).defense
    } catch (e) {
      ed.fail(e.message)
    } finally {
      saving.value = false
    }
  }
  return { plan, pick, saving }
}
