import { computed, nextTick, reactive } from 'vue'

import { addFolder, folderTree, moveView, outFolder, seatView, stepFolder, stepView } from './viewMove.js'
import { clash } from './viewPlace.js'
import { stand } from './viewSideKeys.js'
import { busy, sideQueue } from './viewSideQueue.js'
import { liveViews, viewOf } from './viewStore.js'
import { SEP, counts, parentOf, pathOf, paths } from './viewTree.js'

// what the side panel of /table changes in the tree of views (T514): a view or a folder moved by a key, a folder's menu, the
// choice «куди», a new folder. The parts of the panel share it — inject('viewSide'). `pane` — what stands in place of the
// tree: { id, slug | path, start, keys, top, tall }, `start` — the form of the folder's menu opened at once, `keys` — by a key,
// `top` — how far the tree was scrolled, `tall` — the panel's height, kept meanwhile: the page does not move; `fresh` — the
// name of a new folder being typed: { id, text, start }; `n` — how many views each folder holds. An id — `view:<slug>` ·
// `folder:<path>` · '' — is what the cursor stands on
const read = (id) => (id.startsWith('view:') ? { slug: id.slice(5) } : { path: id.slice(7) })

export function sideEdit(t, root) {
  const n = computed(() => counts(liveViews()))
  const side = reactive({ error: '', pane: null, fresh: null, n, press, menu, back, run, put, drop, type, create, cancel })
  const { row, change, plain } = sideQueue(root, side, t.flash)
  const tree = () => root.value?.querySelector('.vside-in')

  async function step(id, by) {
    const { slug, path } = read(id)
    await (slug ? stepView(slug, by) : stepFolder(path, by))
  }
  async function seat(slug, folder) {
    await seatView(slug, folder)
    t.flash(`view:${slug}`)
  }
  async function out(id) {
    const { slug, path } = read(id), holder = slug ? viewOf(slug).folder : parentOf(path)
    if (!holder) return
    if (slug) return seat(slug, parentOf(holder))
    if (clash(folderTree().folders, path, parentOf(holder))) side.error = 'там уже є папка з такою назвою'
    else return `folder:${await outFolder(path)}`
  }
  function open(id, start, keys = true) {
    if (root.value) side.pane = { ...read(id), id, start, keys, top: tree().scrollTop, tall: root.value.getBoundingClientRect().height }
  }
  function type(id = '') {
    const { slug, path } = read(id), at = slug ? viewOf(slug).folder : path
    const start = at ? at + SEP : ''
    side.fresh = { id, start, text: start }
  }
  const ACTS = { up: (id) => step(id, -1), down: (id) => step(id, 1), out, into: (id) => open(id, 'move'), name: (id) => open(id, 'name'), new: type }

  // a key held down skips what does not keep up; one pressed anew waits for its turn
  function press(act, id, repeat) {
    if (!repeat || !busy()) change(id, ACTS[act])
  }
  function menu(path, e) {
    change(`folder:${path}`, (id) => open(id, '', !e.detail))  // no `detail` — «⋯» was pressed by Enter
  }
  // the tree again, as it stood, the cursor on what the pane was about
  async function back() {
    const { id, top } = side.pane
    side.pane = null
    await nextTick()
    if (!tree()) return
    tree().scrollTop = top
    row(id)?.focus({ preventScroll: true, focusVisible: true })
  }
  // what the pane has chosen: `work` answers with the path the folder now has, '' — it is gone
  function run(work) {
    const { id } = side.pane
    back()
    change(id, async () => {
      const path = await work()
      return path && `folder:${path}`
    })
  }
  function put(slug, folder) {
    back()
    change(`view:${slug}`, () => seat(slug, folder))
  }
  // a view dragged onto a folder, '' — onto the list
  function drop(slug, folder) {
    if (viewOf(slug)?.folder !== folder) plain(async () => (await moveView(slug, folder), t.flash(`view:${slug}`)))
  }
  function create() {
    const { id, text } = side.fresh
    side.fresh = null
    change(id, async () => {
      const path = pathOf(text, paths(folderTree().folders))
      if (!path) return
      await addFolder(path)
      return `folder:${path}`
    })
  }
  async function cancel() {
    const { id } = side.fresh
    side.fresh = null
    await nextTick()
    stand(row(id) || root.value.querySelector('.vsn'))
  }
  return side
}
