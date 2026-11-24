// what the site found in a student's repository (T401) laid out for the panel «У твоєму коді», no screen here: the rows by
// lab — in each the cards found whole and not in the game yet first, then the partial ones, then those in the game; the
// cards the code does not show yet (and the partial ones with less than half found, plan.md §6а) and those the site cannot
// see stand apart. Whether a card is in the game the game's own claims say (they change after a click), not the scan's
// `claim`: that was true when the scan was read. A doubtful card (`doubt`, §6а) is never added in one click: «Додати всі»
// leaves it out; «ще не в грі» and its coins count it — its row has «＋» like the rest

export const labLabel = (n) => (n ? `Лаба ${n}` : 'Інше')
const RANK = { new: 0, part: 1, game: 2 }

export const claimOf = (task, claims) => (claims || []).find((c) => c.task === task) || null
const half = (row) => 2 * row.parts.filter((p) => p.ok).length >= row.parts.length
// new — found whole, not in the game · part — at least half found · none · game — claimed, whatever the code shows
const kindOf = (row, claim) => (claim ? 'game' : row.state === 'full' ? 'new' : row.state === 'part' && half(row) ? 'part' : 'none')

// the rows in groups by lab, «Інше» (no lab) last; a sort keeps the server's order — the catalog's — within a kind
export function byLab(rows) {
  const labs = [...new Set(rows.map((r) => r.lab || 0))].sort((a, b) => (a || 99) - (b || 99))
  return labs.map((lab) => ({ lab, label: labLabel(lab), rows: rows.filter((r) => (r.lab || 0) === lab) }))
}

// {coin: amount} of the rows — the grade's woodOf turns it into ☘️
export const coinsOf = (rows) => rows.reduce((s, r) => ({ ...s, [r.coin]: (s[r.coin] || 0) + (r.amount ?? 1) }), {})

// the answer of GET /api/my/scan + the game's claims → what the panel shows; `rank` — the order the panel first showed
// (rankOf): a row turned «у грі» by a click stays in its place, the next one does not slide under the mouse
export function layout(data, claims, rank = null) {
  const rows = (data?.rows || []).map((r) => {
    const claim = claimOf(r.task, claims)
    return { ...r, claim, kind: kindOf(r, claim) }
  })
  const fresh = rows.filter((r) => r.kind === 'new' && !r.doubt)
  const none = rows.filter((r) => r.kind === 'none')
  // a blind card's own `kind` (manual · llm) says what its `why` is: a line to the student · a sentence for the model
  const blind = (data?.blind || []).map((b) => ({ ...b, claim: claimOf(b.task, claims), kind: 'blind', blind: b.kind }))
  return {
    labs: byLab(rows.filter((r) => r.kind !== 'none').sort((a, b) => (rank?.[a.task] ?? RANK[a.kind]) - (rank?.[b.task] ?? RANK[b.kind]))),
    none: byLab(none),
    blind: byLab(blind),
    fresh: fresh.map((r) => r.task),  // what «Додати всі» sends
    coins: coinsOf(rows.filter((r) => r.kind === 'new')),
    counts: { full: rows.filter((r) => r.state === 'full').length, part: rows.filter((r) => r.state === 'part' && half(r)).length,
              fresh: fresh.length, doubt: rows.filter((r) => r.kind === 'new' && r.doubt).length, none: none.length, blind: blind.length },
  }
}
export const rankOf = (view) => Object.fromEntries(view.labs.flatMap((g) => g.rows).map((r) => [r.task, RANK[r.kind]]))

export const short = (sha) => (sha || '').slice(0, 7)
// a proof's place as the student reads it: a line of a file, or a commit (the git cards)
export const where = (ref) => (ref.file ? `${ref.file}:${ref.line}${ref.end > ref.line ? `–${ref.end}` : ''}` : `коміт ${short(ref.sha)}`)
// the broken files of a scan: «main.py:12» — or { file, line }, should the scan ever say more
export const brokenText = (list) => (list || []).map((b) => (typeof b === 'string' ? b : `${b.file}:${b.line}`)).join(', ')

// a claim made from code (`claim.code`), under the mouse: the commit, since when it is in the code, the proofs a line each
export function codeHint(code) {
  const since = code.since && new Date(code.since).toLocaleDateString('uk-UA', { day: 'numeric', month: 'short' }).replace(' ', '\u00a0')
  const head = [code.sha && `коміт ${short(code.sha)}`, since && `у коді з\u00a0${since}`].filter(Boolean).join(', ')
  const lines = (code.refs || []).map((r) => `${r.label} — ${r.file ? `${r.file}:${r.line}` : 'коміт'}`)
  return [`Сайт знайшов у коді${head ? ` (${head})` : ''}:`, ...lines].join('\n')
}
