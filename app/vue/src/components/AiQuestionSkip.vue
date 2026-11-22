<script setup>
// a question of «Уточни» put away on purpose (T400): one grey line — its number, its text struck, why, and the way back.
// Why is up to the student, «неважливо» till another is clicked; it goes to step 2 with the answers. «повернути» brings
// the question back with what was typed in it
const REASONS = { later: 'ще не вирішив', skip: 'неважливо', odd: 'питання дивне' }
defineProps({ q: Object, n: Number, readonly: Boolean, lit: Boolean })
const reason = defineModel({ type: String, default: 'skip' })
defineEmits(['lit'])
</script>

<template>
  <div class="ai-qskip" :class="{ lit }" @mouseenter="$emit('lit', q.key)" @mouseleave="$emit('lit', '')">
    <span class="ai-qnum">{{ n }}</span>
    <s class="text">{{ q.text }}</s>
    <span class="why">пропущено:
      <button v-for="(w, k) in REASONS" :key="k" type="button" class="ai-chip" :class="{ on: reason === k }" :aria-pressed="reason === k"
              :disabled="readonly" @click="reason = k">{{ w }}</button></span>
    <button type="button" class="more-field" :disabled="readonly" @click="reason = ''">повернути</button>
  </div>
</template>

<style scoped>
.ai-qskip { display: flex; flex-wrap: wrap; align-items: center; gap: .15rem .5rem; margin: -.1rem -.3rem; padding: .1rem .3rem; border-radius: .4rem;
            color: var(--bs-secondary-color); font-size: .8rem; transition: background-color .15s; }
.ai-qskip.lit { background: var(--bs-tertiary-bg); }
.text { min-width: 0; }
.why { display: inline-flex; flex-wrap: wrap; align-items: center; gap: .25rem; }
.why .ai-chip { font-size: .72rem; }
</style>
