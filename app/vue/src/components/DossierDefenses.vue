<script setup>
import { ref, watch } from 'vue'

import { getDefenses } from '../api.js'
import { loadVocab } from '../defense.js'
import DefenseRow from './DefenseRow.vue'

// the defenses of a student (T540), the newest first: each leads to its page, where the remarks are
const props = defineProps({ nick: { type: String, required: true } })
const list = ref([])
const error = ref('')
watch(() => props.nick, async (nick) => {
  list.value = []
  error.value = ''
  try {
    const [found] = await Promise.all([getDefenses(nick), loadVocab()])
    if (nick === props.nick) list.value = found  // paged on meanwhile: the answer is about the student before
  } catch (e) {
    error.value = e.message
  }
}, { immediate: true })
</script>

<template>
  <div class="mt-2">
    <DefenseRow v-for="d in list" :key="d.id" :d />
    <div v-if="error" class="small text-danger">Захисти не завантажились: {{ error }}</div>
  </div>
</template>
