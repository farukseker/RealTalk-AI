export const useVibrate = () => {
  const { $vibrate } = useNuxtApp()

  const vibrate = (pattern: number | number[] = 200) => {
    $vibrate(pattern)
  }

  return { vibrate }
}
