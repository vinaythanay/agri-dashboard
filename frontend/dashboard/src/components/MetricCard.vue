<template>
  <div style="width:640px; background:#fff; padding:18px; border-radius:8px; box-shadow: 0 2px 10px rgba(0,0,0,0.06);">
    <h2>Soil Moisture</h2>
    <div ref="chart" style="height:200px"></div>
    <div style="margin-top:10px; color:#555;">Latest: {{ latestValue }}%</div>
  </div>
</template>

<script>
import * as d3 from 'd3'
import { onMounted, ref, watch } from 'vue'

export default {
  props: { metrics: { type: Array, default: () => [] }},
  setup(props) {
    const chart = ref(null)
    const latestValue = ref('-')
    let svg

    function draw(data) {
      const el = chart.value
      el.innerHTML = ''
      const width = el.clientWidth || 600
      const height = 200
      svg = d3.select(el).append('svg').attr('width', width).attr('height', height)

      if (!data.length) return
      latestValue.value = data[data.length-1].soil_moisture

      const x = d3.scaleLinear().domain([0, data.length-1]).range([40, width-20])
      const y = d3.scaleLinear().domain([0, 100]).range([height-20, 20])

      const line = d3.line()
        .x((d,i)=>x(i))
        .y(d=>y(d.soil_moisture))

      svg.append('path')
        .datum(data)
        .attr('d', line)
        .attr('fill', 'none')
        .attr('stroke', '#2b7bf6')
        .attr('stroke-width', 2)
    }

    onMounted(()=> draw(props.metrics))
    watch(()=> props.metrics, (newv) => draw(newv), { deep:true })

    return { chart, latestValue }
  }
}
</script>
