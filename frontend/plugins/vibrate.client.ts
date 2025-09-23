export default defineNuxtPlugin(() => {
  return {
    provide: {
      vibrate: (pattern: number | number[]) => {
        if (typeof navigator !== "undefined" && "vibrate" in navigator) {
          navigator.vibrate(pattern)
        } else {
          console.warn("Vibration API not supported on this device")
        }
      }
    }
  }
})
