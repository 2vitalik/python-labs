import { reactive } from 'vue'

import { load, save } from './local.js'

// the explanations the reader has put away (Tip.vue, T291 §5): by the tip's id, remembered in this browser — 1 put away,
// 0 opened; one the reader never touched is as its page wants it (`folded` — put away from the start, T425)
const read = () => { try { return JSON.parse(load('tips') || '{}') } catch { return {} } }
const off = reactive(read())

export const isOff = (id, folded = false) => (id in off ? !!off[id] : folded)
export function setOff(id, on) {
  off[id] = on ? 1 : 0
  save('tips', JSON.stringify(off))
}
