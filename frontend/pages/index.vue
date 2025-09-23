<template>
  
  <section>
    <article v-if="scenarios.data && scenarios.data.length > 0">
      <ul class="flex flex-col gap-4 px-2 my-4">
        <li v-for="scenario in scenarios.data" :key="scenario.id">
          <ScenarioPreview :scenario />
        </li>
      </ul>
    </article>

  </section>

</template>

<script setup>
const scenariosStore = useScenariosStore()
const scenarios = ref([])
onMounted( async () => {
  scenarios.value = await scenariosStore.loadScenarios()
})
</script>
