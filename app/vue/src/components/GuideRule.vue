<script setup>
import { computed } from 'vue'

import { PARTS } from '../guideRules.js'
import { picOf } from '../wordPics.js'
import RuleText from './RuleText.vue'
import WordPic from './WordPic.vue'

// one rule of the rules page (T419): the pictures of its words in a row, the sentence the site reads, a caption above
const props = defineProps({ rule: Object, why: String })
const pics = computed(() => [['triggers', props.rule.when], ...(props.rule.cond || []).map((c) => ['conditions', c]), ...props.rule.then.map((t) => ['effects', t])]
  .map(([dic, it]) => picOf(dic, it.kind)))
</script>

<template>
  <div class="grule">
    <div class="head"><span v-if="why" class="why">{{ why }}</span><span class="pics"><WordPic v-for="(p, i) in pics" :key="i" :spec="p" :size="1.8" /></span></div>
    <RuleText :rule :parts="PARTS" />
  </div>
</template>

<style scoped>
.grule { padding: .5rem .65rem; border: 1px solid var(--bs-border-color); border-radius: .5rem; background: var(--bs-body-bg); }
.head { display: flex; align-items: center; gap: .6rem; margin-bottom: .3rem; }
.why { font-size: .72rem; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; color: var(--bs-secondary-color); }
.pics { display: flex; flex-wrap: wrap; gap: .5rem; margin-left: auto; }
</style>
