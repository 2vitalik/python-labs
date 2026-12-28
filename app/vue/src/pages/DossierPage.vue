<script setup>
import { computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'

import { studentTo } from '@core/students.js'
import { allColumns } from '@core/tableName.js'
import { index } from '@core/tableViews.js'
import { useTitle } from '@core/title.js'
import { load, store } from '@core/viewStore.js'
import DossierDefenses from '../components/DossierDefenses.vue'
import DossierFacts from '../components/DossierFacts.vue'
import DossierHead from '../components/DossierHead.vue'
import DossierLabs from '../components/DossierLabs.vue'
import { BLOCKS, HEAD, colsOf } from '../dossier.js'

// all the teacher knows of a student on one page (T540). It is the row of /table itself: come from the table, the page asks
// for nothing and an edit here is an edit there; opened straight — it reads the table first
const route = useRoute()
const nick = computed(() => String(route.params.nick || ''))
const row = computed(() => store.data?.rows.find((r) => r.nick === nick.value))
const cols = computed(() => (store.data ? allColumns(store.data) : []))
const byKey = computed(() => index(cols.value))
const head = computed(() => colsOf(HEAD, cols.value))
const blocks = computed(() => BLOCKS.map((b) => (b.cols ? { ...b, cols: colsOf(b.cols, cols.value) } : b)))
useTitle(() => row.value && `Досьє: ${row.value.name || nick.value}`)
onMounted(() => store.data || load())
</script>

<template>
  <div class="dossier">
    <div v-if="store.error" class="alert alert-danger">{{ store.error }}</div>
    <template v-if="row">
      <DossierHead :row />
      <DossierFacts :cols="head" :row />
      <template v-for="b in blocks" :key="b.title">
        <DossierLabs v-if="b.labs" :ids="b.labs" :by-key="byKey" :row :title="b.title" />
        <DossierFacts v-else :cols="b.cols" :row :title="b.title"><DossierDefenses v-if="b.defenses" :nick /></DossierFacts>
      </template>
    </template>
    <p v-else-if="store.data && nick" class="text-secondary mt-4">Студента «{{ nick }}» нема в таблиці «Зводу» — є
      <RouterLink :to="studentTo(nick)">профіль</RouterLink>.</p>
  </div>
</template>

<style>
/* wider than a page of text: five labs stand side by side */
main:has(> .dossier) { --page-max: 68rem; }
</style>
