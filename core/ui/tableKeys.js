import { nextTick, onBeforeUnmount, onMounted } from 'vue'

import { toggleFocus } from './tableFocus.js'
import { fold, isFolded } from './viewFolds.js'
import { rowsOf, stand } from './viewSideKeys.js'
import { viewOf } from './viewStore.js'
import { chain } from './viewTree.js'

// the keys of /table (T510): V — the cursor into the side panel of views, opened for it; V there shuts the panel;
// F — «лише таблиця». By the place on the keyboard, whatever the layout; never while a field is typed in
const TYPING = 'input:not([type=checkbox], [type=radio]), textarea, select, [contenteditable]'  // a switch clicked keeps the focus: the keys go on
const panel = () => document.querySelector('.vside')

// the cursor on the view open, its folders unfolded for it; a search has left it out — on the first row
async function enter(root, slug) {
  const here = () => root.querySelector('.vs-open[aria-current="page"]')
  if (!here()) {
    chain(viewOf(slug)?.folder).filter(isFolded).forEach((p) => fold(p, false))
    await nextTick()
  }
  stand(here() || rowsOf(root)[0])
}

export function useTableKeys(t) {
  async function views() {
    const inside = panel()?.contains(document.activeElement)
    if (inside || !t.ui.side) t.toggleSide()
    if (inside) return
    await nextTick()
    if (panel()) enter(panel(), t.slug)
  }
  const acts = { KeyV: views, KeyF: toggleFocus }
  function key(e) {
    const act = acts[e.code]
    if (!act || e.metaKey || e.ctrlKey || e.altKey || e.shiftKey || e.target.closest?.(TYPING)) return
    e.preventDefault()
    if (!e.repeat) act()
  }
  onMounted(() => addEventListener('keydown', key))
  onBeforeUnmount(() => removeEventListener('keydown', key))
}
