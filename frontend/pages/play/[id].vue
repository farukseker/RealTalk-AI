<template>
  <div v-if="showEndModal" class="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
  <div class="bg-white rounded-2xl shadow-xl p-6 w-72 flex flex-col gap-4">
    <h2 class="text-lg font-bold text-center">Scenario Finished 🎉</h2>
    <p class="text-sm text-gray-600 text-center">
      Would you like to play again or go back to menu?
    </p>
    <div class="flex justify-between gap-2">
      <button @click="handleRestart" class="btn btn-primary w-1/2">Play Again</button>
      <button @click="$router.push('/')" class="btn btn-outline w-1/2">Back to Menu</button>
    </div>
  </div>
</div>
<div class="flex flex-col min-h-screen max-w-md mx-auto bg-base-100">

  <!-- Header -->
  <div class="sticky top-0 z-10">
    <div class="flex">
        <button v-if="$route.path !== '/'" @click="$router.back" class="btn btn-ghost p-1 my-auto">
          <font-awesome :icon="faArrowLeft" />
        </button>
        <h2 class="text-2xl text-center my-auto mx-auto -ps-6">{{ scenario_info.title }}</h2>
    </div>
    <img
      v-if="scenario_info.poster_url"
      class="max-h-25 w-full object-cover rounded"
      :src="`/${scenario_info.poster_url}`"
      alt="Scenario Poster"
    />
    <hr class="my-2 border-base-300" />
  </div>

  <!-- Chat Container -->
  <div
    ref="chatContainer"
    class="flex-1 overflow-y-auto p-2 flex flex-col gap-2"
  >
    <div
      v-for="msg in history"
      :key="msg.timestamp"
      class="flex gap-2"
    >
      <div
        v-if="msg.role === 'user'"
        class="ml-auto bg-blue-500 text-white p-2 rounded-xl max-w-xs break-words"
      >
        {{ msg.message }}
      </div>
      <div
        v-else
        class="bg-gray-300 text-black p-2 rounded-xl max-w-xs break-words flex gap-2"
      >
        <img class="w-8 h-8 mt-[5px] rounded-full shadow object-cover" :src="`/${scenario_info.avatar_url}`" alt="">
        <span class="my-auto">{{ msg.message }}</span>
      </div>
    </div>

    <div v-if="isTyping" class="bg-gray-300 text-black p-2 rounded-xl w-16 animate-pulse">
      <span class="dot"></span><span class="dot"></span><span class="dot"></span>
    </div>
  </div>

  <!-- Input Bar -->
  <div class="sticky bottom-0 left-0 right-0 bg-base-200 p-2 pb-safe flex gap-2 w-full rounded-t-lg">
    <input
      v-model="inputMessage"
      @focus="scrollToBottom"
      @keyup.enter="sendMessage"
      class="input w-full"
      type="text"
      placeholder="Type your message..."
      :disabled="inputDisabled"
    />
    <button
      @click="sendMessage"
      class="btn btn-circle btn-primary text-base text-base-100"
    >
      <font-awesome :icon="faComment" />
    </button>
  </div>

</div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, nextTick } from 'vue'
import { useRoute } from 'vue-router'
import { faComment, faArrowLeft } from '@fortawesome/free-solid-svg-icons'
import { useNuxtApp } from '#app'
import { useUserStore } from '/stores/user_store'
import { useScenariosStore } from '/stores/scenario_store'

definePageMeta({ layout: 'empty' })

const router = useRoute()
const { $api } = useNuxtApp()
const userStore = useUserStore()
const scenariosStore = useScenariosStore()

const { id } = router.params
const history = ref([])
const inputMessage = ref('')
const inputDisabled = ref(false)
const isTyping = ref(false)

const showEndModal = ref(false)

const chatWrapper = ref(null)
const chatContainer = ref(null)

const scenario_info = ref({})

const get_scenario_info = async () => {
    scenario_info.value = await scenariosStore.getScenarioById(id)
}

const adjustHeight = () => {
  if (!chatWrapper.value) return
  const height = window.visualViewport
    ? window.visualViewport.height
    : window.innerHeight
  chatWrapper.value.style.height = `${height}px`

  setTimeout(() => {
    scrollToBottom()
  }, 50)
}

const handleFocus = (e) => {
  adjustHeight()
  nextTick(() => {
    e.target.scrollIntoView({ behavior: 'smooth', block: 'center' })
  })
}

const scrollToBottom = () => {
  nextTick(() => {
    if (chatContainer.value) {
      chatContainer.value.scrollTop = chatContainer.value.scrollHeight
    }
  })
}

const loadChatHistory = async () => {
  const res = await $api(`/history/${userStore.username}/${id}`)
  history.value = res.history
  inputDisabled.value = res.completed

  if (res.completed) {
    showEndModal.value = true
  }

  scrollToBottom()
}

const handleRestart = async () => {
  try {
    await $api('/restart', {
      method: 'POST',
      body: {
        user_id: userStore.username,
        scenario_id: Number(id)
      }
    })
    history.value = []         // geçmişi temizle
    inputDisabled.value = false
    showEndModal.value = false // modalı kapat
    scrollToBottom()
  } catch (err) {
    console.error(err)
  }
}

const sendMessage = async () => {
  if (!inputMessage.value.trim()) return

  history.value.push({
    role: 'user',
    message: inputMessage.value,
    timestamp: new Date().toISOString()
  })
  scrollToBottom()

  const payload = {
    user_id: userStore.username,
    scenario_id: Number(id),
    message: inputMessage.value
  }

  inputMessage.value = ''
  isTyping.value = true

  try {
    const res = await $api('/chat', {
      method: 'POST',
      body: payload
    })
    history.value.push({
      role: 'assistant',
      message: res.reply,
      timestamp: new Date().toISOString()
    })
    if (res.completed){
        inputDisabled.value = true
        showEndModal.value = true 
    }
  } finally {
    isTyping.value = false
    scrollToBottom()
  }
}

onMounted(() => {
  adjustHeight()
  window.addEventListener('resize', adjustHeight)
  window.visualViewport?.addEventListener('resize', adjustHeight)
  loadChatHistory()
  get_scenario_info()
})

onUnmounted(() => {
  window.removeEventListener('resize', adjustHeight)
  window.visualViewport?.removeEventListener('resize', adjustHeight)
})
</script>

<style scoped>
.pb-safe {
  padding-bottom: calc(env(safe-area-inset-bottom) + 0.5rem);
}

.dot {
  display: inline-block;
  width: 6px;
  height: 6px;
  margin: 0 1px;
  background: black;
  border-radius: 50%;
  animation: blink 1s infinite alternate;
}

.dot:nth-child(2) {
  animation-delay: 0.2s;
}
.dot:nth-child(3) {
  animation-delay: 0.4s;
}

@keyframes blink {
  0% { opacity: 0.3; transform: translateY(0px); }
  100% { opacity: 1; transform: translateY(-2px); }
}
</style>
