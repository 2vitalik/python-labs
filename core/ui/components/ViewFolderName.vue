<script setup>
import { computed, onMounted, ref } from 'vue'

import { folderTree } from '../viewMove.js'
import { clash } from '../viewPlace.js'
import { leaf, parentOf, pathOf } from '../viewTree.js'
import Icon from './Icon.vue'

// the name of a folder in its menu (T514): of a new one inside `path` — `sub`, a path makes one inside another — or its own,
// changed. A name a folder beside it has is not taken: the two would become one. `save` tells the name
const p = defineProps({ path: { type: String, required: true }, sub: Boolean })
const emit = defineEmits(['save'])
const name = ref(p.sub ? '' : leaf(p.path))
const field = ref()
const said = computed(() => (p.sub ? pathOf(name.value) : name.value.replace(/\s+/g, ' ').trim()))
const twin = computed(() => !p.sub && clash(folderTree().folders, p.path, parentOf(p.path), said.value))
const can = computed(() => !!said.value && !twin.value)
onMounted(() => {
  field.value.focus()
  field.value.select()
})
</script>

<template>
  <form @submit.prevent="can && emit('save', said)">
    <div class="d-flex align-items-center gap-1">
      <input ref="field" v-model="name" class="form-control form-control-sm" :placeholder="sub ? 'назва підпапки' : 'назва папки'" :aria-label="sub ? 'Назва підпапки' : 'Назва папки'">
      <button type="submit" class="iact" :class="{ add: sub }" :disabled="!can" :title="sub ? 'Створити' : 'Перейменувати'"><Icon :name="sub ? 'plus' : 'check'" /></button>
    </div>
    <div v-if="twin" class="small text-danger mt-1" role="alert">поруч уже є папка з такою назвою</div>
  </form>
</template>

<style scoped>
.iact:disabled { opacity: .35; }
</style>
