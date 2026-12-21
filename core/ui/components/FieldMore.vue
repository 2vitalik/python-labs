<script setup>
import { computed } from 'vue'

import { vHint } from '../hint.js'
import { watchable } from '../tableCatalog.js'
import { useTable } from '../tableCtx.js'
import Reveal from './Reveal.vue'

// what one's own column says and where it stands (T470 §5), written into the form's `form`: its about — the catalog's
// line and the header's hint; a checkmark on a student may watch a date column of the table — a later date there says
// «є нове»; «у всіх видах зі „Свої“» — or only in the views it was put in
const props = defineProps({ form: { type: Object, required: true } })
const t = useTable()
const dates = computed(() => watchable(t?.cols || []))
const gone = computed(() => !!props.form.watch && !dates.value.some((c) => c.key === props.form.watch))  // set before, the column since gone
const watching = computed(() => props.form.type === 'bool' && props.form.scope === 'student')
</script>

<template>
  <div class="fm">
    <textarea v-model="form.about" class="form-control form-control-sm" rows="2" maxlength="300" aria-label="Опис"
              placeholder="Опис: що означає колонка — видно в каталозі й під мишкою на заголовку"></textarea>
    <Reveal :show="watching">
      <label class="fm-line">є нове, коли пізніша дата в колонці:
        <select v-model="form.watch" class="form-select form-select-sm fm-watch">
          <option value="">не стежити</option>
          <option v-for="c in dates" :key="c.key" :value="c.key">{{ c.icon }} {{ c.name }}</option>
          <option v-if="gone" :value="form.watch">{{ form.watch }} — колонки вже нема</option>
        </select></label>
    </Reveal>
    <label v-hint="'Увімкнено — колонка стоїть у кожному виді, де є «Свої»; вимкнено — лише там, куди її додано'" class="fm-line fm-spread">
      <span class="form-check form-switch m-0 p-0"><input v-model="form.spread" class="form-check-input m-0" type="checkbox" role="switch"></span>
      у всіх видах зі „Свої“</label>
  </div>
</template>

<style scoped>
.fm textarea { resize: vertical; font-size: .8rem; }
.fm-line { display: flex; flex-wrap: wrap; align-items: center; gap: .1rem .4rem; margin: .35rem 0 0; color: var(--bs-secondary-color); font-size: .78rem; }
.fm-watch { width: auto; max-width: 100%; min-width: 0; flex: 0 1 auto; font-size: .78rem; }
.fm-spread { cursor: pointer; }
.fm-spread .form-switch { min-height: 0; font-size: .85rem; }
</style>
