import { nextTick } from 'vue'

import { repaths } from './viewMove.js'
import { rowOf, rowsOf, stand } from './viewSideKeys.js'
import { load, store } from './viewStore.js'
import { within } from './viewTree.js'

// the changes of the side panel of views one after another (T514): an order is told to the page at once and replaced by the
// server's answer, so two of them on the way would throw a row back. The queue is the page's own: the panel shut and
// opened again goes on with it
let last = Promise.resolve()
let going = 0
export const busy = () => going > 0
function queue(job) {
  going++
  return (last = last.then(job).catch(console.error).finally(() => going--))  // one that broke does not stop those after it
}
// what an id named when its key was pressed — by the path its folder has now
const follow = (id, from) => repaths.slice(from).reduce((x, [old, now]) => (within(x, `folder:${old}`) ? `folder:${now}${x.slice(7 + old.length)}` : x), id)

// `root` — the ref of the panel, `side.error` — where a failure is told: the state is then read from the server again
export function sideQueue(root, side, flash) {
  const row = (id) => root.value && rowOf(root.value, id)
  async function attempt(work) {
    side.error = ''
    try {
      return await work()
    } catch (e) {
      side.error = e.message  // at once: the table is read again for seconds
      await load()
      store.error = ''  // no network at all: it is told here, not over the page that still has its data
    }
  }
  // the cursor on `id`, or on the row `i` once there is no such — on the last one, if there is no `i` either; a row moved in
  // the DOM loses the focus. One that has gone on from `was` meanwhile stays where it is
  async function hold(id, was = id, i = -1) {
    await nextTick()
    const at = document.activeElement
    if (root.value && (!at || at === document.body || at === row(was))) stand(row(id) || rowsOf(root.value).slice(0, i + 1).at(-1))
  }
  return {
    row,
    plain: (work) => queue(() => attempt(work)),
    // `work(id)` answers with the id the cursor is to stand on, if it is another one: that one lights up
    change(asked, work) {
      const from = repaths.length
      return queue(async () => {
        const id = follow(asked, from), i = root.value ? rowsOf(root.value).indexOf(row(id)) : -1
        const doing = attempt(() => work(id))
        await hold(id)  // an order is seen before the server's answer: the next key finds its row
        const now = (await doing) ?? id
        if (now && now !== id) flash(now)
        await hold(now, id, i)
      })
    },
  }
}
