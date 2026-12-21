<script setup>
import { computed, ref, useId, watch } from 'vue'

import { useTable } from '../tableCtx.js'
import { DRAFTS, liveViews } from '../viewStore.js'
import Icon from './Icon.vue'
import Pop from './Pop.vue'
import ViewName from './ViewName.vue'

// «як новий вид» (T460 §6): what is on screen becomes a view of its own, the open one stays as saved. A name — an emoji at
// its start is the icon, none typed — the open view's goes — and a folder: the open view's, else «Чернетки»; a nested one
// is typed as a path. `v-model` — the panel open: a step's card opens it too. `main` — the one green way on (a site's view)
const open = defineModel({ type: Boolean, default: false })
defineProps({ label: { type: String, default: 'Як новий вид' }, tip: { type: String, default: 'Те, що на екрані, — окремим видом; цей лишиться, як був збережений' }, main: Boolean })
const t = useTable()
const id = useId()
const folder = ref('')
const folders = computed(() => [...new Set([DRAFTS, ...(t.data.prefs.folders || []), ...liveViews().map((v) => v.folder).filter(Boolean)])])
const path = (s) => s.split('/').map((p) => p.trim()).filter(Boolean).join(' / ')  // «Кінець семестру/Лаба 3» as the server spells it
watch(open, (on) => on && (folder.value = t.view.folder || DRAFTS), { immediate: true })

async function fork({ title, emoji }) {
  await t.fork({ title, emoji: emoji || t.view.emoji, folder: path(folder.value) || DRAFTS })
  open.value = false
}
</script>

<template>
  <Pop v-model="open" width="22rem">
    <template #trigger="{ toggle }">
      <button type="button" class="btn btn-sm" :class="main ? 'btn-success' : 'btn-outline-secondary'" :title="tip" @click="toggle">
        <Icon name="plus" /> <span class="lbl">{{ label }}</span></button>
    </template>
    <ViewName :go="fork" @cancel="open = false">
      <div class="input-group input-group-sm" title="Папка; вкладена — шляхом: «Кінець семестру / Лаба 3»">
        <span class="input-group-text"><Icon name="folder" /></span>
        <input v-model="folder" class="form-control" :list="id" placeholder="Папка" aria-label="Папка">
      </div>
      <datalist :id><option v-for="f in folders" :key="f" :value="f" /></datalist>
    </ViewName>
  </Pop>
</template>
