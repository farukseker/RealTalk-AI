import { defineNuxtPlugin, useCookie, useRuntimeConfig, useRouter } from '#app'

export default defineNuxtPlugin((nuxtApp) => {

  const api = $fetch.create({
    baseURL: 'http://192.168.163.97:6320',
    retryStatusCodes: [401],
    retry: 1,
    async onRequest({ options }) {
      options.headers = {
        ...options.headers,
      }
    },
  })

  nuxtApp.provide('api', api)
})
