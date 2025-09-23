<template>
<section class="font-[rosemary] flex flex-1 flex-col max-w-md mx-auto">
  <article>
    <slot />
  </article>
  <footer class="">
    <div class="dock max-w-md mx-auto">
      <button @click="$router.push('/')" :class="$route.path === '/' ? 'dock-active':''">
        <font-awesome :icon="faHome" />
        <span class="dock-label">Home</span>
      </button>
      
      <button @click="$router.push('/worddb')" :class="$route.path === '/worddb' ? 'dock-active':''">
        <font-awesome :icon="faStar" />
        <span class="dock-label">WordDB</span>
      </button>

      <button @click="$router.push('/stats')" :class="$route.path === '/stats' ? 'dock-active':''">
        <font-awesome :icon="faChartColumn" />
        <span class="dock-label">Stats</span>
      </button>
      
      <button @click="$router.push('/settings')" :class="$route.path === '/settings' ? 'dock-active':''">
        <font-awesome :icon="faGear" />
        <span class="dock-label">Settings</span>
      </button>
    </div>
  </footer>
</section>
</template>

<script setup>
definePageMeta({
  pageTransition: {
    name: 'rotate'
  }
})
const themeStore = useThemeStore()

onMounted(() => {
  themeStore.setTheme(themeStore.theme)
})

import { faStar, faHome, faGear, faSearch, faChartColumn } from '@fortawesome/free-solid-svg-icons'


</script>