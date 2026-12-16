<script setup>
import { computed } from 'vue'

import { dayOf, vocab } from '../defense.js'
import { anyLate, anyNew, hideNew } from '../defenseSeen.js'

// one line over the impressions (T449): a defense filled by the desk before — what the dashes mean and how they go; one of
// the new desk — what the green dot and the green «~» mean, till «сховати»
const props = defineProps({ d: Object })
const late = computed(() => anyLate(props.d))
const fresh = computed(() => !late.value && anyNew(props.d))
</script>

<template>
  <div v-if="late" class="dhint mb-1">Заповнено за попередньою схемою. Пунктиром — те, чого тоді не було; зміниш відповідь або натиснеш «лишаю» — позначка поля зникне</div>
  <div v-else-if="fresh" class="dhint mb-1"><span class="dnew dot" /> — нове з {{ dayOf(vocab.versions[vocab.scale]) }}; <span class="dtilde">~</span> — проміжне між двома сусідніми ·
    <button type="button" class="dkeep" title="Сховати зелені позначки нового" @click="hideNew">сховати</button></div>
</template>

<style scoped>
.dot::after { margin: 0; vertical-align: middle; }
</style>
