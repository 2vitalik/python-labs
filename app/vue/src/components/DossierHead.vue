<script setup>
import Avatar from '@core/components/Avatar.vue'
import Icon from '@core/components/Icon.vue'
import { studentsCrumbs, studentTo } from '@core/students.js'
import Crumbs from '@core/components/Crumbs.vue'
import { dossierTo } from '../site.js'
import StudentPager from './StudentPager.vue'

// who the dossier is of, and where else to go about them; the pages before and after are the rows of /table as it last stood
defineProps({ row: { type: Object, required: true } })
</script>

<template>
  <Crumbs :items="[...studentsCrumbs(['/table', 'Звід']), row.name || row.nick]">
    <div class="d-flex flex-wrap gap-2 ms-auto">
      <RouterLink :to="`/students/${row.nick}`" class="btn btn-outline-primary btn-sm"><Icon name="gamepad" /> Гра</RouterLink>
      <RouterLink :to="studentTo(row.nick)" class="btn btn-outline-secondary btn-sm"><Icon name="user" /> Профіль</RouterLink>
      <RouterLink :to="{ path: '/activity', query: { user: row.nick } }" class="btn btn-outline-secondary btn-sm"><Icon name="chart" /> Активність</RouterLink>
    </div>
  </Crumbs>
  <StudentPager :nick="row.nick" :to="dossierTo" :words="['попередній', 'наступний']" what="Інші студенти з таблиці" />
  <div class="d-flex align-items-center gap-3 mb-3">
    <Avatar :user="row" :size="48" />
    <div>
      <h1 class="h3 mb-0">{{ row.name || row.nick }}</h1>
      <div class="text-secondary">{{ row.group || 'без групи' }}<span v-if="row.test" title="Тестовий студент"> · <Icon name="flask" /></span></div>
    </div>
  </div>
</template>
