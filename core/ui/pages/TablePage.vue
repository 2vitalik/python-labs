<script setup>
import { onMounted } from 'vue'

import CopyNicks from '../components/CopyNicks.vue'
import Crumbs from '../components/Crumbs.vue'
import TableGrid from '../components/TableGrid.vue'
import TableSetup from '../components/TableSetup.vue'
import ViewHead from '../components/ViewHead.vue'
import ViewNotice from '../components/ViewNotice.vue'
import ViewSide from '../components/ViewSide.vue'
import ViewTabs from '../components/ViewTabs.vue'
import ViewTrail from '../components/ViewTrail.vue'
import { createTable } from '../tableCtx.js'
import { useTitle } from '../title.js'
import { liveViews, load, store } from '../viewStore.js'
import { useViewWork } from '../viewWork.js'

// the table of students (T240, T315, T460): one page, many views. The state lives in the URL, tableCtx.js reads it for every
// part: the tabs of views and their tree at the side, the head of the one open, the line that says how it is set, the row of
// steps, the grid
const t = createTable()
useTitle(() => t.view && `Звід · ${t.view.title}`)
useViewWork(() => (t.view && !t.peek ? t.slug : ''))
onMounted(load)
</script>

<template>
  <div>
    <Crumbs :items="[['/students', 'Студенти'], 'Звід']" />
    <div v-if="store.error" class="alert alert-danger">{{ store.error }}</div>
    <template v-if="t.data">
      <ViewTabs />
      <div class="tpage" :class="{ sided: t.ui.side }">
        <ViewSide v-if="t.ui.side" />
        <div v-if="t.view" class="tpage-main">
          <ViewHead />
          <div class="d-flex align-items-start gap-2">
            <TableSetup class="flex-grow-1" />
            <CopyNicks :people="t.rows" class="flex-shrink-0" />  <!-- whoever the filters left: to call them in a chat -->
          </div>
          <ViewTrail />
          <TableGrid />
        </div>
        <p v-else class="text-secondary tpage-main">Виду «{{ t.slug }}» нема.
          <RouterLink v-if="liveViews().length" :to="{ query: { view: liveViews()[0].slug } }">Відкрити «{{ liveViews()[0].title }}»</RouterLink>
        </p>
      </div>
      <ViewNotice />
    </template>
  </div>
</template>

<style scoped>
.tpage { display: grid; grid-template-columns: minmax(0, 1fr); gap: 0 1rem; align-items: start; }
.tpage.sided { grid-template-columns: 17rem minmax(0, 1fr); }
.tpage-main { min-width: 0; }
@media (max-width: 900px) { .tpage.sided { grid-template-columns: minmax(0, 1fr); } }
</style>
