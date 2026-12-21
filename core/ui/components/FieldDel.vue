<script setup>
import { computed } from 'vue'

import { partOf } from '../tableLook.js'
import { useTable } from '../tableCtx.js'
import DelButton from './DelButton.vue'

// the trash of one's own column (FieldForm), saying what goes with it: the students' values — a composite has none of its
// own; and the composites it is a part of, whose part will stand empty (T473)
const props = defineProps({ field: { type: Object, required: true } })
const emit = defineEmits(['yes'])
const t = useTable()
const look = computed(() => props.field.type === 'look')
const note = computed(() => {
  const used = partOf(t?.cols || [], props.field.key).map((n) => `«${n}»`)
  return [look.value ? 'своїх значень у неї нема — колонки-частини лишаються' : 'значення всіх студентів зникнуть',
    used.length && `у ${used.length > 1 ? 'складених' : 'складеній'} ${used.join(', ')} її частина спорожніє`].filter(Boolean).join('; ')
})
</script>

<template>
  <DelButton :title="look ? 'Видалити колонку' : 'Видалити колонку з усіма значеннями'" :what="`поле «${field.title}»`" :note @yes="emit('yes')" />
</template>
