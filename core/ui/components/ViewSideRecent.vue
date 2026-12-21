<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'

import { ago } from '../activity.js'
import { store, viewOf } from '../viewStore.js'
import ViewIcon from './ViewIcon.vue'

// «Нещодавні вигляди» (T460 §6): the person's latest looks over all views, from their steps — the view, the change in words,
// when; a click opens that very look. A view gone or archived is left out
const router = useRouter()
const list = computed(() => store.recent.map((s) => ({ s, v: viewOf(s.view) })).filter(({ v }) => v && !v.archived_at).slice(0, 6))
const what = (s) => s.text || 'як збережено'
const open = (s) => router.push({ query: { ...s.query, view: s.view } })
</script>

<template>
  <section v-if="list.length" class="vs-recent">
    <h3 class="vs-h">Нещодавні вигляди</h3>
    <ul>
      <li v-for="{ s, v } in list" :key="`${s.view}:${s.n}`">
        <button type="button" class="vs-look" :title="`${v.title}\n${what(s)}\nКлік — відкрити саме цей вигляд`" @click="open(s)">
          <span class="vs-l1"><ViewIcon :view="v" class="vs-ic" /><span class="vs-t">{{ v.title }}</span></span>
          <span class="vs-l2"><span class="vs-t">{{ what(s) }}</span><span class="vs-when">{{ ago(s.on) }}</span></span>
        </button>
      </li>
    </ul>
  </section>
</template>

<style scoped>
.vs-recent { margin-top: .9rem; padding-top: .5rem; border-top: 1px solid var(--bs-border-color-translucent); }
.vs-h { margin: 0 0 .2rem .3rem; color: var(--bs-secondary-color); font-size: .76rem; font-weight: 600; }
.vs-recent ul { margin: 0; padding: 0; list-style: none; }
.vs-look { display: flex; flex-direction: column; width: 100%; padding: .2rem .3rem; border: 0; border-radius: .3rem; background: none; color: var(--bs-body-color); text-align: start; }
.vs-look:hover { background: var(--bs-tertiary-bg); }
.vs-l1, .vs-l2 { display: flex; align-items: baseline; gap: .4rem; min-width: 0; width: 100%; }
.vs-l2 { padding-left: 1.55rem; color: var(--bs-secondary-color); font-size: .74rem; }
.vs-ic { flex-shrink: 0; width: 1.15rem; }
.vs-t { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.vs-when { flex-shrink: 0; margin-left: auto; white-space: nowrap; }
</style>
