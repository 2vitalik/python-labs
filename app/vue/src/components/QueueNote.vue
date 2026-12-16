<script setup>
import GrowArea from '@core/components/GrowArea.vue'

// a student's note to the queue (T448), seen by all; the samples under the field say what fits — a click adds one after
// a «; », a second click takes it back out
const note = defineModel({ type: String, default: '' })
const SAMPLES = ['хочу якомога раніше', 'краще ближче до ночі', 'порядок байдужий', 'можу помінятись місцями']
const has = (s) => note.value.includes(s)
const tidy = (v) => v.replace(/;\s*;/g, ';').replace(/^[\s;]+|[\s;]+$/g, '')
const flip = (s) => (note.value = has(s) ? tidy(note.value.split(s).join('')) : [note.value.trimEnd(), s].filter(Boolean).join('; '))
</script>

<template>
  <div class="qrow">
    <div class="cap"><b>Нотатка для черги</b> <span class="hint">бачать усі</span></div>
    <div>
      <GrowArea v-model="note" class="form-control form-control-sm" maxlength="300" placeholder="напр.: їду з роботи, до 19:30 не встигну" />
      <div class="samples"><span class="dhint">можна так:</span>
        <button v-for="s in SAMPLES" :key="s" type="button" class="dchip" :class="{ on: has(s) }" :aria-pressed="has(s)" @click="flip(s)">{{ s }}</button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.qrow { display: grid; grid-template-columns: minmax(0, 1fr); gap: .2rem; padding: .3rem 0; }
.cap { line-height: 1.25; }
.cap b { font-size: .95rem; font-weight: 600; }
.hint { font-size: .76rem; color: var(--bs-secondary-color); }
.samples { display: flex; flex-wrap: wrap; align-items: center; gap: .25rem; margin-top: .3rem; }
@media (min-width: 768px) {
  .qrow { grid-template-columns: 10.5rem minmax(0, 1fr); column-gap: .6rem; align-items: start; }
  .cap { padding-top: .15rem; }
  .hint { display: block; margin-top: .1rem; }
}
</style>
