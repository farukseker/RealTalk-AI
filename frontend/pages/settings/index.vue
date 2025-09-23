<template>
    <article class="px-2 my-10 flex flex-col gap-4">
        <div class="shadow p-2 rounded w-full btn" @click="$router.push('/settings/theme')">
            <font-awesome :icon="faCircleHalfStroke" /> 
            Theme
        </div>
        <hr>
        <div class="shadow p-2 rounded w-full btn text-error" @click="logout">
            <font-awesome :icon="faDoorOpen" /> Exit
        </div>
        <span class="text-gray-700 underline text-center">
            Version | 0.01.25
        </span>
    </article>
</template>

<script setup>
import { faDoorOpen, faCircleHalfStroke } from '@fortawesome/free-solid-svg-icons'

const accessToken = useCookie('access_token')
const refreshToken = useCookie('refresh_token')
const router = useRouter()

const logout = () => {
  accessToken.value = ''
  refreshToken.value = ''
  router.push('/auth/login')
}

</script>