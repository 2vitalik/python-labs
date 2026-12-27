<script setup>
import { computed, inject } from 'vue'

import { fold, isFolded } from '../viewFolds.js'
import { into } from '../viewSideDrag.js'
import Icon from './Icon.vue'
import IconChevron from './IconChevron.vue'
import ViewSideRow from './ViewSideRow.vue'

// a folder in the side panel (T460 §6): a click on its name folds it; a quiet count of the views in it and in the folders
// inside it — none for an empty one, which stands here too (T497). Inside — its views, then its folders, a step deeper.
// A view dragged onto it — its head or what is under it — goes into it
const p = defineProps({ node: { type: Object, required: true } })
const side = inject('viewSide')
const shut = computed(() => isFolded(p.node.path))
</script>

<template>
  <li class="vs-fold" v-bind="into(node.path, side.drop)">
    <button type="button" class="vs-head" :aria-expanded="!shut" :title="`${node.path} — ${shut ? 'розгорнути' : 'згорнути'}`" @click="fold(node.path, !shut)">
      <IconChevron :dir="shut ? 'right' : 'down'" :size="11" class="vs-chev" />
      <Icon name="folder" class="vs-fic" />
      <span class="vs-fname">{{ node.name }}</span>
      <span v-if="side.n[node.path]" class="vs-n" :title="`${side.n[node.path]} у папці й вкладених`">{{ side.n[node.path] }}</span>
    </button>
    <ul v-if="!shut" class="vs-in">
      <ViewSideRow v-for="v in node.views" :key="v.slug" :view="v" />
      <ViewSideFolder v-for="k in node.kids" :key="k.path" :node="k" />
    </ul>
  </li>
</template>

<style scoped>
.vs-fold { margin-top: .15rem; }
.vs-fold.drop-into { outline-offset: -2px; border-radius: .3rem; }
.vs-head { display: flex; align-items: center; gap: .3rem; width: 100%; padding: .18rem .3rem; border: 0; border-radius: .3rem; background: none;
           color: var(--bs-body-color); font-weight: 600; text-align: start; }
.vs-head:hover { background: var(--bs-tertiary-bg); }
.vs-head:focus-visible { outline: 2px solid var(--bs-primary); outline-offset: -2px; }
.vs-chev { flex-shrink: 0; color: var(--bs-secondary-color); }
.vs-fic { flex-shrink: 0; color: var(--bs-secondary-color); }
.vs-fname { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.vs-n { margin-left: auto; padding-left: .3rem; color: var(--bs-secondary-color); font-size: .72rem; font-weight: 400; }
.vs-in { margin: 0 0 0 .6rem; padding: 0 0 0 .3rem; border-left: 1px solid var(--bs-border-color-translucent); list-style: none; }
</style>
