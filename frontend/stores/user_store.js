import { defineStore } from 'pinia'
import { useStorage } from '@vueuse/core'

export const useUserStore = defineStore('user', () => {
  const username = useStorage('username', 'ulrich')

  const setUsername = (newUsername) => {
    username.value = newUsername
  }

  return {
    username,
    setUsername
  }
})
