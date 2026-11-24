import { isFolded } from '@core/fold.js'

// «Таски»: a category and a subcategory fold under their headings (T415, FoldName). The keys the browser remembers them
// by are of two pages (fold.js): ⌥-click on a category folds the categories and leaves the subcategories as they were.
// A search by words shows everything it found — nothing is folded while it is on
export const zoneFold = (z) => `tasks:${z}`
export const subFold = (z, s) => `tasksub:${z}/${s}`
export const SEARCH_OFF = 'Пошук показує все знайдене — згорнуте повернеться, коли прибереш слова'
export const zoneShut = (z, q) => !q && isFolded(zoneFold(z))
