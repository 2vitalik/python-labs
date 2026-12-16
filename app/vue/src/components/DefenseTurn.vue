<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { dayShort, hh, timeWords } from '../queue.js'
import '../defense.css'

// what the student said in the queue (T448), right under the defense's time — no need to go back to the queue mid-talk:
// the day and when they can, the latest hour stands out (it ends the talk), what they are going for, their note
const props = defineProps({ turn: { type: Object, required: true } })
const words = computed(() => timeWords(props.turn))
</script>

<template>
  <div class="drow align-items-start">
    <span class="dlbl">Запис</span>
    <span>
      <span v-if="turn.date" class="text-secondary">{{ dayShort(turn.date) }} · </span>
      <template v-for="(w, i) in words" :key="i">{{ i ? ' · ' : '' }}<b v-if="i === words.length - 1" class="text-nowrap">{{ w }}</b><span v-else class="text-nowrap">{{ w }}</span></template>
      <span v-if="turn.at != null" class="text-secondary"> · ≈ {{ hh(turn.at) }}</span>
      <span v-if="turn.aim" class="tline"><Icon name="lock" class="ti" /><span><span class="text-secondary">йде на:</span> {{ turn.aim }}</span></span>
      <span v-if="turn.note" class="tline"><Icon name="note" class="ti" /><span>{{ turn.note }}</span></span>
    </span>
  </div>
</template>

<style scoped>
.tline { display: flex; gap: .35rem; margin-top: .15rem; font-size: .86rem; white-space: pre-line; overflow-wrap: anywhere; }
.ti { margin-top: .2rem; color: var(--bs-secondary-color); }
</style>
