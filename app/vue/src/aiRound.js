import { computed, inject, provide, reactive } from 'vue'

import { flash } from '@core/anchors.js'
import { apply, mark, undo } from './ai.js'
import { shutOf } from './aiFeatures.js'
import { addable } from './aiItems.js'

// what the rows of one draft share (T400): AiDraft provides it, AiBulk, AiGroup, AiItem and its pieces read it. One call at a
// time (`busy`); one question open (`asking` — a row's key, or `@rest`); a row's own line from the server (`said`: the game
// changed meanwhile, an undo too late); what «Відхилити решту» put away (`swept`) — till the next act
const KEY = 'ai-round'  // a plain string survives Vite's hot swap (ed.js)
export const useRound = () => inject(KEY)

export function provideRound(props, ed) {
  const round = reactive({ draft: computed(() => props.draft), busy: false, error: '', asking: '', said: {}, swept: [] })
  const d = () => props.draft
  async function run(keys, job, row = false) {
    Object.assign(round, { busy: true, error: '', asking: '', swept: [] })
    keys.forEach((k) => delete round.said[k])
    try {
      await job()
    } catch (e) {
      if (row) round.said[keys[0]] = e.message
      else round.error = e.message
    } finally {
      round.busy = false
    }
  }
  Object.assign(round, {
    // a proposal that opens a feature the teacher closed waits (T386)
    can: (it) => !!it && addable(d(), it) && !shutOf(ed, d(), it),
    go: (key) => flash(`ai-${d().id}-${key}`, { near: true }),
    add: (all) => run(all, async () => {
      const keys = all.filter((k) => round.can(d().items.find((x) => x.key === k)))  // a group's «додати всі» names them all
      if (!keys.length) return
      const r = await apply(d(), keys)
      await ed.changed()
      if (r.skipped?.length) round.error = `Не додано: ${r.skipped.slice(0, 5).join('; ')}`
    }),
    mark: (keys, state) => run(keys, () => mark(d(), keys, state)),
    // a thing added from here and then deleted on the page: one click reopens the row and adds it again
    again: (key) => run([key], async () => {
      await mark(d(), [key], 'open')
      const r = await apply(d(), [key])
      await ed.changed()
      if (r.skipped?.length) round.error = `Не додано: ${r.skipped.slice(0, 5).join('; ')}`
    }),
    sweep: (keys) => run(keys, async () => { await mark(d(), keys, 'rejected'); round.swept = keys }),
    // an operation goes alone (contract 3); the game changed since the card was made — nothing written, its line on the row
    change: (key) => run([key], async () => {
      const r = await apply(d(), [key])
      if (r.skipped?.length) round.said[key] = r.skipped.join('; ')
      else await ed.changed()
    }, true),
    undo: (key) => run([key], async () => { await undo(d(), key); await ed.changed() }, true),
  })
  provide(KEY, round)
  return round
}
