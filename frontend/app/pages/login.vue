<script setup lang="ts">
import { LoginForm } from '~/features/session/login'
import { BRAND } from '~/shared/theme'

definePageMeta({ middleware: 'guest' })

useHead({ title: `Вход — ${BRAND.name}` })
</script>

<template>
  <LoginForm />
</template>
