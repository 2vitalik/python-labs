<script setup>
import { computed, ref, watchEffect } from 'vue'

import Icon from '@core/components/Icon.vue'
import Reveal from '@core/components/Reveal.vue'
import { HARD } from '../queue.js'
import QueueAim from './QueueAim.vue'
import QueueDayCards from './QueueDayCards.vue'
import QueueNote from './QueueNote.vue'
import QueueTimes from './QueueTimes.vue'
import '../defense.css'

// a student's sign-up to a defense, and its change (T448): the day first, the rest grows under it — the hours, a note to
// the queue, the grade aimed at. What is typed stays the form's own: the queue polled from above does not reset it
const props = defineProps({ days: Array, turns: Array, today: String, turn: Object, busy: Boolean, error: String })
const emit = defineEmits(['save', 'cancel'])
const offered = computed(() => props.days.filter((d) => d.state !== 'hidden' && !d.past))
const was = props.turn
const day = ref(offered.value.some((d) => d.id === was?.day) ? was.day : null)
const t = ref(was ? { start: was.start, best: was.best ?? undefined, good: was.good, till: was.till }
  : { start: undefined, best: undefined, good: null, till: undefined })
const note = ref(was?.note || '')
const aim = ref(was?.aim || '')
const pick = computed(() => offered.value.find((d) => d.id === day.value))
watchEffect(() => {
  const can = offered.value.filter((d) => d.state !== 'shut' || d.id === was?.day)
  if (!pick.value && can.length === 1) day.value = can[0].id
})
const risk = ref('')  // kept while the warning folds away after another day is picked
watchEffect(() => pick.value?.state === 'hard' && (risk.value = pick.value.text || HARD))
const lack = computed(() => [!pick.value && 'день', t.value.start === undefined && 'з котрої години',
  t.value.till === undefined && 'до котрої'].filter(Boolean))
const save = () => emit('save', { day: day.value, ...t.value, best: t.value.best ?? null, good: t.value.good ?? null,
  note: note.value.trim(), aim: aim.value.trim() })
</script>

<template>
  <div class="card editing" :class="{ new: !turn }"><div class="card-body py-2">
    <div class="title">{{ turn ? 'Змінити запис' : 'Запис на захист' }}</div>
    <QueueDayCards v-model="day" :days="offered" :turns :today :own="was?.day ?? null" />
    <Reveal :show="pick?.state === 'hard'">
      <div class="risk"><Icon name="warn" class="sign" /><div>
        <b>Зверни увагу</b>
        <div class="txt">{{ risk }}</div>
        <div class="end">Записатись можна — на свій ризик: як вийде, наперед невідомо.</div>
      </div></div>
    </Reveal>
    <Reveal :show="!!pick">
      <QueueTimes v-model="t" :day="pick" />
      <QueueNote v-model="note" class="mt-2" />
      <QueueAim v-model="aim" />
    </Reveal>
    <div class="foot">
      <button type="button" class="btn btn-sm btn-success" :disabled="busy || !!lack.length" @click="save">
        <Icon name="check" /> {{ turn ? 'Зберегти' : 'Записатись' }}</button>
      <button type="button" class="btn btn-sm btn-outline-secondary" @click="emit('cancel')">Скасувати</button>
      <span v-if="lack.length" class="dhint">ще: {{ lack.join(' · ') }}</span>
    </div>
    <div v-if="error" class="text-danger small mt-1">{{ error }}</div>
  </div></div>
</template>

<style scoped>
.title { margin-bottom: .45rem; font-size: 1.05rem; font-weight: 700; }
.risk { display: flex; gap: .5rem; margin-top: .5rem; padding: .45rem .65rem; border: 1px solid var(--bs-danger-border-subtle); border-radius: .45rem;
        background: var(--bs-danger-bg-subtle); color: var(--bs-danger-text-emphasis); line-height: 1.35; }
.sign { flex: none; margin-top: .15em; font-size: 1.1em; }
.txt { margin-top: .1rem; white-space: pre-line; color: var(--bs-body-color); }
.end { margin-top: .25rem; font-size: .8rem; }
.foot { display: flex; flex-wrap: wrap; align-items: center; gap: .4rem; margin-top: .7rem; }
</style>
