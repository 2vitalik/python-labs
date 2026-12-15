<script setup>
import { computed, ref } from 'vue'

import Icon from '@core/components/Icon.vue'
import { fmtWhen } from '@core/labs.js'
import { putWish } from '../api.js'
import { dayOf } from '../defense.js'

// the grade after a defense as the student was sent it (T441): the number, final or «може зрости», the teacher's line.
// One that may go up asks the student — «так, хай буде остаточною» or «покращуватиму»; a second click takes the answer back.
// The teacher (`mine` off) reads the answer instead, and a newer word of their own not sent yet (`draft`)
const props = defineProps({ told: Object, wish: Object, id: String, day: String, left: Number, mine: Boolean, draft: Object, to: String })
const emit = defineEmits(['wish'])
const busy = ref(false)
const error = ref('')
const final = computed(() => !!props.told.final)
const chosen = computed(() => props.wish?.state || '')
async function answer(state) {
  busy.value = true
  try {
    emit('wish', (await putWish(props.id, chosen.value === state ? '' : state)).wish)
    error.value = ''
  } catch (e) {
    error.value = e.message
  }
  busy.value = false
}
const THEIRS = { take: 'Студента влаштовує — можна робити остаточною', raise: 'Студент покращуватиме' }
</script>

<template>
  <div class="group-box grade-given" :class="final ? 'final' : 'open'">
    <div class="group-cap">Оцінка<span v-if="day" class="when">після захисту {{ dayOf(day) }}</span></div>
    <div class="body">
      <span class="num" :title="`виставлено ${fmtWhen(told.at, true)}`">{{ told.grade }}</span>
      <div class="say">
        <div class="kind"><Icon :name="final ? 'lock' : 'up'" /> {{ final ? 'остаточна' : 'може зрости' }}</div>
        <div v-if="!final" class="why">Доробляй гру й відповідай на зауваження — викладач перерахує.</div>
        <div v-if="told.note" class="note">{{ told.note }}</div>
      </div>
    </div>
    <div v-if="!final && mine" class="ask">
      <span class="q">Тебе влаштовує {{ told.grade }}?</span>
      <button type="button" class="btn btn-sm" :class="chosen === 'take' ? 'btn-success' : 'btn-outline-success'" :disabled="busy" :aria-pressed="chosen === 'take'"
              @click="answer('take')"><Icon name="check" /> Так, хай буде остаточною</button>
      <button type="button" class="btn btn-sm" :class="chosen === 'raise' ? 'btn-primary' : 'btn-outline-primary'" :disabled="busy" :aria-pressed="chosen === 'raise'"
              @click="answer('raise')"><Icon name="up" /> Ні, покращуватиму</button>
      <span v-if="chosen" class="small text-secondary">викладач бачить твою відповідь · змінити можна будь-коли</span>
    </div>
    <div v-if="!mine && chosen" class="theirs" :class="chosen"><Icon :name="chosen === 'take' ? 'check' : 'up'" /> {{ THEIRS[chosen] }}
      <span class="text-secondary fw-normal">· {{ fmtWhen(wish.at, true) }}</span></div>
    <div v-if="draft" class="draft"><Icon name="pencil" /> Не надіслано: {{ draft.grade }}{{ draft.final ? ', остаточна' : '' }}</div>
    <div v-if="error" class="text-danger small mt-1">{{ error }}</div>
    <RouterLink v-if="to" :to class="more">
      <template v-if="mine && left">Зауваження чекають відповіді: {{ left }}</template><template v-else>{{ mine ? 'Захист і зауваження' : 'Сторінка захисту' }}</template> →
    </RouterLink>
  </div>
</template>

<style scoped>
.grade-given { padding: .45rem .75rem .6rem; border-width: 2px; }
.grade-given.final { border-color: var(--bs-success-border-subtle); background: color-mix(in srgb, var(--bs-success-bg-subtle) 55%, var(--bs-body-bg)); }
.grade-given.open { border-color: var(--bs-primary-border-subtle); background: color-mix(in srgb, var(--bs-primary-bg-subtle) 40%, var(--bs-body-bg)); }
.when { margin-left: auto; font-weight: 400; letter-spacing: 0; text-transform: none; }
.body { display: flex; align-items: flex-start; gap: .8rem; margin-top: .3rem; }
.num { flex: none; min-width: 3.6rem; padding: .1rem .5rem; border-radius: .5rem; font-size: 2.1rem; font-weight: 700; line-height: 1.15;
       font-variant-numeric: tabular-nums; text-align: center; color: var(--bs-body-bg); cursor: default; }
.final .num { background: var(--act-met); }
.open .num { background: var(--bs-primary); }
.say { min-width: 0; }
.kind { font-weight: 700; }
.final .kind { color: var(--act-met); }
.open .kind { color: var(--bs-primary-text-emphasis); }
.why { font-size: .85rem; color: var(--bs-secondary-color); }
.note { margin-top: .3rem; padding-left: .55rem; border-left: 3px solid var(--bs-border-color); font-size: .9rem; white-space: pre-line; }
.ask { display: flex; flex-wrap: wrap; align-items: center; gap: .4rem; margin-top: .55rem; }
.q { font-weight: 600; margin-right: .2rem; }
.theirs { margin-top: .45rem; font-weight: 600; }
.theirs.take { color: var(--act-met); }
.theirs.raise { color: var(--bs-primary-text-emphasis); }
.draft { margin-top: .4rem; font-size: .85rem; color: var(--bs-warning-text-emphasis); }
.more { display: inline-block; margin-top: .45rem; font-size: .85rem; }
</style>
