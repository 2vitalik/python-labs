<script setup>
import { useTable } from '../tableCtx.js'

// the search of students in the table: in the view's head, and on the tabs while the page is «лише таблиця» (T510)
const t = useTable()
</script>

<template>
  <input type="search" :value="t.state.q" class="form-control form-control-sm w-auto" placeholder="Пошук: ПІБ, нік…"
         title="За початком слова: прізвище, імʼя, нік, Telegram" @input="t.set({ q: $event.target.value })">
</template>
