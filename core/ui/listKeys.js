// ↑ ↓ Home End over a small list — a menu, a choice of folders (T514): `el` holds it, the buttons that can be pressed and
// the fields are its items; in a field Home and End are the text's own
export function listKey(e, el = e.currentTarget) {
  if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return
  const items = [...el.querySelectorAll('button:not(:disabled, [type=submit]), input')]
  const i = items.indexOf(e.target), field = e.target.matches('input')
  const to = { ArrowUp: i - 1, ArrowDown: i + 1, ...(field ? {} : { Home: 0, End: items.findLastIndex((x) => x.matches('button')) }) }[e.key]
  if (to === undefined) return
  e.preventDefault()
  const at = items[Math.max(0, Math.min(to, items.length - 1))]
  at?.focus({ preventScroll: true, focusVisible: true })
  at?.scrollIntoView({ block: 'nearest' })  // WebKit's focus scrolls with no regard for scroll-margin
}
