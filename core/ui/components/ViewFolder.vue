<script setup>
import { ref } from 'vue'

import Reveal from './Reveal.vue'
import ViewFolderHead from './ViewFolderHead.vue'
import ViewRow from './ViewRow.vue'

// one folder of the library (T315 §8): its head (ViewFolderHead) and its views. `name` — its path, `depth` — how deep it
// stands (T460 §6); `name` '' — the views in no folder: no head. The whole section takes a drop (`drag` — the folders' one
// useDragSort); a row is draggable only while its grip is held, so its words can still be selected and edited. `shut`
// (T497) — folded: only the head is left, and still takes a drop. A row that leaves for another folder gives up its id at
// once — the flash is for the row in the new place
defineProps({ name: { type: String, default: '' }, depth: { type: Number, default: 0 }, inner: Number,
              list: { type: Array, required: true }, total: Number, drag: { type: Object, required: true }, canDrag: Boolean, shut: Boolean, fixed: Boolean })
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
</script>

<template>
  <section class="vfold" :class="{ deep: depth }" :style="{ '--depth': depth }" v-bind="drag.zone(name, list.length)" @dragstart.capture="guard">
    <ViewFolderHead v-if="name" :path="name" :total :inner :shut :fixed />
    <Reveal :show="!shut">
      <TransitionGroup tag="ul" name="vrows" class="vfold-list" @before-leave="(el) => el.removeAttribute('id')">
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
.vfold-list { margin: 0; padding: 0; list-style: none; }
.vfold-empty { margin: 0; padding: .55rem .75rem; border: 1px dashed var(--bs-border-color); border-radius: .4rem; font-size: .8rem; color: var(--bs-secondary-color); }
/* rows come, go and change places gliding */
.vrows-enter-active, .vrows-leave-active, .vrows-move { transition: opacity .2s ease, transform .2s ease; }
.vrows-enter-from, .vrows-leave-to { opacity: 0; transform: translateY(-.35rem); }
@media (prefers-reduced-motion: reduce) { .vrows-enter-active, .vrows-leave-active, .vrows-move { transition: none; } }
</style>
