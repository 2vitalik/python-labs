import { NAME, reorder, sortOf, without } from './tableViews.js'
import { setPlain } from './tableWhere.js'

// what the parts of /table do to the look (T460 §1–§3): the columns, the order, the groups, the filter — each writes the
// state whole through `set`
export function lookActs({ state, cols, col, set }) {
  const levels = () => state.value.sort.map(sortOf)
  const way = (id, desc) => (desc ? '-' : '') + id
  const bigFirst = (id) => ['number', 'date'].includes(col(id)?.type)  // the most and the latest are what one looks for
  // sorted by a column alone; `add` — as one more level after those there are
  const sortBy = (id, desc = false, add = false) => set({ sort: add ? [...state.value.sort.filter((s) => sortOf(s).id !== id), way(id, desc)] : [way(id, desc)] })
  // a click on a header: by this column — its first way, again — the other way, again — off; its level among several stays
  function sortClick(id, add = false) {
    const mine = levels().find((s) => s.id === id)
    if (!mine) return sortBy(id, bigFirst(id), add)
    if (mine.desc === bigFirst(id)) return set({ sort: state.value.sort.map((s) => (sortOf(s).id === id ? way(id, !mine.desc) : s)) })
    set({ sort: state.value.sort.filter((s) => sortOf(s).id !== id) })
  }
  // grouped by a column alone, again — no groups; `add` — one more level, again — that level off
  function groupBy(id, add = false) {
    const g = state.value.group
    set({ group: !g.includes(id) ? (add ? [...g, id] : [id]) : add || g.length === 1 ? g.filter((x) => x !== id) : [id] })
  }
  return {
    sortBy, sortClick, groupBy,
    setWhere: (where) => set({ where }),
    setFilter: (id, spec) => set({ where: setPlain(state.value.where, id, spec) }),  // a column's own plain condition
    setCols: (list) => set({ cols: list }),
    show: (id) => set({ cols: id === NAME ? [NAME, ...state.value.cols] : [...state.value.cols, id] }),  // «Студент» comes back first
    hide: (id) => set({ cols: without(state.value, cols.value, id) }),
    move: (id, before) => set({ cols: reorder(state.value, cols.value, id, before) }),  // `before` — an id, '' — to the end
    setStick: (on) => set({ stick: on }),
  }
}
