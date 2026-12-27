import { reactive } from 'vue'

import { load, save } from './local.js'

// how the grid of /table is seen in this browser, whatever the view (T510 §2, §5): names said short, the line of totals open
const KEYS = { short: 'table-short', sums: 'table-sums' }
export const see = reactive({ short: load(KEYS.short) === '1', sums: load(KEYS.sums) !== '0' })
export function flipSee(key) {
  see[key] = !see[key]
  save(KEYS[key], see[key] ? '1' : '0')
}
