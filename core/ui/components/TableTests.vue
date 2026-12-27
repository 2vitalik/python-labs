<script setup>
import { ref } from 'vue'

import { vHint } from '../hint.js'
import { load, save } from '../local.js'
import { useTable } from '../tableCtx.js'
import { TESTS } from '../viewStore.js'
import Icon from './Icon.vue'

// «тестові» at the end of the setup line (T470 §5, T510): the invented students among the rows or not — off by default, remembered by this
// browser; the table is read again with them or without
const t = useTable()
const on = ref(load(TESTS) === '1')
function flip() {
  on.value = !on.value
  save(TESTS, on.value ? '1' : '')
  t.reload()
}
</script>

<template>
  <button v-hint="on ? 'Тестові студенти серед рядків — клік ховає їх' : 'Показати тестових студентів'" type="button" class="tests" :class="{ on }"
          :aria-pressed="on" @click="flip"><Icon name="flask" /> тестові</button>
</template>

<style scoped>
.tests { display: inline-flex; flex-shrink: 0; align-items: center; gap: .25rem; padding: 0 .4rem; border: 1px solid transparent; border-radius: .35rem;
         background: none; color: var(--bs-secondary-color); line-height: 1.6; transition: color .12s, background-color .12s; }
.tests:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
.tests.on { border-color: var(--bs-primary-border-subtle); background: var(--bs-primary-bg-subtle); color: var(--bs-primary-text-emphasis); }
</style>
