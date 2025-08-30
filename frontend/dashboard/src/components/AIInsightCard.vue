<template>
  <div style="width:360px; background:#fff; padding:18px; border-radius:8px; box-shadow: 0 2px 10px rgba(0,0,0,0.06);">
    <h3>AI Insight</h3>
    <p v-if="insight">{{ insight.summary }}</p>
    <p v-else>Loading...</p>
    <div style="font-size:12px; color:#666; margin-top:8px;">Confidence: {{ insight?.confidence || 0 }}%</div>
  </div>
</template>

<script>
export default {
  props: ['insight'],
}
</script>
