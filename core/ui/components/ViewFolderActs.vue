<script setup>
import { computed, nextTick, onMounted, ref } from 'vue'

import { listKey } from '../listKeys.js'
import { addFolder, dropFolder, folderTree, moveFolder, renameFolder, stepFolder } from '../viewMove.js'
import { clash } from '../viewPlace.js'
import { SEP, leaf, parentOf, paths, stepped, within } from '../viewTree.js'
import BackRow from './BackRow.vue'
import FolderPick from './FolderPick.vue'
import Icon from './Icon.vue'
import ViewFolderDrop from './ViewFolderDrop.vue'
import ViewFolderName from './ViewFolderName.vue'

// what is done to a folder of views (T497, T514): a folder inside it, another name, another place — with all it holds — and
// a step up or down among the folders beside it. The menu turns into the small form the action needs. The library shows it
// in a panel at «⋯» (ViewFolderMenu.vue), the side panel of /table — in place of its tree (ViewSidePane.vue). The work is
// the owner's: `run(work)`, `work` answers with the path of the folder to look at after it, '' — the folder is gone. The
// side panel also gives `back` — its own way out, `start` — the form to open at once, and `drop` — the folder may go
const p = defineProps({ path: { type: String, required: true }, run: { type: Function, required: true }, start: { type: String, default: '' }, back: Function, drop: Boolean })
const TITLES = { '': 'Папка', sub: 'Підпапка в', name: 'Нова назва для', move: 'Куди покласти', drop: 'Прибрати' }
const mode = ref(p.start)
const menu = ref()
const folders = computed(() => folderTree().folders)
const can = (by) => !!stepped(folders.value, p.path, by)
const holds = computed(() => paths(folders.value).some((x) => x !== p.path && within(x, p.path)))
const taken = (into) => clash(folders.value, p.path, into)
const first = () => menu.value?.querySelector('button').focus({ preventScroll: true })
onMounted(() => p.back && first())  // a form stands in its own field or first row by itself
async function leave() {
  if (mode.value === p.start) return p.back()
  mode.value = ''
  await nextTick()
  first()
}
const make = (name) => p.run(async () => {
  const path = p.path + SEP + name
  await addFolder(path)
  return path
})
const rename = (name) => p.run(async () => (name === leaf(p.path) ? p.path : renameFolder(p.path, name)))
const move = (into) => p.run(() => moveFolder(p.path, into))
const step = (by) => p.run(async () => (await stepFolder(p.path, by), p.path))
const gone = () => p.run(async () => (await dropFolder(p.path), ''))
</script>

<template>
  <div class="vfa">
    <BackRow v-if="mode || back" @click="leave">{{ TITLES[mode] }} «{{ path }}»</BackRow>
    <div v-if="!mode" ref="menu" class="menu" @keydown="listKey">
      <button type="button" @click="mode = 'sub'"><Icon name="plus" class="add" /> Підпапка</button>
      <button type="button" @click="mode = 'name'"><Icon name="pencil" /> Перейменувати</button>
      <button type="button" @click="mode = 'move'"><Icon name="folderin" /> Перемістити…</button>
      <button type="button" :disabled="!can(-1)" @click="step(-1)"><Icon name="up" /> Вище</button>
      <button type="button" :disabled="!can(1)" @click="step(1)"><Icon name="down" /> Нижче</button>
      <button v-if="drop" type="button" :disabled="holds" @click="mode = 'drop'"><Icon name="trash" /> Прибрати…<small v-if="holds">спершу перенеси підпапки</small></button>
    </div>
    <ViewFolderName v-else-if="mode === 'sub'" key="sub" :path sub @save="make" />
    <ViewFolderName v-else-if="mode === 'name'" key="name" :path @save="rename" />
    <FolderPick v-else-if="mode === 'move'" :at="parentOf(path)" :skip="path" :clash="taken" top="на верхній рівень" @pick="move" />
    <ViewFolderDrop v-else :path @yes="gone" @no="leave" />
  </div>
</template>

<style scoped>
.menu > * { display: flex; align-items: center; gap: .5rem; width: 100%; padding: .3rem .5rem; border: 0; border-radius: .3rem; background: none;
            color: var(--bs-body-color); font-size: .875rem; font-weight: 400; text-align: start; }
.menu > *:hover:not(:disabled) { background: var(--bs-tertiary-bg); }
.menu > *:disabled { opacity: .4; }
.menu > *:has(small) { opacity: .7; }  /* why it cannot be pressed is to be read */
.menu small { font-size: .72rem; }
.menu .icon { color: var(--bs-secondary-color); }
.menu .icon.add { color: var(--act-add); }
</style>
