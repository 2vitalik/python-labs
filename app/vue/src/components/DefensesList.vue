<script setup>
import { computed, onMounted, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import { getDefenses } from '../api.js'
import { isToday, loadVocab, vocab } from '../defense.js'
import DefenseRow from './DefenseRow.vue'
import DefenseStart from './DefenseStart.vue'
import '../defense.css'

// the teacher's defenses (T327 §5): the ones going on and the planned first, then the slot (the queue, T448), then today's
// and the rest, the newest above; a new one starts here
const list = ref(null)
const starting = ref(false)
const error = ref('')
const ahead = computed(() => [
  ['Тривають', list.value.filter((d) => d.started_at && !d.ended_at)],
  ['Заплановано', list.value.filter((d) => !d.started_at && !d.ended_at)],
].filter(([, rows]) => rows.length))
const groups = computed(() => [
  ['Сьогодні', list.value.filter((d) => d.ended_at && isToday(d.started_at))],
  ['Раніше', list.value.filter((d) => d.ended_at && !isToday(d.started_at))],
].filter(([, rows]) => rows.length))
const waiting = computed(() => list.value.reduce((n, d) => n + d.counts.answered, 0))
// grades that may still go up (T441): to count again later — and how many students already said «мене влаштовує»
const open = computed(() => list.value.filter((d) => d.told?.grade !== undefined && !d.told.final))
const takes = computed(() => open.value.filter((d) => d.wish?.state === 'take').length)

onMounted(async () => {
  try {
    await loadVocab()
    list.value = await getDefenses()
  } catch (e) {
    error.value = e.message
  }
})
</script>

<template>
  <div>
    <div class="d-flex flex-wrap align-items-center gap-2 mb-2">
      <h1 class="h3 mb-0 me-auto">Захисти</h1>
      <span v-if="list && open.length" class="dhint" title="Надіслані оцінки, що ще можуть зрости; ✓ — студент відповів «мене влаштовує»">
        <Icon name="up" /> може зрости: {{ open.length }}<template v-if="takes"> · <Icon name="check" /> просять остаточну: {{ takes }}</template></span>
      <span v-if="list && waiting" class="dhint"><Icon name="clock" /> відповідей чекають перевірки: {{ waiting }}</span>
      <button v-if="!starting" type="button" class="btn btn-sm btn-add" :disabled="!vocab" @click="starting = true"><Icon name="plus" /> Почати захист</button>
    </div>
    <DefenseStart v-if="starting" @cancel="starting = false" @added="(d) => list?.unshift(d)" />
    <div v-if="error" class="alert alert-danger">{{ error }}</div>

    <template v-if="list">
      <template v-for="[title, rows] in ahead" :key="title">
        <div class="dsub">{{ title }}</div>
        <DefenseRow v-for="d in rows" :key="d.id" :d />
      </template>
    </template>
    <div class="my-3"><slot /></div>
    <template v-if="list">
      <h2 v-if="groups.length" class="h5 mt-4 mb-0">Уже захистились</h2>
      <template v-for="[title, rows] in groups" :key="title">
        <div class="dsub">{{ title }}</div>
        <DefenseRow v-for="d in rows" :key="d.id" :d />
      </template>
      <p v-if="!list.length" class="text-secondary text-center mt-3">Захистів ще не було — почни перший кнопкою вгорі або з черги.</p>
    </template>
  </div>
</template>
