<script setup>
import { ref, onBeforeUnmount } from 'vue'

const SITE_URL = 'https://teachmepython.netlify.app/'
const SITE_TITLE = 'TeachMePython — Holiday Python Programming Training for Secondary School Students'

const isMenuOpen = ref(false)
const justCopied = ref(false)
const canNativeShare = typeof navigator !== 'undefined' && !!navigator.share

const shareLinks = [
  {
    name: 'WhatsApp',
    color: 'text-[#25D366]',
    href: `https://wa.me/?text=${encodeURIComponent(SITE_TITLE + ' — ' + SITE_URL)}`,
  },
  {
    name: 'X (Twitter)',
    color: 'text-mist',
    href: `https://twitter.com/intent/tweet?text=${encodeURIComponent(SITE_TITLE)}&url=${encodeURIComponent(SITE_URL)}`,
  },
  {
    name: 'Facebook',
    color: 'text-[#1877F2]',
    href: `https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(SITE_URL)}`,
  },
  {
    name: 'Email',
    color: 'text-amber',
    href: `mailto:?subject=${encodeURIComponent(SITE_TITLE)}&body=${encodeURIComponent(SITE_URL)}`,
  },
]

async function handleShareClick() {
  if (canNativeShare) {
    try {
      await navigator.share({ title: SITE_TITLE, url: SITE_URL })
    } catch {
      // Person cancelled the native share sheet - nothing to do.
    }
    return
  }
  isMenuOpen.value = !isMenuOpen.value
}

async function copyLink() {
  try {
    await navigator.clipboard.writeText(SITE_URL)
    justCopied.value = true
    setTimeout(() => (justCopied.value = false), 2000)
  } catch {
    // Clipboard API unavailable/blocked - silently ignore.
  }
  isMenuOpen.value = false
}

function closeMenu() {
  isMenuOpen.value = false
}

onBeforeUnmount(closeMenu)
</script>

<template>
  <div class="fixed bottom-24 right-6 z-50">
    <!-- Click-outside overlay, only present while the menu is open -->
    <div v-if="isMenuOpen" class="fixed inset-0 -z-10" @click="closeMenu"></div>

    <!-- Popover menu (desktop / no native share) -->
    <transition name="pop">
      <div
        v-if="isMenuOpen"
        class="absolute bottom-16 right-0 w-56 rounded-xl bg-surface border border-white/10 shadow-2xl shadow-black/40 p-2"
      >
        <a
          v-for="link in shareLinks"
          :key="link.name"
          :href="link.href"
          target="_blank"
          rel="noopener"
          class="flex items-center gap-3 px-3 py-2.5 rounded-lg hover:bg-white/5 transition-colors text-sm text-mist"
          @click="closeMenu"
        >
          <span :class="link.color" class="font-semibold">●</span>
          Share on {{ link.name }}
        </a>
        <button
          type="button"
          class="w-full flex items-center gap-3 px-3 py-2.5 rounded-lg hover:bg-white/5 transition-colors text-sm text-mist text-left"
          @click="copyLink"
        >
          <span class="text-teal font-semibold">●</span>
          {{ justCopied ? 'Link copied!' : 'Copy link' }}
        </button>
      </div>
    </transition>

    <!-- Floating trigger button -->
    <button
      type="button"
      aria-label="Share this website"
      class="flex items-center justify-center w-14 h-14 rounded-full bg-teal text-ink shadow-xl shadow-black/30 hover:bg-amber hover:scale-110 transition-all"
      @click="handleShareClick"
    >
      <svg xmlns="http://www.w3.org/2000/svg" class="w-6 h-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
        <path
          stroke-linecap="round"
          stroke-linejoin="round"
          d="M8.684 13.342a3 3 0 100-2.684m0 2.684a3 3 0 110-2.684m0 2.684l6.632 3.316m-6.632-6l6.632-3.316m0 0a3 3 0 105.367-2.684 3 3 0 00-5.367 2.684zm0 8.684a3 3 0 105.368 2.684 3 3 0 00-5.368-2.684z"
        />
      </svg>
    </button>
  </div>
</template>

<style scoped>
.pop-enter-active,
.pop-leave-active {
  transition: opacity 0.15s ease, transform 0.15s ease;
}
.pop-enter-from,
.pop-leave-to {
  opacity: 0;
  transform: translateY(6px) scale(0.97);
}
</style>