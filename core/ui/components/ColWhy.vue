<script setup>
import { mark } from '../pick.js'

// why a search found a column whose name and about do not show the word (T470 §7): «знайдено: відповідь „вчасно“»,
// «знайдено: ключ lab.late» — the word marked
defineProps({ why: { type: Object, required: true }, qs: { type: Array, default: () => [] } })
</script>

<template>
  <div class="cwhy">знайдено: {{ why.said }}
    <code v-if="why.code" v-html="mark(why.text, qs)"></code><template v-else>„<span v-html="mark(why.text, qs)"></span>“</template></div>
</template>

<style scoped>
.cwhy { overflow: hidden; color: var(--bs-secondary-color); font-size: .72rem; white-space: nowrap; text-overflow: ellipsis; }
.cwhy code { color: inherit; font-size: inherit; }
</style>
