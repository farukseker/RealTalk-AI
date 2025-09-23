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
            class="object-cover shadow"
            alt="Cute user picture avatar"
            src="/pp.jpg" />
        </div>
      </div>
    </div>
  </nav>
  <article>
    <slot />
  </article>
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