import { defineStore } from 'pinia'
import { useStorage } from '@vueuse/core'
import { useUserStore } from './user_store'


export const useScenariosStore = defineStore('scenario', () => {
  const scenarios_raw = useStorage('scenarios_raw_data', {})
  const { $api } = useNuxtApp()
  const userStore = useUserStore()

  const loadScenarios = async () => {
    const username = userStore.username
    if (!username) return null

    try {
      const response = await $api(`/scenarios?user_id=${username}`, { rawResponse: true })
      scenarios_raw.value = {
        data: response || [],
        timestamp: Date.now(),
        error: null
      }
      return scenarios_raw.value
    } catch (err) {
      scenarios_raw.value = {
        data: [],
        timestamp: Date.now(),
        error: err.message || 'API request failed'
      }
      return scenarios_raw.value
    }
  }

  const getScenarios = async (search = '') => {
    const username = userStore.username
    if (!username) return { data: [], error: 'No username set' }

    const cached = scenarios_raw.value
    const now = Date.now()

    if (!cached || now - cached.timestamp > 600_000) {
      await loadScenarios()
    }

    let data = scenarios_raw.value?.data || []

    if (search) {
      const lowerSearch = search.toLowerCase()
      data = data.filter(
        s =>
          s.title.toLowerCase().includes(lowerSearch) ||
          s.steps.some(step => step.toLowerCase().includes(lowerSearch))
      )
    }

    return { data, error: scenarios_raw.value?.error || null }
  }

  const getScenarioById = async (id) => {
    const cached = scenarios_raw.value
    const now = Date.now()

    if (!cached || now - cached.timestamp > 600_000) {
      await loadScenarios()
    }

    const data = scenarios_raw.value?.data || []
    return data.find(s => String(s.id) === String(id)) || null
  }

  return {
    scenarios_raw,
    loadScenarios,
    getScenarios,
    getScenarioById
  }
})
