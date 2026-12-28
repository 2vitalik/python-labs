<script setup>
import { computed } from 'vue'

import { vHint } from '../hint.js'
import { useTable } from '../tableCtx.js'
import { groupNumbers, pickScope, scope, scopes } from '../tableScope.js'
import Icon from './Icon.vue'

// «1–2 · 3–6 · група ▾» on the setup line of /table: the rows of those groups or of one group alone, in every view; a click on
// the one lit, or «усі групи» in the list, brings everyone back
const t = useTable()
const groups = computed(() => groupNumbers(t.data?.rows || []).map(String))
const one = computed(() => (groups.value.includes(scope.value) ? scope.value : ''))
function pick(e) {
  pickScope(e.target.value)
  e.target.blur()  // a list in focus would eat the keys of the page (tableKeys.js)
}
</script>

<template>
  <span v-if="scopes().length" class="scope" role="group" aria-label="Групи">
    <Icon name="users" />
    <button v-for="s in scopes()" :key="s.key" v-hint="scope === s.key ? `Показано лише ${s.title} — клік повертає всі` : `Лише ${s.title} — у всіх видах`"
            type="button" :class="{ on: scope === s.key }" :aria-pressed="scope === s.key" @click="pickScope(s.key)">{{ s.text }}</button>
    <select v-hint="one ? `Показано лише групу ${one} — «усі групи» у списку повертає всіх` : 'Лише одна група — у всіх видах'"
            :class="{ on: one }" :value="one" aria-label="Одна група" @change="pick">
      <option value="">{{ one ? 'усі групи' : 'група' }}</option>
      <option v-for="g in groups" :key="g" :value="g">група {{ g }}</option>
    </select>
  </span>
</template>

<style scoped>
.scope { display: inline-flex; flex-shrink: 0; align-items: center; gap: .2rem; color: var(--bs-secondary-color); }
button, select { padding: 0 .4rem; border: 1px solid var(--bs-border-color); border-radius: .35rem; background: none; color: inherit; line-height: 1.6;
                 white-space: nowrap; transition: color .12s, background-color .12s; }
select { align-self: stretch; padding: 0 .1rem; cursor: pointer; }
option { background: var(--bs-body-bg); color: var(--bs-body-color); }
button:hover, select:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
.on, .on:hover { border-color: var(--bs-primary-border-subtle); background: var(--bs-primary-bg-subtle); color: var(--bs-primary-text-emphasis); }
</style>
