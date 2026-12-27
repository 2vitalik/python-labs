<script setup>
import { inject, ref } from 'vue'

import { ALL_KEY, toAll } from '../allkey.js'
import { fold, foldAll, refold } from '../viewFolds.js'
import { folderTree } from '../viewMove.js'
import { setFolders } from '../viewStore.js'
import { paths, renamed } from '../viewTree.js'
import DelButton from './DelButton.vue'
import Icon from './Icon.vue'
import IconChevron from './IconChevron.vue'
import InlineText from './InlineText.vue'
import Reveal from './Reveal.vue'
import ViewFolderMenu from './ViewFolderMenu.vue'
import ViewRow from './ViewRow.vue'

// one folder of the library (T315 §8): its name renamed in place with all its views and the folders inside it, the count —
// with theirs; an empty one can go. `name` — its path, `label` — its own name, `depth` — how deep it stands (T460 §6);
// `name` '' — the views in no folder: no head. The whole section takes a drop (`drag` — the folders' one useDragSort);
// a row is draggable only while its grip is held, so its words can still be selected and edited. A click on the head
// folds it (T497) — `shut`: only the head is left, and still takes a drop; so the name is changed by a double click, and a
// single one on the name waits a moment for the second; «⋯» — what else is done to the folder
const props = defineProps({ name: { type: String, default: '' }, label: String, depth: { type: Number, default: 0 }, inner: Number,
                            list: { type: Array, required: true }, total: Number, drag: { type: Object, required: true }, canDrag: Boolean, shut: Boolean, fixed: Boolean })
const lib = inject('viewsLib')
const armed = ref('')  // the row whose grip is down
function grab(slug) {
  armed.value = slug
  addEventListener('mouseup', () => (armed.value = ''), { once: true })
}
// a link or selected words dragged out of a row would start moving the row: only the grip does
function guard(e) {
  if (armed.value) return
  e.preventDefault()
  e.stopPropagation()
}
const rename = (to) => setFolders({ rename: [props.name, renamed(props.name, to)] }).then(() => refold(props.name, renamed(props.name, to)))
const remove = () => lib.act(() => setFolders({ rename: [props.name, ''] }))
const flip = (e) => (toAll(e) ? foldAll(paths(folderTree().folders), !props.shut) : fold(props.name, !props.shut))
let wait = 0
const hold = () => clearTimeout(wait)
function click(e) {
  hold()
  if (props.fixed || e.target.closest('.iact, .pop, input')) return
  if (e.target.closest('.inl')) wait = setTimeout(flip, 230, e)
  else flip(e)
}
</script>

<template>
  <section class="vfold" :class="{ deep: depth }" :style="{ '--depth': depth }" v-bind="drag.zone(name, list.length)" @dragstart.capture="guard">
    <h2 v-if="name" :id="`folder-${name}`" class="vfold-head" :class="{ fixed }" :aria-expanded="!shut"
        :title="fixed ? 'Пошук показує все знайдене — папки не згортаються' : `${name} — ${shut ? 'розгорнути' : 'згорнути'} · ${ALL_KEY}-клік — усі папки`"
        @click="click" @dblclick.capture="hold">
      <IconChevron :dir="shut ? 'right' : 'down'" :size="12" class="vfold-chev" />
      <Icon name="folder" />
      <InlineText :value="label || name" :save="rename" can dbl required />
      <span class="vfold-n" :title="inner ? 'видів у папці й вкладених' : null">{{ total }}</span>
      <ViewFolderMenu :path="name" />
      <DelButton v-if="!total && !inner" :what="`папку «${name}»`" note="у ній нема жодного виду" title="Прибрати порожню папку" @yes="remove" />
    </h2>
    <Reveal :show="!shut">
      <TransitionGroup tag="ul" name="vrows" class="vfold-list">
        <ViewRow v-for="(v, i) in list" :key="v.slug" :view="v" :can-drag v-bind="drag.item(i, name)" :draggable="armed === v.slug"
                 @grab="grab(v.slug)" @dragend="armed = ''" />
      </TransitionGroup>
      <p v-if="!list.length" class="vfold-empty">{{ name ? 'перетягни сюди вид' : 'перетягни сюди вид, щоб вийняти його з папки' }}</p>
    </Reveal>
  </section>
</template>

<style scoped>
.vfold { padding-bottom: .25rem; border-radius: .4rem; }
.vfold + .vfold { margin-top: 1.1rem; }
/* a folder inside a folder: a step in, a thin line down its side ties it to the one over it */
.vfold.deep { margin-left: calc(var(--depth) * 1.4rem); padding-left: .7rem; border-left: 2px solid var(--bs-border-color-translucent); border-radius: 0 .4rem .4rem 0; }
.vfold + .vfold.deep { margin-top: .6rem; }
.vfold-head { display: flex; align-items: center; gap: .4rem; margin: 0 0 .15rem; padding: .1rem .2rem; border-radius: .3rem; font-size: 1rem; font-weight: 600; cursor: pointer; }
.vfold-head:hover { background: color-mix(in srgb, var(--bs-tertiary-bg) 70%, transparent); }
.vfold-head.fixed { cursor: default; }
.vfold-head > .icon, .vfold-chev { flex: none; color: var(--bs-secondary-color); }
.vfold-head.fixed .vfold-chev { opacity: .3; }
.vfold-head :deep(.vfm) { opacity: .45; }
.vfold-head:hover :deep(.vfm), .vfold-head :deep(.vfm.lit), .vfold-head :deep(.vfm:focus-visible) { opacity: 1; }
.vfold-n { font-size: .8rem; font-weight: 400; color: var(--bs-secondary-color); }
.vfold-list { margin: 0; padding: 0; list-style: none; }
.vfold-empty { margin: 0; padding: .55rem .75rem; border: 1px dashed var(--bs-border-color); border-radius: .4rem; font-size: .8rem; color: var(--bs-secondary-color); }
/* rows come, go and change places gliding */
.vrows-enter-active, .vrows-leave-active, .vrows-move { transition: opacity .2s ease, transform .2s ease; }
.vrows-enter-from, .vrows-leave-to { opacity: 0; transform: translateY(-.35rem); }
@media (prefers-reduced-motion: reduce) { .vrows-enter-active, .vrows-leave-active, .vrows-move { transition: none; } }
</style>
