<script setup>
import { ref } from 'vue'

import { vHint } from '../hint.js'
import { plural } from '../plural.js'
import { useTable } from '../tableCtx.js'
import ColFamily from './ColFamily.vue'
import Icon from './Icon.vue'
import Reveal from './Reveal.vue'

// a section of the catalog (T470 §7): its caption and how many columns, the main families, then the minor ones and those
// empty on this site behind a quiet link at its tail that opens them in place. «Свої» has a ⊕ by its caption — a new one.
// The slot — what stands under the caption
defineProps({ sec: { type: Object, required: true }, qs: { type: Array, default: () => [] } })
const t = useTable()
const more = ref(false)
</script>

<template>
  <section class="csec">
    <div class="group-cap">{{ sec.cat }} · {{ sec.n }}
      <button v-if="sec.cat === 'Свої'" v-hint="'Своя колонка: галочка з датою, вибір, число, текст, посилання'" type="button" class="iact add mini"
              aria-label="Своя колонка" @click="t.ui.field = {}"><Icon name="plus" /></button>
    </div>
    <slot />
    <ColFamily v-for="f in sec.lead" :key="f.key" :fam="f" :qs="qs" />
    <template v-if="sec.minor">
      <button type="button" class="more-field csec-more" :aria-expanded="more" @click="more = !more">
        {{ more ? 'згорнути' : 'ще' }} {{ sec.minor }} {{ plural(sec.minor, 'другорядна', 'другорядні', 'другорядних') }}</button>
      <Reveal :show="more"><ColFamily v-for="f in sec.tail" :key="f.key" :fam="f" :qs="qs" /></Reveal>
    </template>
  </section>
</template>

<style scoped>
.csec + .csec { margin-top: .55rem; }
.csec-more { margin: .15rem 0 0 1.3rem; }
</style>
