<script setup>
import { computed, inject, nextTick, ref, watch } from 'vue'

import { flash } from '../anchors.js'
import { addFolder, folderTree, moveFolder, stepFolder } from '../viewMove.js'
import { SEP, parentOf, pathOf, paths, stepped, under } from '../viewTree.js'
import FolderPick from './FolderPick.vue'
import Icon from './Icon.vue'
import Pop from './Pop.vue'

// «⋯» at a folder of the library (T497): a folder inside it, another place for it — with all it holds — and a step up or
// down among the folders beside it. The menu turns into the small form the action needs: the page under it does not move
const props = defineProps({ path: { type: String, required: true } })
const lib = inject('viewsLib')
const open = ref(false)
const mode = ref('')  // '' — the menu · 'sub' — the name of a folder inside · 'move' — where to
const name = ref('')
const field = ref()
watch(open, (on) => {
  if (on) return
  mode.value = ''
  name.value = ''
})
const can = (by) => !!stepped(folderTree().folders, props.path, by)
const sub = computed(() => pathOf(name.value))
async function show(what) {
  mode.value = what
  await nextTick()
  field.value?.focus()
}
// the menu shuts, the folder lights up where it now stands
const run = (work) => lib.act(async () => {
  open.value = false
  const path = await work()
  await nextTick()
  flash(`folder-${path}`, { near: true })
})
function make() {
  const path = props.path + SEP + sub.value  // the menu shut empties the name
  return sub.value && run(async () => (await addFolder(path), path))
}
// a folder of the same name already stands there: the two would become one
const clash = (into) => under(props.path, into) !== props.path && paths(folderTree().folders).includes(under(props.path, into))
const step = (by) => run(async () => (await stepFolder(props.path, by), props.path))
</script>

<template>
  <Pop v-model="open" width="16rem">
    <template #trigger="{ toggle }">
      <button type="button" class="iact vfm" :class="{ lit: open }" title="Дії з папкою: підпапка, перемістити, вище, нижче" :aria-expanded="open" @click.stop="toggle">
        <Icon name="more" /></button>
    </template>
    <div v-if="!mode" class="menu">
      <button type="button" @click="show('sub')"><Icon name="plus" class="add" /> Підпапка</button>
      <button type="button" @click="show('move')"><Icon name="folderin" /> Перемістити…</button>
      <button type="button" :disabled="!can(-1)" @click="step(-1)"><Icon name="up" /> Вище</button>
      <button type="button" :disabled="!can(1)" @click="step(1)"><Icon name="down" /> Нижче</button>
    </div>
    <template v-else>
      <button type="button" class="back" @click="mode = ''"><Icon name="left" /> {{ mode === 'sub' ? `Підпапка в «${path}»` : `Куди покласти «${path}»` }}</button>
      <form v-if="mode === 'sub'" class="d-flex align-items-center gap-1" @submit.prevent="make">
        <input ref="field" v-model="name" class="form-control form-control-sm" placeholder="назва підпапки" aria-label="Назва підпапки">
        <button type="submit" class="iact add" :disabled="!sub" title="Створити"><Icon name="plus" /></button>
      </form>
      <FolderPick v-else :at="parentOf(path)" :skip="path" :clash top="на верхній рівень" @pick="(into) => run(() => moveFolder(path, into))" />
    </template>
  </Pop>
</template>

<style scoped>
.vfm.lit { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
.menu > * { display: flex; align-items: center; gap: .5rem; width: 100%; padding: .3rem .5rem; border: 0; border-radius: .3rem; background: none;
            color: var(--bs-body-color); font-size: .875rem; font-weight: 400; text-align: start; }
.menu > *:hover:not(:disabled) { background: var(--bs-tertiary-bg); }
.menu > *:disabled { opacity: .4; }
.menu .icon { color: var(--bs-secondary-color); }
.menu .icon.add { color: var(--act-add); }
.back { display: flex; align-items: center; gap: .3rem; max-width: 100%; margin-bottom: .35rem; padding: 0; border: 0; background: none;
        color: var(--bs-secondary-color); font-size: .8rem; font-weight: 400; text-align: start; }
.back:hover { color: var(--bs-body-color); }
.iact:disabled { opacity: .35; }
</style>
