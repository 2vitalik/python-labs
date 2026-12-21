<script setup>
import { vHint } from '../hint.js'
import Avatar from './Avatar.vue'
import Icon from './Icon.vue'

// «Студент» in a row: the avatar picks the row (tableSel.js; Shift — every row from the one clicked before), the name leads
// to the student; a grey flask — an invented student; the group, while rows are not gathered by it
defineProps({ row: { type: Object, required: true }, on: Boolean, group: Boolean })
const emit = defineEmits(['pick'])  // pick(shift)
</script>

<template>
  <button v-hint="on ? 'Зняти вибір' : 'Вибрати рядок: правка клітинки в ньому запишеться всім вибраним. Shift — усі від попереднього'"
          type="button" class="who" :class="{ on }" :aria-pressed="on" @mousedown.shift.prevent @click="emit('pick', $event.shiftKey)">
    <Avatar :user="row" :size="20" /><span class="tick"><Icon name="check" /></span>
  </button>
  <RouterLink :to="`/students/${row.nick}/edit`" class="nm">{{ row.name || row.nick }}</RouterLink>
  <span v-if="row.test" v-hint="'Тестовий студент'" class="test"><Icon name="flask" /></span>
  <small v-if="group" class="text-secondary ms-1">{{ row.group }}</small>
</template>

<style scoped>
.who { position: relative; display: inline-flex; margin-right: .3rem; padding: 0; border: 0; border-radius: 50%; background: none; vertical-align: middle;
       user-select: none; transition: box-shadow .12s; }
.who:hover, .who:focus-visible { box-shadow: 0 0 0 2px color-mix(in srgb, var(--bs-primary) 40%, transparent); }
.tick { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; border-radius: 50%; background: var(--bs-primary);
        color: #fff; font-size: .72rem; opacity: 0; transition: opacity .12s; }
.on .tick { opacity: 1; }
.nm { color: inherit; text-decoration: none; }
.nm:hover { text-decoration: underline; }
.test { margin-left: .25rem; color: var(--bs-secondary-color); font-size: .78rem; }
</style>
