<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'

const codeLines = [
  'def build_something(idea):',
  '    skills = ["python", "logic", "creativity"]',
  '    while idea.is_not_finished():',
  '        idea.apply(skills)',
  '    return "a real project, built by you"',
  '',
  'print(build_something("your first app"))',
]

const displayedLines = ref([])
const currentLine = ref('')
const isDrawing = ref(false)

let stopped = false
let timeoutId = null

const prefersReducedMotion =
  typeof window !== 'undefined' &&
  window.matchMedia &&
  window.matchMedia('(prefers-reduced-motion: reduce)').matches

function wait(ms) {
  return new Promise((resolve) => {
    timeoutId = setTimeout(resolve, ms)
  })
}

function typeLine(line) {
  return new Promise((resolve) => {
    let i = 0
    currentLine.value = ''
    function step() {
      if (stopped) return resolve()
      if (i <= line.length) {
        currentLine.value = line.slice(0, i)
        i += 1
        timeoutId = setTimeout(step, 16)
      } else {
        currentLine.value = ''
        resolve()
      }
    }
    step()
  })
}

function highlight(line) {
  const escaped = line
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')

  return escaped
    .replace(/(&quot;.*?&quot;|"[^"]*")/g, '<span class="text-amber">$1</span>')
    .replace(
      /\b(def|while|return|print|import)\b/g,
      '<span class="text-teal">$1</span>'
    )
}

async function runSequence() {
  while (!stopped) {
    displayedLines.value = []
    isDrawing.value = false
    for (const line of codeLines) {
      if (stopped) return
      await typeLine(line)
      if (stopped) return
      displayedLines.value.push(line)
    }
    isDrawing.value = true
    await wait(4200)
    if (stopped) return
    isDrawing.value = false
    await wait(700)
  }
}

onMounted(() => {
  if (prefersReducedMotion) {
    displayedLines.value = codeLines
    isDrawing.value = true
    return
  }
  runSequence()
})

onBeforeUnmount(() => {
  stopped = true
  if (timeoutId) clearTimeout(timeoutId)
})
</script>

<template>
  <div class="grid lg:grid-cols-2 gap-6 items-center">
    <!-- Terminal window -->
    <div class="rounded-2xl bg-surface border border-white/5 shadow-2xl shadow-black/40 overflow-hidden">
      <div class="flex items-center gap-2 px-4 py-3 bg-white/5 border-b border-white/5">
        <span class="w-3 h-3 rounded-full bg-coral/80"></span>
        <span class="w-3 h-3 rounded-full bg-amber/80"></span>
        <span class="w-3 h-3 rounded-full bg-teal/80"></span>
        <span class="ml-3 text-xs text-muted font-mono">hero.py</span>
      </div>
      <div class="p-5 sm:p-6 font-mono text-sm sm:text-[15px] leading-7 min-h-[270px]">
        <div v-for="(line, idx) in displayedLines" :key="idx" class="whitespace-pre text-mist">
          <span class="text-muted select-none">{{ String(idx + 1).padStart(2, '0') }}</span>
          <span class="ml-3" v-html="highlight(line) || '&nbsp;'"></span>
        </div>
        <div class="whitespace-pre text-mist">
          <span class="text-muted select-none">{{ String(displayedLines.length + 1).padStart(2, '0') }}</span>
          <span class="ml-3">{{ currentLine }}<span class="inline-block w-2 h-4 bg-teal align-middle animate-blink ml-0.5"></span></span>
        </div>
      </div>
    </div>

    <!-- Code-spark signature animation -->
    <!-- <div class="flex justify-center lg:justify-start">
      <svg viewBox="0 0 200 200" class="w-44 h-44 sm:w-56 sm:h-56 animate-floaty" aria-hidden="true">
        <defs>
          <linearGradient id="sparkGradA" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#2DD4BF" />
            <stop offset="100%" stop-color="#FF6B6B" />
          </linearGradient>
          <linearGradient id="sparkGradB" x1="1" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#F5B942" />
            <stop offset="100%" stop-color="#2DD4BF" />
          </linearGradient>
        </defs>
        <path
          d="M74 38 L28 100 L74 162"
          fill="none"
          stroke="url(#sparkGradA)"
          stroke-width="11"
          stroke-linecap="round"
          stroke-linejoin="round"
          class="spark-path"
          :class="{ 'is-drawing': isDrawing }"
        />
        <path
          d="M126 38 L172 100 L126 162"
          fill="none"
          stroke="url(#sparkGradB)"
          stroke-width="11"
          stroke-linecap="round"
          stroke-linejoin="round"
          class="spark-path spark-path-delay"
          :class="{ 'is-drawing': isDrawing }"
        />
        <path
          d="M100 28 L110 92 L100 100 L90 92 Z"
          fill="#F5B942"
          class="spark-diamond"
          :class="{ 'is-visible': isDrawing }"
        />
      </svg>
    </div>-->
  </div>
</template>

<style scoped>
.spark-path {
  stroke-dasharray: 260;
  stroke-dashoffset: 260;
  transition: stroke-dashoffset 1.1s ease;
}
.spark-path.is-drawing {
  stroke-dashoffset: 0;
}
.spark-path-delay {
  transition-delay: 0.15s;
}
.spark-diamond {
  opacity: 0;
  transform-origin: 100px 100px;
  transform: scale(0.4);
  transition: opacity 0.5s ease 0.9s, transform 0.5s ease 0.9s;
}
.spark-diamond.is-visible {
  opacity: 1;
  transform: scale(1);
}

@media (prefers-reduced-motion: reduce) {
  .spark-path,
  .spark-diamond {
    transition: none !important;
    stroke-dashoffset: 0 !important;
    opacity: 1 !important;
    transform: scale(1) !important;
  }
}
</style>
