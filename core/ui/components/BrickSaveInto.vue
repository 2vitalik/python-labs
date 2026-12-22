<script setup>
import { computed, onMounted, ref, useId } from 'vue'

import { partText, sizeText, viewsText } from '../brickWords.js'
import { plural } from '../plural.js'
import { useTable } from '../tableCtx.js'

// «оновити наявну» of «Зберегти як цеглинку» (T474): a ready brick of the kind picked to take what is set here instead of
// what it holds — and before it is written, how much it held and will hold, what is in it now and the views that change
// with it. `first` — picked at start
const props = defineProps({ kind: { type: String, required: true }, first: { type: String, default: '' } })
const emit = defineEmits(['done'])
const t = useTable()
const id = useId()
const pick = ref(props.first)
const busy = ref(false)
const error = ref('')
const ready = computed(() => t.ready(props.kind))
const picked = computed(() => ready.value.find((b) => b.slug === pick.value))
const says = (b) => partText(props.kind, b.part, t.cols, t.state.lab)
const list = ref()
// the brick picked at start may lie below the list's fold: its line in sight (only the list scrolls, not the page)
onMounted(() => {
  const row = list.value?.querySelector('.bsi-row.on')
  if (row) list.value.scrollTop = row.offsetTop - list.value.clientHeight / 2
})
const change = computed(() => {
  const uses = t.usesOf(picked.value)
  const n = uses.length
  const names = uses.slice(0, 6).map((v) => `«${v.title}»`).join(', ') + (n > 6 ? ` і ще ${n - 6}` : '')
  return n ? `Зміниться в ${n} ${plural(n, 'виді', 'видах', 'видах')}: ${names}` : 'Її ще не називає жоден вид'
})

async function save() {
  if (!picked.value || busy.value) return
  busy.value = true
  error.value = ''
  try {
    await t.rewriteBrick(picked.value)
    emit('done')
  } catch (e) {
    error.value = e.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <form @submit.prevent="save">
    <div ref="list" class="bsi-list">
      <label v-for="b in ready" :key="b.slug" class="bsi-row" :class="{ on: pick === b.slug }" :title="says(b)">
        <input v-model="pick" type="radio" class="form-check-input m-0" :name="id" :value="b.slug" :disabled="busy">
        <span class="bsi-t">{{ b.title }}</span><span class="bsi-n">{{ viewsText(t.usesOf(b).length) }}</span>
      </label>
    </div>
    <div class="bsi-say">
      <template v-if="picked">
        <div class="bsi-change">Було {{ sizeText(kind, picked.part) }} → стане {{ sizeText(kind, t.cut(kind)) }}. {{ change }}</div>
        <div class="bsi-now">Зараз у ній: {{ says(picked) }}</div>
      </template>
      <template v-else>Обери цеглинку — тут буде, у яких видах вона зміниться</template>
    </div>
    <div class="d-flex gap-2 mt-2">
      <button type="submit" class="btn btn-sm btn-success" :disabled="busy || !picked" :title="picked ? null : 'Обери цеглинку'">Оновити цеглинку</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" @click="emit('done')">Скасувати</button>
    </div>
    <div v-if="error" class="small text-danger mt-1">{{ error }}</div>
  </form>
</template>

<style scoped>
.bsi-list { position: relative; max-height: 9rem; overflow-y: auto; }
.bsi-row { display: flex; align-items: center; gap: .4rem; margin: 0; padding: .1rem .3rem; border-radius: .3rem; font-size: .82rem; cursor: pointer; }
.bsi-row:hover { background: var(--bs-tertiary-bg); }
.bsi-row.on .bsi-t { font-weight: 600; }
.bsi-t { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.bsi-n { flex-shrink: 0; margin-left: auto; color: var(--bs-secondary-color); font-size: .7rem; white-space: nowrap; }
.bsi-say { margin-top: .4rem; color: var(--bs-secondary-color); font-size: .76rem; line-height: 1.35; overflow-wrap: anywhere; }
.bsi-change { color: var(--bs-body-color); }
.bsi-now { margin-top: .15rem; }
</style>
