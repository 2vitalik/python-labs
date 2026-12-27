import { SEP, leaf, paths, within } from './viewTree.js'

// where a view or a folder comes to stand among the others (T514), with no Vue in it: each answers with the whole new
// order — what the server is told — or with null when nothing would move
const inFolder = (v, folder) => (v.folder || '') === folder

// the slugs of all views once `slug` has changed places with the nearest view of its own folder, `by` -1 — up, 1 — down
export function swapped(views, slug, by) {
  const at = views.findIndex((v) => v.slug === slug)
  if (at < 0) return null
  let to = at + by
  while (views[to] && !inFolder(views[to], views[at].folder || '')) to += by
  if (!views[to]) return null
  const out = views.map((v) => v.slug)
  ;[out[at], out[to]] = [out[to], out[at]]
  return out
}
// the slugs of all views with `slug` right after the last view of `folder`; null — none of them stands after it already
export function lastIn(views, slug, folder) {
  const all = views.map((v) => v.slug)
  const last = views.findLastIndex((v) => v.slug !== slug && inFolder(v, folder))
  if (last < all.indexOf(slug)) return null
  const out = all.filter((s) => s !== slug)
  out.splice(last, 0, slug)  // `last` counted `slug` too, so here it is the place after
  return out
}
// every folder's path with `path`, and all inside it, right after the folder `holder` and what that one holds
export function after(all, path, holder) {
  const mine = all.filter((p) => within(p, path)), rest = all.filter((p) => !within(p, path))
  rest.splice(rest.findLastIndex((p) => within(p, holder)) + 1, 0, ...mine)
  return rest
}
// true — `into` holds another folder of that name (`name` — once `path` is called so): the two would become one
export function clash(folders, path, into, name = leaf(path)) {
  const now = [into, name].filter(Boolean).join(SEP)
  return now !== path && paths(folders).includes(now)
}
