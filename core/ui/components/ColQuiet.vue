<script setup>
import { computed, ref } from 'vue'

import { vHint } from '../hint.js'
import { useTable } from '../tableCtx.js'
import Icon from './Icon.vue'

// the eye «другорядна» of a column in the catalog (T315 §3): for every view at once — at its section's tail, paler in the
// table. Off, it waits for the mouse on its line (ColRow); on, it stays, coloured
const props = defineProps({ col: { type: Object, required: true } })
const t = useTable()
const bad = ref('')
const on = computed(() => t.quiet(props.col))
const flip = () => t.toggleQuiet(props.col).then(() => (bad.value = ''), (e) => (bad.value = e.message))
</script>

<template>
  <button v-hint="bad || (on ? 'Другорядна: у хвості розділу, у таблиці блідіша — клік: знову головна' : 'Клік: другорядна — у хвіст розділу, у таблиці блідіша; для всіх видів')"
          type="button" class="iact mini cq" :class="{ on, bad }" :aria-pressed="on" aria-label="другорядна" @click="flip">
    <Icon :name="on ? 'eyeoff' : 'eye'" /></button>
</template>

<style scoped>
.cq { opacity: 0; transition: opacity .12s; }
.cq:focus-visible, .cq.on, .cq.bad { opacity: 1; }
.cq.on { color: var(--bs-primary); }
.cq.bad { color: var(--bs-danger); }
</style>
