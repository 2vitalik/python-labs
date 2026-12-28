<script setup>
import { vHint } from '../hint.js'
import { site } from '../site.js'
import Avatar from './Avatar.vue'
import Icon from './Icon.vue'

// «Студент» in a row: the avatar picks the row (tableSel.js; Shift — every row from the one clicked before), the name leads
// where the site says (`table.student`; python: the dossier), else to the student's page; a grey flask — an invented
// student; the group — a small mark at the name, while rows are not gathered by it.
// `short`, `group` — how the name and the group are said here (tableWho.js), '' — the name in full, no mark
defineProps({ row: { type: Object, required: true }, on: Boolean, short: { type: String, default: '' }, group: { type: String, default: '' } })
const emit = defineEmits(['pick'])  // pick(shift)
const to = (nick) => site.table?.student?.(nick) ?? `/students/${nick}`
</script>

<template>
  <button v-hint="on ? 'Зняти вибір' : 'Вибрати рядок: правка клітинки в ньому запишеться всім вибраним. Shift — усі від попереднього'"
          type="button" class="who" :class="{ on }" :aria-pressed="on" @mousedown.shift.prevent @click="emit('pick', $event.shiftKey)">
    <Avatar :user="row" :size="20" /><span class="tick"><Icon name="check" /></span>
  </button>
  <RouterLink :to="to(row.nick)" class="nm" :title="short && short !== row.name ? row.name : null">{{ short || row.name || row.nick }}</RouterLink>
  <sup v-if="group" v-hint="`Група ${row.group}`" class="gr">{{ group }}</sup>
  <span v-if="row.test" v-hint="'Тестовий студент'" class="test"><Icon name="flask" /></span>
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
/* these two and the avatar's room are counted in the column's width by the spacer of the header (TableHeadName.vue) */
.gr { margin-left: .15rem; color: var(--bs-secondary-color); font-size: .68rem; font-variant-numeric: tabular-nums; }
.test { margin-left: .25rem; color: var(--bs-secondary-color); font-size: .78rem; }
</style>
