import { BRICK, isBrick, slugOf } from './bricks.js'
import { filterText } from './tableFilter.js'
import { gone, shortOf } from './tableViews.js'

// a condition of the filter in words, for the chip of the setup line and the panel's sentence alike: a brick by its name,
// one whose column is gone says so. `several` — labs told apart by their number; `long` — by the column's full title
export function condText(c, several = false, long = false) {
  if (c.brick) return `${BRICK} ${c.brick.title}`
  if (isBrick(c.id)) return `${BRICK} ${slugOf(c.id)} (цеглинки нема)`
  if (!c.col) return `${gone(c.id)} (не діє)`
  return `${long ? `${c.col.title}:` : shortOf(c.col, several)} ${filterText(c.col, c.spec)}`
}
// do the columns speak of more than one lab
export const manyLabs = (cols) => new Set(cols.map((c) => c?.lab).filter(Boolean)).size > 1
