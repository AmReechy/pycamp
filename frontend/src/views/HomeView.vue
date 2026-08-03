<script setup>
import { RouterLink } from 'vue-router'
import TerminalHero from '../components/TerminalHero.vue'

// Everything below is placeholder copy - replace with your real program
// details before you launch.
const fee = '₦40,000' 
const quickInfo = [ 
  { label: 'Dates', value: 'Mon, Aug 10 – Fri, Sep 11, 2026', icon: 'calendar' },
  { label: 'Class time', value: 'Mon / Tue/ Thu / Fri, 9AM - 12NOON OR 2PM - 5PM  (WAT)', icon: 'clock' },
  { label: 'Mode', value: '100% online via Google Meet', icon: 'laptop' },
  { label: 'Fee', value: fee + ' ' + 'for the full 5 weeks', icon: 'coin' },
]

const highlights = [
  'Core Python programming, from variables to object-oriented code',
  'Practical projects to understand the diverse applications of python',
  'Building desktop apps with Tkinter and games with Pygame',
  'A first taste of data analysis with Pandas, and web apps with Flask',
  'Introduction to other essential coding technologies along the way: Git, GitHub, HTML, CSS, SQL  & JavaScript',
]

const requirements = [
  'A laptop or desktop computer (phones/tablets are not ideal for coding)',
  'A stable internet connection for live Google Meet classes',
  'Python 3 software installed, or a willingness to have it set up on day one',
  'Ages 10 and above (JS1 – SS3 students), no prior coding experience needed',
  'Curiosity and proficiency in basic maths will help a lot',
  'A quiet space and about 15-20 hours a week for class + practice',
]

const audience = [
  { title: 'Curious beginners', text: "Never written a line of code ? Don't worry! We start from scratch." },
  { title: 'Young builders', text: 'Already trying to code but want to learn programming properly and build real projects ? This program is perfect for you.' },
  //{ title: 'Parents & guardians', text: 'Looking for a safe, productive way for your child to spend the holiday.' },
]
</script>

