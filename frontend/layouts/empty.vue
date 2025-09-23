<template>
<slot />
</template>

<script setup>
// const userStore = useUserStore()

const themeStore = useThemeStore()
// const user_info = ref(null)

onMounted( async () => {
  themeStore.setTheme(themeStore.theme)
  // user_info.value = await userStore.getUserInfo()
})



</script>