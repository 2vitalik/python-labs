// the views as a tree of folders (T460 §6), with no Vue in it: a folder inside a folder is told by its path in `folder` —
// «Кінець семестру / Лаба 3». The side panel of /table, the library and a new view's folder field stand on it
export const SEP = ' / '
const low = (s) => String(s ?? '').toLocaleLowerCase('uk')

// the path and the paths over it: 'a / b' → ['a', 'a / b']
export const chain = (path) => (path ? path.split(SEP).map((_, i, all) => all.slice(0, i + 1).join(SEP)) : [])
// a folder's path once its own name is `name`: the folders over it stay
export function renamed(path, name) {
  const up = path.lastIndexOf(SEP)
  return up < 0 ? name : path.slice(0, up + SEP.length) + name
}
// its own name · the folder over it ('' — it stands at the top) · its path once it lies in `into`
export const leaf = (path) => path.split(SEP).at(-1)
export const parentOf = (path) => path.split(SEP).slice(0, -1).join(SEP)
export const under = (path, into) => [into, leaf(path)].filter(Boolean).join(SEP)
// `path` is the folder `of` or lies inside it
export const within = (path, of) => path === of || path.startsWith(of + SEP)
// a path as typed: «a/b», «a /  b» → «a / b»; one of the `known` stays as it is (its name may hold a bare «/»)
export function pathOf(text, known = []) {
  const s = String(text || '').replace(/\s+/g, ' ').trim()
  return known.includes(s) ? s : s.split('/').map((x) => x.trim()).filter(Boolean).join(SEP)
}

// { root, folders }: `root` — the views in no folder; `folders` — nodes { name, path, kids, views }. A folder stands where
// `folders` lists it; one not listed — where its first listed folder inside stands, else after the listed, as it comes.
// A parent is there even when only the folders inside it hold views
export function tree(views, folders = []) {
  const rank = new Map()
  folders.forEach((f, i) => f && !rank.has(f) && rank.set(f, i))
  const nodes = new Map()
  const top = []
  function node(path) {
    if (!nodes.has(path)) {
      const up = path.lastIndexOf(SEP)
      const n = { name: path.slice(up < 0 ? 0 : up + SEP.length), path, kids: [], views: [] }
      nodes.set(path, n)
      ;(up < 0 ? top : node(path.slice(0, up)).kids).push(n)
    }
    return nodes.get(path)
  }
  for (const f of rank.keys()) node(f)
  const root = []
  for (const v of views) (v.folder ? node(v.folder).views : root).push(v)
  const first = (n) => (rank.has(n.path) ? rank.get(n.path) : Math.min(Infinity, ...n.kids.map(first)))
  function order(list) {
    const r = new Map(list.map((n) => [n, first(n)]))
    list.sort((a, b) => (r.get(a) === r.get(b) ? 0 : r.get(a) - r.get(b)))
    list.forEach((n) => order(n.kids))
  }
  order(top)
  return { root, folders: top }
}
// every folder's path, a parent before what is inside it
export const paths = (folders) => folders.flatMap((f) => [f.path, ...paths(f.kids)])
// the folders as the rows of a list, each at its depth: [{ path, name, depth }]
export const rows = (folders, depth = 0) => folders.flatMap((f) => [{ path: f.path, name: f.name, depth }, ...rows(f.kids, depth + 1)])
// every path in the order where `path` has stepped `by` (-1 — up, 1 — down) among the folders beside it; null — nowhere to step
export function stepped(folders, path, by) {
  const walk = (list) => {
    const i = list.findIndex((f) => f.path === path), j = i + by
    const out = [...list]
    if (i >= 0 && j >= 0 && j < out.length) [out[i], out[j]] = [out[j], out[i]]
    return out.flatMap((f) => [f.path, ...walk(f.kids)])
  }
  const order = walk(folders)
  return order.join('\n') === paths(folders).join('\n') ? null : order
}
// how many views a folder holds, with the folders inside it: { path: n }
export function counts(views) {
  const n = {}
  for (const v of views) for (const p of chain(v.folder)) n[p] = (n[p] || 0) + 1
  return n
}

// a view found by a word — in its name, «для чого», tags, folder — and by a tag, if one is picked
export function hit(v, q = '', tag = '') {
  const w = low(q.trim())
  return (!tag || (v.tags || []).includes(tag)) && (!w || [v.title, v.about, v.folder, ...(v.tags || [])].some((s) => low(s).includes(w)))
}
// the tags of the views with how many views wear each, by the alphabet: [{ tag, n }]
export function tagsOf(views) {
  const n = {}
  for (const v of views) for (const t of new Set(v.tags || [])) n[t] = (n[t] || 0) + 1
  return Object.keys(n).sort((a, b) => a.localeCompare(b, 'uk')).map((tag) => ({ tag, n: n[tag] }))
}
