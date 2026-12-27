<script setup>
import { computed } from 'vue'

import { useTable } from '../tableCtx.js'
import { flipSee, see } from '../tableSee.js'
import Icon from './Icon.vue'

// by the word «Студент» in the header (T510 §2): the arrow that says names short or in full, and a spacer nobody sees — the
// longest names of ALL the rows as the column shows them, so its width does not follow the filter
const props = defineProps({ names: { type: Object, required: true }, groups: { type: Object, required: true } })  // tableWho.js: by nick, by group
const t = useTable()
// letters differ in width: the longest by count are a few, one of them is the widest
const longest = computed(() => t.data.rows.map((r) => ({ nick: r.nick, name: props.names[r.nick] || r.name || r.nick, group: props.groups[r.group] || '', test: r.test }))
  .sort((a, b) => b.name.length + b.group.length - a.name.length - a.group.length).slice(0, 10))
</script>

<template>
  <button type="button" class="flip" :title="see.short ? 'Повністю: прізвище й імʼя' : 'Коротко: прізвище й ініціал — колонка вужча'"
          :aria-pressed="see.short" aria-label="Імена коротко" @click.stop="flipSee('short')"><Icon :name="see.short ? 'right' : 'left'" /></button>
  <span class="spacer" aria-hidden="true"><span v-for="r in longest" :key="r.nick" :class="{ test: r.test }">{{ r.name }}<sup v-if="r.group">{{ r.group }}</sup></span></span>
</template>

<style scoped>
.flip { margin-left: .15rem; padding: 0 .1rem; border: 0; border-radius: .25rem; background: none; color: var(--bs-secondary-color);
        font-size: .8rem; line-height: 1; vertical-align: middle; }
.flip:hover { background: var(--bs-secondary-bg); color: var(--bs-body-color); }
/* a row's name as TableCellName.vue draws it: the avatar and its gap at the left, the group's mark, the flask at the right */
.spacer { display: block; height: 0; overflow: hidden; visibility: hidden; font-size: 1rem; font-weight: 400; }
.spacer > span { display: block; padding-left: calc(20px + .3rem); }
.spacer > .test { padding-right: 1.03rem; }
.spacer sup { margin-left: .15rem; font-size: .68rem; font-variant-numeric: tabular-nums; }
</style>
