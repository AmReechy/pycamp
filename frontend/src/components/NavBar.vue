<script setup>
import { ref } from 'vue'
import { RouterLink } from 'vue-router'

const isOpen = ref(false)

const links = [
  { to: '/', label: 'Home' },
  { to: '/curriculum', label: 'Curriculum' },
  { to: '/resources', label: 'Resources' },
]

function closeMenu() {
  isOpen.value = false
}
</script>

<template>
  <header class="sticky top-0 z-40 border-b border-white/5 bg-ink/80 backdrop-blur-md">
    <nav class="max-w-6xl mx-auto px-5 sm:px-8 h-16 flex items-center justify-between">
      <RouterLink to="/" class="flex items-center gap-2 shrink-0" @click="closeMenu">
        <!--<span class="font-mono text-teal text-lg">&gt;&gt;&gt;</span>
        <span class="font-display font-semibold text-lg text-mist tracking-tight">
        Py<span class="text-amber">Camp</span>
        </span>-->
        <img src="/logo.png" alt="Company Logo" class="inline-block w-[120px] h-auto" />
      </RouterLink>

      <div class="hidden md:flex items-center gap-8">
        <RouterLink
          v-for="link in links"
          :key="link.to"
          :to="link.to"
          class="text-sm font-medium text-muted hover:text-mist transition-colors"
          active-class="!text-teal"
        >
          {{ link.label }}
        </RouterLink>
        <RouterLink
          to="/register"
          class="rounded-full bg-teal text-ink font-semibold text-sm px-5 py-2.5 hover:bg-amber transition-colors"
        >
          Register now
        </RouterLink>
      </div>

      <button
        class="md:hidden text-mist p-2"
        aria-label="Toggle menu"
        @click="isOpen = !isOpen"
      >
        <svg v-if="!isOpen" xmlns="http://www.w3.org/2000/svg" class="w-7 h-7" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.8">
          <path stroke-linecap="round" stroke-linejoin="round" d="M4 7h16M4 12h16M4 17h16" />
        </svg>
        <svg v-else xmlns="http://www.w3.org/2000/svg" class="w-7 h-7" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.8">
          <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12" />
        </svg>
      </button>
    </nav>

    <transition name="fade">
      <div v-if="isOpen" class="md:hidden border-t border-white/5 bg-ink px-5 py-4 flex flex-col gap-4">
        <RouterLink
          v-for="link in links"
          :key="link.to"
          :to="link.to"
          class="text-base font-medium text-muted hover:text-mist"
          active-class="!text-teal"
          @click="closeMenu"
        >
          {{ link.label }}
        </RouterLink>
        <RouterLink
          to="/register"
          class="rounded-full bg-teal text-ink font-semibold text-sm px-5 py-2.5 text-center"
          @click="closeMenu"
        >
          Register now
        </RouterLink>
      </div>
    </transition>
  </header>
</template>
