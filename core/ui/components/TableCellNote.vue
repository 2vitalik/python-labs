<script setup>
// a long free text in a cell (tableNote.js): the sign and the day it opens with — a line of their own, the text small under
// them, to twelve lines; beside a quote «…» the rest is softer. The whole text — in the hover and in the editor
defineProps({ note: { type: Object, required: true } })
</script>

<template>
  <span class="note">
    <span v-if="note.mark || note.day" class="sign"><span v-if="note.mark">{{ note.mark }}</span><span v-if="note.day" class="day">{{ note.day }}</span></span>
    <span class="body"><span v-for="(p, i) in note.parts" :key="i" :class="{ soft: note.quoted && !p.quote }">{{ p.text }}</span></span>
  </span>
</template>

<style scoped>
.note { display: block; }
.sign { display: flex; align-items: baseline; gap: .35rem; }
.day { font-size: .8rem; font-weight: 600; font-variant-numeric: tabular-nums; }
.body { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 12; overflow: hidden; font-size: .74rem; line-height: 1.25; white-space: pre-line; overflow-wrap: anywhere; }
.soft { color: var(--bs-secondary-color); }
</style>
