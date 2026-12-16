<script setup>
import { computed } from 'vue'

import Crumbs from '@core/components/Crumbs.vue'
import { user } from '@core/user.js'
import DefensesList from '../components/DefensesList.vue'
import QueueBoard from '../components/QueueBoard.vue'

// «Захисти» for everyone (T448): the teacher — the defenses with the queue between the running ones and the rest; a
// student — the queue alone: sign up for a day and see who goes when
const teacher = computed(() => user.value?.status === 'admin')
</script>

<template>
  <div>
    <Crumbs :items="['Захисти']" />
    <DefensesList v-if="teacher"><QueueBoard teacher /></DefensesList>
    <template v-else>
      <h1 class="h3 mb-1">Захисти</h1>
      <p class="text-secondary mb-3">Обери день і скажи, коли можеш, — з цього складеться черга. Записи видно всім, крім оцінки, на яку йдеш: її бачить лише викладач.</p>
      <QueueBoard />
    </template>
  </div>
</template>
