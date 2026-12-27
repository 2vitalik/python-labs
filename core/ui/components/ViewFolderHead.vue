<script setup>
import { inject } from 'vue'

import { ALL_KEY, toAll } from '../allkey.js'
import { fold, foldAll } from '../viewFolds.js'
import { folderTree } from '../viewMove.js'
import { setFolders } from '../viewStore.js'
import { leaf, paths, renamed } from '../viewTree.js'
import DelButton from './DelButton.vue'
import Icon from './Icon.vue'
import IconChevron from './IconChevron.vue'
import InlineText from './InlineText.vue'
import ViewFolderMenu from './ViewFolderMenu.vue'

// the head of a folder in the library (T497): a click folds it — `shut`; so its name is changed by a double click, and a
// single one on the name waits a moment for the second. The count is of its views with the folders inside it (`inner` of
// them); «⋯» — what else is done to it; an empty one can go. A click in the menu or in the trash's panel is theirs: the
// panel is gone from the page before the click would reach the head. `fixed` — a search shows all it finds: nothing folds
const props = defineProps({ path: { type: String, required: true }, total: Number, inner: Number, shut: Boolean, fixed: Boolean })
const lib = inject('viewsLib')
const rename = (to) => setFolders({ rename: [props.path, renamed(props.path, to)] })
const remove = () => lib.act(() => setFolders({ rename: [props.path, ''] }))
const flip = (e) => (toAll(e) ? foldAll(paths(folderTree().folders), !props.shut) : fold(props.path, !props.shut))
let wait = 0
let folded = false  // the first click of a slow double one has folded already
function click(e) {
  clearTimeout(wait)
  if (props.fixed || e.target.closest('input')) return
  if (!e.target.closest('.inl')) return flip(e)
  if (e.detail > 1) {  // the second click of a double one: the name opens, and what the first click did is taken back
    if (folded) flip(e)
    folded = false
    return
  }
  folded = false
  wait = setTimeout(() => { flip(e); folded = true }, 230)
}
</script>

<template>
  <h2 :id="`folder-${path}`" class="vfold-head" :class="{ fixed }" :aria-expanded="!shut"
      :title="fixed ? 'Пошук показує все знайдене — папки не згортаються' : `${path} — ${shut ? 'розгорнути' : 'згорнути'} · ${ALL_KEY}-клік — усі папки`"
      @click="click">
    <IconChevron :dir="shut ? 'right' : 'down'" :size="12" class="vfold-chev" />
    <Icon name="folder" />
    <InlineText :value="leaf(path)" :save="rename" can dbl required />
    <span class="vfold-n" :title="inner ? 'видів у папці й вкладених' : null">{{ total }}</span>
    <ViewFolderMenu :path class="vfold-more" @click.stop />
    <DelButton v-if="!total && !inner" :what="`папку «${path}»`" note="у ній нема жодного виду" title="Прибрати порожню папку" @click.stop @yes="remove" />
  </h2>
</template>

<style scoped>
.vfold-head { display: flex; align-items: center; gap: .4rem; margin: 0 0 .15rem; padding: .1rem .2rem; border-radius: .3rem; font-size: 1rem; font-weight: 600; cursor: pointer; }
.vfold-head:hover { background: color-mix(in srgb, var(--bs-tertiary-bg) 70%, transparent); }
.vfold-head.fixed { cursor: default; }
.vfold-head > .icon, .vfold-chev { flex: none; color: var(--bs-secondary-color); }
.vfold-head.fixed .vfold-chev { opacity: .3; }
.vfold-n { font-size: .8rem; font-weight: 400; color: var(--bs-secondary-color); }
.vfold-more :deep(.vfm) { opacity: .45; }
.vfold-head:hover .vfold-more :deep(.vfm), .vfold-more :deep(.vfm.lit), .vfold-more :deep(.vfm:focus-visible) { opacity: 1; }
</style>
