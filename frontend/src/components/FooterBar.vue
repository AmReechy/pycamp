<script setup>
import { RouterLink } from 'vue-router'

const year = new Date().getFullYear()
</script>

<template>
  <footer class="border-t border-white/5 bg-surface/60">
    <div class="max-w-6xl mx-auto px-5 sm:px-8 py-12 grid gap-10 md:grid-cols-3">
      <div>
        <div class="flex items-center gap-2 mb-3">
          <!--<span class="font-mono text-teal">&gt;&gt;&gt;</span>
          <span class="font-display font-semibold text-lg text-mist">
            Py<span class="text-amber">Camp</span>
          </span>-->
          <img src="/logo.png" alt="Company Logo" class="inline-block w-[120px] h-auto" />
        </div>
        <p class="text-sm text-muted leading-relaxed max-w-xs">
          A 6-week online Python holiday coaching program for Nigerian secondary
          school students &mdash; from first line of code to real projects.
        </p>
      </div>

      <div>
        <h3 class="text-sm font-semibold text-mist uppercase tracking-wide mb-3">Explore</h3>
        <ul class="space-y-2 text-sm text-muted">
          <li><RouterLink to="/" class="hover:text-teal">Home</RouterLink></li>
          <li><RouterLink to="/curriculum" class="hover:text-teal">Curriculum</RouterLink></li>
          <li><RouterLink to="/resources" class="hover:text-teal">Resources</RouterLink></li>
          <li><RouterLink to="/register" class="hover:text-teal">Register</RouterLink></li>
        </ul>
      </div>

      <div>
        <h3 class="text-sm font-semibold text-mist uppercase tracking-wide mb-3">Get in touch</h3>
        <ul class="space-y-2 text-sm text-muted">
          <li>
            <a href="https://wa.me/2349026696722" target="_blank" rel="noopener" class="hover:text-teal">
              WhatsApp: +234 902 669 6722
            </a>
          </li>
          <li>
            <a href="mailto:hello@pycamp.example" class="hover:text-teal">hello@pycamp.example</a>
          </li>
        </ul>
      </div>
    </div>

    <div class="border-t border-white/5 py-5 text-center text-xs text-muted">
      &copy; {{ year }} PyCamp. Placeholder content &mdash; replace with your own details.
    </div>
  </footer>
</template>
