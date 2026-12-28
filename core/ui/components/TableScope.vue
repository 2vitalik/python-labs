<script setup>
import { vHint } from '../hint.js'
import { pickScope, scope, scopes } from '../tableScope.js'
import Icon from './Icon.vue'

// «1–2 · 3–6» on the setup line of /table: the rows of those groups alone, in every view; a click on the one lit brings everyone back
</script>

<template>
  <span v-if="scopes().length" class="scope" role="group" aria-label="Групи">
    <Icon name="users" />
    <button v-for="s in scopes()" :key="s.key" v-hint="scope === s.key ? `Показано лише ${s.title} — клік повертає всі` : `Лише ${s.title} — у всіх видах`"
            type="button" :class="{ on: scope === s.key }" :aria-pressed="scope === s.key" @click="pickScope(s.key)">{{ s.text }}</button>
  </span>
</template>

<style scoped>
.scope { display: inline-flex; flex-shrink: 0; align-items: center; gap: .2rem; color: var(--bs-secondary-color); }
button { padding: 0 .4rem; border: 1px solid var(--bs-border-color); border-radius: .35rem; background: none; color: inherit; line-height: 1.6;
         white-space: nowrap; transition: color .12s, background-color .12s; }
button:hover { background: var(--bs-tertiary-bg); color: var(--bs-body-color); }
button.on { border-color: var(--bs-primary-border-subtle); background: var(--bs-primary-bg-subtle); color: var(--bs-primary-text-emphasis); }
</style>
