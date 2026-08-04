<script setup>
import NavBar from './components/NavBar.vue'
import FooterBar from './components/FooterBar.vue'
import WhatsAppFloat from './components/WhatsAppFloat.vue'
import ShareFloat from './components/ShareFloat.vue'
</script>

<template>
  <div class="min-h-screen flex flex-col bg-ink">
    <NavBar />
    <main class="flex-1">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>
    <FooterBar />
    <WhatsAppFloat />
    <ShareFloat />
  </div>
</template>

<style>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.25s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
