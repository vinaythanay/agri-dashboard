<template>
  <div style="font-family: Arial, sans-serif; padding: 24px;">
    <h1>Regenerative Agriculture Dashboard (Week1)</h1>
    <div style="display:flex; gap:20px; align-items:flex-start;">
      <MetricCard :metrics="metrics" />
      <AIInsightCard :insight="insight" />
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import MetricCard from './components/MetricCard.vue'
import AIInsightCard from './components/AIInsightCard.vue'
import { fetchDashboard } from './api'

export default {
  components: { MetricCard, AIInsightCard },
  setup() {
    const metrics = ref([])
    const insight = ref(null)
    async function refresh() {
      const d = await fetchDashboard('farm-1')
      metrics.value = d.metrics || []
      insight.value = d.ai_insight || { summary: '...' }
    }
    onMounted(async () => {
      await refresh()
      setInterval(refresh, 4000)
    })
    return { metrics, insight }
  }
}
</script>
