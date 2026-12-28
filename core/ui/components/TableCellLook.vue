<script setup>
import DateChip from './DateChip.vue'

// a composite cell (T470 §4, K8 «a»; tableCell.js look()): the strip of its tone at the left, the big value, under it the date
// and «+N», beside it «−N»; the mark and the link in the top right corner. Cells with a line under and without are as tall,
// the corner keeps its room and «−N» takes none — the value does not shift as they come
defineProps({ v: { type: Object, required: true } })
const BS = { gray: 'gray-500' }  // a tone's name → Bootstrap's colour
</script>

<template>
  <span class="look" :class="[v.cls, { bare: !v.sub && !v.subAt && !v.late }]" :style="v.tone ? { '--tone': `var(--bs-${BS[v.tone] || v.tone})` } : null">
    <i v-if="v.tone" class="strip" />
    <span class="big" :class="{ num: v.num, dropped: v.drop }"><span class="val"><span :class="v.paint">{{ v.text }}</span><b v-if="v.drop" class="drop paint-bad">{{ v.drop }}</b></span></span>
    <small class="under"><DateChip v-if="v.subAt" plain :at="v.subAt" /><template v-else>{{ v.sub || '\u00a0' }}</template><b v-if="v.late" class="late">{{ v.late }}</b></small>
    <span v-if="v.mark || v.link" class="aside">
      <span v-if="v.mark">{{ v.mark }}</span>
      <RouterLink v-if="v.link.startsWith('/')" :to="v.link" @click.stop>{{ v.linkIcon }}</RouterLink>
      <a v-else-if="v.link" :href="v.link" target="_blank" rel="noopener" @click.stop>{{ v.linkIcon }}</a>
    </span>
  </span>
</template>

<style scoped>
/* as wide as its parts, in the middle of the cell: in a wide column the strip and the corner stay by the value */
.look { position: relative; display: inline-flex; flex-direction: column; justify-content: center; min-width: 4.8rem; min-height: 2.05rem;
        padding: 0 1.05rem 0 .5rem; text-align: center; vertical-align: middle; }
.bare .under { display: none; }  /* nothing under: the value alone in the middle of the same height */
.strip { position: absolute; top: .05rem; bottom: .05rem; left: 0; width: 3px; border-radius: 2px; background: var(--tone); }
.big { display: block; overflow: hidden; text-overflow: ellipsis; font-size: 1.05rem; line-height: 1.2; }
.big.num { font-variant-numeric: tabular-nums; font-weight: 500; }
.dropped { overflow: visible; }
.val { position: relative; }
.drop { position: absolute; left: 100%; bottom: 0; margin-left: .2rem; font-size: .72rem; line-height: 1.5; white-space: nowrap; }
.none .big { color: var(--bs-tertiary-color); }
.under { display: block; font-size: .66rem; line-height: 1.15; color: var(--bs-secondary-color); white-space: nowrap; }
.late { margin-left: .2rem; font-weight: 600; color: var(--bs-warning-text-emphasis); }
.aside { position: absolute; top: 0; right: 0; display: flex; flex-direction: column; gap: .1rem; font-size: .68rem; line-height: 1; }
.aside a { text-decoration: none; }
</style>