<template>
  <div>
    <!-- HERO -->
    <section class="relative overflow-hidden">
      <div class="absolute inset-0 pointer-events-none">
        <div class="absolute -top-24 -left-24 w-96 h-96 bg-teal/10 rounded-full blur-3xl"></div>
        <div class="absolute top-1/3 -right-24 w-96 h-96 bg-coral/10 rounded-full blur-3xl"></div>
      </div>

      <div class="relative max-w-6xl mx-auto px-5 sm:px-8 pt-14 sm:pt-20 pb-16 sm:pb-24">
        <div class="grid lg:grid-cols-2 gap-12 items-center">
          <div class="animate-fadeUp">
            <p class="font-mono text-teal text-sm mb-4">&gt;&gt;&gt; import holiday_coaching</p>
            <h1 class="font-display text-4xl sm:text-5xl lg:text-6xl font-bold leading-[1.05] text-mist">
              Turn this long holiday into
              <span class="text-gradient">your first real Python skills.</span>
            </h1>
            <p class="mt-6 text-base sm:text-lg text-muted max-w-lg">
              A 5-week live online Python Programming Training program for Nigerian secondary school students. This is a great way for students to spend their summer holiday productively by acquiring a valuable coding skill. 
            </p>

            <div class="mt-8 flex flex-wrap gap-3 text-base">
              <span class="px-4 py-2 rounded-full bg-surface border border-white/10  text-mist">🗓️ Starts August 10</span>
              <span class="px-4 py-2 rounded-full bg-surface border border-white/10  text-mist">📅 5 weeks</span>
              <span class="px-4 py-2 rounded-full bg-surface border border-white/10 text-mist">💰 {{fee}}</span>
              <span class="px-4 py-2 rounded-full bg-surface border border-white/10 text-mist">🛠️ Practical Projects</span>
              <span class="px-4 py-2 rounded-full bg-surface border border-white/10 text-mist">👦 Age 10+</span>
              <span class="px-4 py-2 rounded-full bg-surface border border-white/10 text-mist">⏰ Morning or Afternoon Session</span>
              <span class="px-4 py-2 rounded-full bg-surface border border-white/10  text-mist">🌱 Beginner friendly</span>
            </div>

            <div class="mt-9 flex flex-wrap gap-4">
              <RouterLink
                to="/register"
                class="rounded-full bg-teal text-ink font-semibold px-7 py-3.5 hover:bg-amber transition-colors shadow-lg shadow-teal/20"
              >
                Reserve your spot
              </RouterLink>
              <RouterLink
                to="/curriculum"
                class="rounded-full border border-white/15 text-mist font-semibold px-7 py-3.5 hover:border-teal hover:text-teal transition-colors"
              >
                View curriculum
              </RouterLink>
            </div>
          </div>

          <TerminalHero />
        </div>
      </div>
    </section>

    <!-- QUICK INFO STRIP -->
    <section class="border-y border-white/5 bg-surface/50">
      <div class="max-w-6xl mx-auto px-5 sm:px-8 py-10 grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <div
          v-for="item in quickInfo"
          :key="item.label"
          class="rounded-xl bg-surface border border-white/5 p-5 hover:border-teal/40 transition-colors"
        >
          <p class="text-xs uppercase tracking-wide text-muted mb-2">{{ item.label }}</p>
          <p class="text-mist font-medium leading-snug">{{ item.value }}</p>
        </div>
      </div>
    </section>

    <!-- WHAT YOU'LL LEARN -->
    <section class="max-w-6xl mx-auto px-5 sm:px-8 py-20">
      <div class="grid lg:grid-cols-2 gap-12 items-start">
        <div>
          <p class="font-mono text-sm text-amber mb-3"># what-you-will-build</p>
          <h2 class="font-display text-3xl sm:text-4xl font-bold text-mist mb-5">
            The classes will go beyond theory and help you build real practical projects.
          </h2>
          <p class="text-muted leading-relaxed mb-6 max-w-lg">
            Every module ends with something students can actually run and show
            off: a game, a small app, or a script that does something useful.
            You will be able to see how the code you write controls the behaviour of an actual program.
            The full breakdown, week by week, lives on the curriculum page.
          </p>
          <RouterLink to="/curriculum" class="inline-flex items-center gap-2 text-teal font-semibold hover:text-amber transition-colors">
            See the full curriculum
            <svg xmlns="http://www.w3.org/2000/svg" class="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
              <path stroke-linecap="round" stroke-linejoin="round" d="M13 7l5 5m0 0l-5 5m5-5H6" />
            </svg>
          </RouterLink>
        </div>

        <ul class="grid sm:grid-cols-2 gap-4">
          <li
            v-for="(item, idx) in highlights"
            :key="idx"
            class="rounded-xl bg-surface border border-white/5 p-5 text-sm text-mist leading-relaxed"
          >
            {{ item }}
          </li>
        </ul>
      </div>
    </section>

    <!-- WHO IT'S FOR -->
    <section class="bg-surface/50 border-y border-white/5">
      <div class="max-w-6xl mx-auto px-5 sm:px-8 py-20">
        <p class="font-mono text-sm text-amber mb-3"># who-this-is-for</p>
        <h2 class="font-display text-3xl sm:text-4xl font-bold text-mist mb-10">Is this camp for your child?</h2>
        <div class="grid md:grid-cols-3 gap-6">
          <div v-for="a in audience" :key="a.title" class="rounded-xl bg-ink border border-white/5 p-6">
            <h3 class="font-display font-semibold text-mist mb-2">{{ a.title }}</h3>
            <p class="text-sm text-muted leading-relaxed">{{ a.text }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- REQUIREMENTS -->
    <section class="max-w-6xl mx-auto px-5 sm:px-8 py-20">
      <div class="grid lg:grid-cols-2 gap-12">
        <div>
          <p class="font-mono text-sm text-amber mb-3"># requirements.txt</p>
          <h2 class="font-display text-3xl sm:text-4xl font-bold text-mist mb-5">What you'll need</h2>
          <p class="text-muted leading-relaxed max-w-md">
            Nothing fancy - just a computer, an internet connection, and curiosity to learn. We'll
            help with the Python setup on day one of class.
          </p>
        </div>
        <ul class="space-y-4">
          <li v-for="(req, idx) in requirements" :key="idx" class="flex items-start gap-3">
            <span class="mt-1 flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-teal/15 text-teal">
              <svg xmlns="http://www.w3.org/2000/svg" class="w-3.5 h-3.5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="3">
                <path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7" />
              </svg>
            </span>
            <span class="text-mist text-sm sm:text-base leading-relaxed">{{ req }}</span>
          </li>
        </ul>
      </div>
    </section>

    <!-- FEE / FINAL CTA -->
    <section class="max-w-6xl mx-auto px-5 sm:px-8 pb-24">
      <div class="rounded-3xl bg-gradient-to-br from-surface via-surface to-surfacelight border border-white/10 p-10 sm:p-14 text-center relative overflow-hidden">
        <div class="absolute -top-16 -right-16 w-72 h-72 bg-amber/10 rounded-full blur-3xl"></div>
        <p class="font-mono text-sm text-teal mb-3">&gt;&gt;&gt; seats_remaining = "limited"</p>
        <h2 class="font-display text-3xl sm:text-4xl font-bold text-mist mb-4">
          {{fee}} <span class="text-muted text-xl font-body font-normal">for the full 5 weeks</span>
        </h2>
        <!--<p class="text-muted max-w-xl mx-auto mb-8">
          Placeholder fee - update with your real pricing, discounts for
          siblings, or an installment option if you offer one.
        </p>-->
        <RouterLink
          to="/register"
          class="inline-block rounded-full bg-coral text-ink font-semibold px-8 py-4 hover:bg-amber transition-colors shadow-lg shadow-coral/20"
        >
          Secure your child's spot
        </RouterLink>
      </div>
    </section>
  </div>
</template>
