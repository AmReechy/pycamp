<script setup>
import { onMounted, ref, computed } from 'vue'
import api from '../services/api'

const resources = ref([])
const isLoading = ref(true)
const loadError = ref('')

const typeOrder = ['VIDEO', 'RECORDING', 'NOTE', 'IMAGE', 'LINK']
const typeMeta = {
  VIDEO: { label: 'Class Videos', icon: '🎬' },
  RECORDING: { label: 'Class Recordings (Google Meet)', icon: '🖥️' },
  NOTE: { label: 'Notes & Materials', icon: '📄' },
  IMAGE: { label: 'Images', icon: '🖼️' },
  LINK: { label: 'Other Links', icon: '🔗' },
}

const groupedResources = computed(() => {
  const groups = {}
  for (const r of resources.value) {
    if (!groups[r.resource_type]) groups[r.resource_type] = []
    groups[r.resource_type].push(r)
  }
  return typeOrder
    .filter((t) => groups[t]?.length)
    .map((t) => ({ type: t, ...typeMeta[t], items: groups[t] }))
})

function youtubeEmbedUrl(url) {
  if (!url) return null
  try {
    const parsed = new URL(url)
    let videoId = ''
    if (parsed.hostname.includes('youtu.be')) {
      videoId = parsed.pathname.slice(1)
    } else if (parsed.searchParams.get('v')) {
      videoId = parsed.searchParams.get('v')
    } else if (parsed.pathname.includes('/embed/')) {
      return url
    }
    return videoId ? `https://www.youtube.com/embed/${videoId}` : null
  } catch {
    return null
  }
}

async function loadResources() {
  isLoading.value = true
  loadError.value = ''
  try {
    const { data } = await api.get('resources/')
    resources.value = Array.isArray(data) ? data : data.results || []
  } catch (err) {
    loadError.value = 'Could not load resources right now. Please refresh or check back later.'
  } finally {
    isLoading.value = false
  }
}

onMounted(loadResources)
</script>

<template>
  <section class="max-w-5xl mx-auto px-5 sm:px-8 py-16 sm:py-20">
    <p class="font-mono text-sm text-amber mb-3"># resources.py</p>
    <h1 class="font-display text-3xl sm:text-4xl font-bold text-mist mb-4">Class resources</h1>
    <p class="text-muted max-w-2xl mb-10">
      Class notes, assignments, recordings and useful links, all in one place.
      New resources are added here by the coaching team after each class - if
      something's missing, reach out on WhatsApp.
    </p>

    <div v-if="isLoading" class="text-muted">Loading resources…</div>

    <div v-else-if="loadError" class="rounded-xl bg-surface border border-coral/30 p-6 text-coral">
      {{ loadError }}
    </div>

    <div v-else-if="!resources.length" class="rounded-xl bg-surface border border-white/5 p-10 text-center">
      <p class="text-mist font-display font-semibold mb-2">No resources yet</p>
      <p class="text-muted text-sm">Check back after the first class - notes and recordings will show up here.</p>
    </div>

    <div v-else class="space-y-14">
      <div v-for="group in groupedResources" :key="group.type">
        <h2 class="flex items-center gap-2 font-display text-xl font-semibold text-mist mb-5">
          <span>{{ group.icon }}</span> {{ group.label }}
        </h2>

        <!-- Videos: embedded -->
        <div v-if="group.type === 'VIDEO'" class="grid sm:grid-cols-2 gap-6">
          <div v-for="item in group.items" :key="item.id" class="rounded-xl bg-surface border border-white/5 overflow-hidden">
            <div class="aspect-video bg-black">
              <iframe
                v-if="youtubeEmbedUrl(item.url)"
                :src="youtubeEmbedUrl(item.url)"
                class="w-full h-full"
                title="YouTube video"
                frameborder="0"
                allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                allowfullscreen
              ></iframe>
              <a v-else :href="item.url" target="_blank" rel="noopener" class="flex items-center justify-center h-full text-teal text-sm">
                Watch video
              </a>
            </div>
            <div class="p-4">
              <p class="text-mist font-medium">{{ item.title || 'Class video' }}</p>
              <p v-if="item.description" class="text-sm text-muted mt-1">{{ item.description }}</p>
              <p v-if="item.week_label" class="text-xs text-teal mt-2">{{ item.week_label }}</p>
            </div>
          </div>
        </div>

        <!-- Recordings & Links: card with external link -->
        <div v-else-if="group.type === 'RECORDING' || group.type === 'LINK'" class="grid sm:grid-cols-2 gap-6">
          <a
            v-for="item in group.items"
            :key="item.id"
            :href="item.url"
            target="_blank"
            rel="noopener"
            class="rounded-xl bg-surface border border-white/5 p-5 hover:border-teal/40 transition-colors flex items-start gap-4"
          >
            <span class="mt-0.5 flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-teal/15 text-teal">
              <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
                <path stroke-linecap="round" stroke-linejoin="round" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
              </svg>
            </span>
            <span>
              <span class="block text-mist font-medium">
                {{ item.title || (group.type === 'RECORDING' ? 'Class recording' : 'Resource link') }}
              </span>
              <span v-if="item.description" class="block text-sm text-muted mt-1">{{ item.description }}</span>
              <span v-if="item.week_label" class="block text-xs text-teal mt-2">{{ item.week_label }}</span>
            </span>
          </a>
        </div>

        <!-- Images -->
        <div v-else-if="group.type === 'IMAGE'" class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
          <div v-for="item in group.items" :key="item.id" class="rounded-xl bg-surface border border-white/5 overflow-hidden">
            <img v-if="item.file_url" :src="item.file_url" :alt="item.title || 'Class image'" class="w-full h-48 object-cover" />
            <div class="p-4">
              <p class="text-mist font-medium">{{ item.title || 'Image' }}</p>
              <p v-if="item.week_label" class="text-xs text-teal mt-2">{{ item.week_label }}</p>
            </div>
          </div>
        </div>

        <!-- Notes / documents -->
        <div v-else-if="group.type === 'NOTE'" class="grid sm:grid-cols-2 gap-6">
          <a
            v-for="item in group.items"
            :key="item.id"
            :href="item.file_url || item.url"
            target="_blank"
            rel="noopener"
            class="rounded-xl bg-surface border border-white/5 p-5 hover:border-teal/40 transition-colors flex items-start gap-4"
          >
            <span class="mt-0.5 flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-amber/15 text-amber">
              <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
                <path stroke-linecap="round" stroke-linejoin="round" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
              </svg>
            </span>
            <span>
              <span class="block text-mist font-medium">{{ item.title || 'Class note' }}</span>
              <span v-if="item.description" class="block text-sm text-muted mt-1">{{ item.description }}</span>
              <span v-if="item.week_label" class="block text-xs text-teal mt-2">{{ item.week_label }}</span>
            </span>
          </a>
        </div>
      </div>
    </div>
  </section>
</template>
