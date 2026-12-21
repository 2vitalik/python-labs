import * as api from './api.js'
import { store } from './viewStore.js'

// the bricks of views (T474) in the store /table and its library share: `store.data.bricks`, read with the table; every
// change goes to the API and its answer comes back into the list
function put(b) {
  const i = store.data.bricks.findIndex((x) => x.slug === b.slug)
  if (i < 0) store.data.bricks.push(b)
  else store.data.bricks[i] = b
  return b
}
export const createBrick = async (body) => put(await api.postBrick(body))
export const saveBrick = async (slug, patch) => put(await api.putBrick(slug, patch))  // a new `part` — in every view that names it
export const archiveBrick = async (slug, on = true) => put(await api.archiveBrick(slug, on))
export async function orderBricks(slugs) {
  store.data.bricks = (await api.orderBricks(slugs)).bricks
}
