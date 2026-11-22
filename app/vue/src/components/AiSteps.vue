<script setup>
import { computed } from 'vue'

import Icon from '@core/components/Icon.vue'
import { wait } from '../ai.js'

// where a round of «Описати словами» stands (T400): текст → конспект → картки, a short text — текст → картки. The steps
// behind are ticked, the one the student is at is marked; the step a failed ask stopped at is crossed, the cards of an
// outline closed without them are struck. The numbers are the helper's steps, as the tips count them («крок 1 із 2»): the
// text is the student's own, always done. Quiet, no clicks
const props = defineProps({ draft: Object })
const steps = computed(() => {
  const d = props.draft, names = d.mode === 'outline' ? ['Текст', 'Конспект', 'Картки'] : ['Текст', 'Картки']
  const at = d.error || (d.stage === 'outline' && wait.what !== `cards:${d.id}`) ? 1 : names.length - 1
  const now = d.error ? 'failed' : d.stage === 'dropped' ? 'off' : 'now'
  return names.map((name, i) => ({ name, n: i, state: i < at ? 'done' : i === at ? now : 'next' }))
})
</script>

<template>
  <ol class="ai-steps" aria-label="кроки">
    <li v-for="s in steps" :key="s.n" :class="s.state" :aria-current="s.state === 'now' ? 'step' : null">
      <span class="dot"><Icon v-if="s.state === 'done'" name="check" /><Icon v-else-if="s.state === 'failed'" name="x" /><template v-else>{{ s.n }}</template></span>
      <span class="name">{{ s.name }}</span>
    </li>
  </ol>
</template>

<style scoped>
.ai-steps { display: flex; flex-wrap: wrap; align-items: center; gap: .1rem .4rem; margin: 0; padding: 0; list-style: none;
            color: var(--bs-secondary-color); font-size: .76rem; }
.ai-steps li { display: inline-flex; align-items: center; gap: .25rem; }
.ai-steps li + li::before { content: '→'; margin-right: .15rem; opacity: .6; }
.dot { display: inline-flex; align-items: center; justify-content: center; width: 1.05rem; height: 1.05rem; border: 1px solid var(--bs-border-color);
       border-radius: 50%; font-size: .66rem; font-weight: 700; line-height: 1; }
.done .dot { border-color: transparent; background: color-mix(in srgb, var(--bs-success) 18%, transparent); color: var(--bs-success-text-emphasis); }
.now { color: var(--bs-body-color); font-weight: 600; }
.now .dot { border-color: var(--act-add); background: var(--act-add); color: var(--bs-body-bg); }
.failed { color: var(--bs-danger-text-emphasis); }
.failed .dot { border-color: transparent; background: var(--bs-danger-bg-subtle); }
.off .name { text-decoration: line-through; }
</style>
