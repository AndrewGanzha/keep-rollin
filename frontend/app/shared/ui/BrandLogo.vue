<script setup lang="ts">
import { computed } from 'vue'
import { BRAND } from '~/shared/theme'

const props = withDefaults(defineProps<{
  /** Текст для скринридеров; по умолчанию — имя бренда. */
  alt?: string
  /** Высота знака в px; ширина считается по пропорции картинки. */
  height?: number
  /** Тёмная тема: знак с белой надписью. */
  dark?: boolean
}>(), {
  alt: BRAND.name,
  height: 28,
  dark: false,
})

const src = computed(() => (props.dark ? BRAND.logoOnDark : BRAND.logoOnLight))
</script>

<template>
  <img
    class="brand-logo"
    :src="src"
    :alt="alt"
    :style="{ height: `${height}px` }"
  >
</template>

<style scoped>
.brand-logo {
  display: block;
  width: auto;
}
</style>
