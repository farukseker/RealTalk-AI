<template>
<section class="font-[rosemary] flex flex-1 flex-col max-w-md mx-auto">
  <nav>
    <div class="navbar bg-base-100 shadow-sm">
      <div class="flex-1">
        <button v-if="$route.path !== '/'" @click="$router.back" class="btn btn-ghost p-1 my-auto">
          <font-awesome :icon="faArrowLeft" />
        </button>
        <a class="btn btn-ghost text-xl my-auto px-1 text-primary-content">Wordly</a>
      </div>
      <div role="button" class="btn btn-ghost btn-circle" @click="$router.push('/media_search')">
        <font-awesome :icon="faSearch" />
      </div>
      <div role="button" class="btn btn-ghost btn-circle avatar" @click="$router.push('/settings')">
        <div class="w-10 rounded-full">
          <img
            class="object-cover"
            alt="Cute user picture avatar"
            :src="user_info?.data?.avatar" />
        </div>
      </div>
    </div>
  </nav>
  <article>
    <slot />
  </article>
  <footer class="mt-30">
    <div class="dock max-w-md mx-auto">
      <button @click="$router.push('/')" :class="$route.path === '/' ? 'dock-active':''">
        <font-awesome :icon="faHome" />
        <span class="dock-label">Home</span>
      </button>
      
      <button @click="$router.push('/worddb')" :class="$route.path === '/worddb' ? 'dock-active':''">
        <font-awesome :icon="faStar" />
        <span class="dock-label">WordDB</span>
      </button>

      <button @click="$router.push('/custom_lists')" :class="$route.path === '/custom_lists' ? 'dock-active':''">
        <font-awesome :icon="faList" />
        <span class="dock-label">Lists</span>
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
import { faArrowLeft, faStar, faHome, faGear, faSearch, faChartColumn, faList } from '@fortawesome/free-solid-svg-icons'

// const userStore = useUserStore()

definePageMeta({
  pageTransition: {
    name: 'rotate'
  }
})

const themeStore = useThemeStore()
// const user_info = ref(null)

onMounted( async () => {
  themeStore.setTheme(themeStore.theme)
  // user_info.value = await userStore.getUserInfo()
})



</script>