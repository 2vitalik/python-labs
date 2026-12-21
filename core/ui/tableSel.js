import { reactive } from 'vue'

// the rows picked on /table (T470 §5), by nick: a click on an avatar takes a row or lets it go, with Shift — every row from
// the one clicked before to this one; an edit in a picked row goes to all the picked the table shows (`among`)
export function selection() {
  const s = reactive({
    nicks: new Set(),
    last: '',  // the row clicked before: where a range starts
    has: (nick) => s.nicks.has(nick),
    toggle(nick) {
      if (s.nicks.has(nick)) s.nicks.delete(nick)
      else s.nicks.add(nick)
      s.last = nick
    },
    range(order, nick) {  // `order` — the nicks as the rows stand
      const i = order.indexOf(s.last), j = order.indexOf(nick)
      if (i < 0 || j < 0) return s.toggle(nick)
      for (const n of order.slice(Math.min(i, j), Math.max(i, j) + 1)) s.nicks.add(n)
      s.last = nick
    },
    clear() {
      s.nicks.clear()
      s.last = ''
    },
    all(nicks) {
      for (const n of nicks) s.nicks.add(n)
    },
    among: (nick, rows) => (s.nicks.has(nick) ? rows.filter((r) => s.nicks.has(r.nick)) : []),
  })
  return s
}
