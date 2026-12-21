<script setup>
import { computed } from 'vue'

import ViewIcon from './ViewIcon.vue'

// the views that name a brick (T474): a live one opens in the table; the archived ones stand after them, pale
const props = defineProps({ views: { type: Array, required: true } })
const list = computed(() => [...props.views].sort((a, b) => !!a.archived_at - !!b.archived_at))
</script>

<template>
  <ul class="buses">
    <li v-for="v in list" :key="v.slug" :class="{ arch: v.archived_at }">
      <ViewIcon :view="v" />
      <RouterLink v-if="!v.archived_at" :to="{ path: '/table', query: { view: v.slug } }">{{ v.title }}</RouterLink>
      <span v-else title="Вид в архіві — повернути його можна на вкладці «Види»">{{ v.title }} <i>в архіві</i></span>
    </li>
  </ul>
</template>

<style scoped>
.buses { display: flex; flex-wrap: wrap; gap: .1rem 1rem; margin: 0; padding: 0 0 0 .6rem; border-left: 2px solid var(--bs-border-color-translucent);
         list-style: none; font-size: .8rem; }
.buses li { display: inline-flex; align-items: center; gap: .3rem; min-width: 0; }
.buses .arch { opacity: .6; }
.buses i { font-style: normal; font-size: .72rem; color: var(--bs-secondary-color); }
</style>
