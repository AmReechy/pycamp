<script setup>
import { ref } from 'vue'

const modules = [
  {
    title: 'Getting Started',
    blurb: 'Setting up your tools and writing your very first lines of Python.',
    topics: [
      'What is programming, and why Python?',
      'Installing Python, Jupyter Notebook & VS Code',
      'The terminal / command line basics',
      'Intro to Git & GitHub - your first repository',
      'Writing and running your first script',
      'Variables, data types, and print()',
    ],
  },
  {
    title: 'Core Python Fundamentals',
    blurb: 'The building blocks every Python program is made of.',
    topics: [
      'Numbers, strings, booleans & type conversion',
      'Arithmetic, comparison & logical operators',
      'Getting input from users with input()',
      'Conditional statements: if / elif / else',
      'Loops: for, while, break & continue',
      'String formatting with f-strings',
    ],
  },
  {
    title: 'Data Structures',
    blurb: 'Organizing information the way real programs do.',
    topics: [
      'Lists & common list methods',
      'Tuples',
      'Dictionaries (key-value data)',
      'Sets',
      'Nested data structures',
      'List comprehensions',
    ],
  },
  {
    title: 'Functions & Modular Code',
    blurb: 'Writing reusable, well-organized code instead of one long script.',
    topics: [
      'Defining functions, parameters & return values',
      'Default & keyword arguments, *args and **kwargs',
      'Variable scope: local vs global',
      'Lambda functions',
      'Importing modules & the Python standard library',
      'Splitting a project across multiple files',
    ],
  },
  {
    title: 'Object-Oriented Programming',
    blurb: 'Modeling real-world things as classes and objects.',
    topics: [
      'Classes, objects & the __init__ method',
      'Attributes and methods',
      'Inheritance & polymorphism',
      'Encapsulation basics',
      'Mini project: a simple student-record or bank-account system',
    ],
  },
  {
    title: 'Files, Errors & Real-World Data',
    blurb: 'Making programs that survive contact with messy, real data.',
    topics: [
      'Reading & writing files (.txt, .csv, .json)',
      'Exception handling: try / except / finally',
      'Working with dates and time',
      'Intro to pip & installing third-party packages',
      'Virtual environments',
    ],
  },
  {
    title: 'Desktop Apps with Tkinter',
    blurb: 'Giving programs a real, clickable interface.',
    topics: [
      'Introduction to GUI programming',
      'Windows, labels, buttons & entry fields',
      'Layout with pack() and grid()',
      'Handling button clicks and events',
      'Mini project: a calculator or to-do list app',
    ],
  },
  {
    title: 'Games with Pygame',
    blurb: "Every student's favorite week - building a playable game.",
    topics: [
      'Pygame setup & the game loop',
      'Drawing shapes, images & managing the screen',
      'Keyboard and mouse input, movement',
      'Collision detection & simple game logic',
      'Mini project: a small arcade game (e.g. catch-the-falling-object)',
    ],
  },
  {
    title: 'Intro to Data with Pandas',
    blurb: 'A first taste of data analysis - a huge real-world use of Python.',
    topics: [
      'What is data analysis, and why Pandas?',
      'Series & DataFrames',
      'Reading CSV / Excel data',
      'Filtering, sorting & basic statistics',
      'Simple charts with matplotlib',
      'Mini project: analyzing a small real dataset (e.g. school scores)',
    ],
  },
  {
    title: 'Web Foundations: HTML, CSS & JavaScript',
    blurb: 'The languages that power every website, in preparation for Flask.',
    topics: [
      'HTML structure & common tags',
      'Styling with CSS: selectors, box model & layout',
      'JavaScript basics: variables, functions & the DOM',
      'How the web works: client, server & browser',
    ],
  },
  {
    title: 'Web Apps with Flask',
    blurb: 'Turning Python code into something that lives on the internet.',
    topics: [
      'Introduction to Flask & why it is used',
      'Routes and views',
      'Templates with Jinja2 - connecting HTML to Python',
      'Handling forms & user input',
      'Mini project: a simple personal website or guestbook app',
    ],
  },
  {
    title: 'Capstone Project & Wrap-Up',
    blurb: 'Bringing every skill together into one project you can show off.',
    topics: [
      'Choosing and planning a final project',
      'Combining skills - OOP, files, and Tkinter, Pygame or Flask',
      'Debugging & code review best practices',
      'Presenting your project to the class',
      'Where to go next - a learning roadmap after the camp',
    ],
  },
]

const openIndexes = ref(new Set([0]))

function toggle(idx) {
  if (openIndexes.value.has(idx)) {
    openIndexes.value.delete(idx)
  } else {
    openIndexes.value.add(idx)
  }
  // force reactivity for Set mutation
  openIndexes.value = new Set(openIndexes.value)
}
</script>

<template>
  <section class="max-w-4xl mx-auto px-5 sm:px-8 py-16 sm:py-20">
    <p class="font-mono text-sm text-amber mb-3"># curriculum.py</p>
    <h1 class="font-display text-3xl sm:text-4xl font-bold text-mist mb-4">The full curriculum</h1>
    <p class="text-muted max-w-2xl mb-4">
      Twelve modules, taught in order over 5 weeks - roughly two and a half modules a
      week, with time for practice and Q&amp;A. Along the way, students are
      introduced to <span class="text-mist">Tkinter</span>, <span class="text-mist">Pygame</span>,
      <span class="text-mist">Pandas</span> and <span class="text-mist">Flask</span>, plus
      <span class="text-mist">Git</span>, <span class="text-mist">HTML</span>,
      <span class="text-mist">CSS</span>, <span class="text-mist">Databse (SQL)</span> and <span class="text-mist">JavaScript</span>.
    </p>
    <!-- <p class="text-xs text-muted mb-10">
      Placeholder pacing - adjust module-to-week mapping to fit your actual schedule.
    </p> -->

    <div class="space-y-4">
      <div
        v-for="(mod, idx) in modules"
        :key="mod.title"
        class="rounded-xl bg-surface border border-white/5 overflow-hidden"
      >
        <button
          type="button"
          class="w-full flex items-start gap-4 text-left px-5 sm:px-6 py-5 hover:bg-white/[0.02] transition-colors"
          @click="toggle(idx)"
        >
          <span class="font-mono text-teal text-sm mt-0.5 shrink-0">
            {{ String(idx + 1).padStart(2, '0') }}
          </span>
          <span class="flex-1">
            <span class="block font-display font-semibold text-mist">{{ mod.title }}</span>
            <span class="block text-sm text-muted mt-1">{{ mod.blurb }}</span>
          </span>
          <svg
            xmlns="http://www.w3.org/2000/svg"
            class="w-5 h-5 text-muted shrink-0 mt-1 transition-transform"
            :class="{ 'rotate-180': openIndexes.has(idx) }"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
            stroke-width="2"
          >
            <path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7" />
          </svg>
        </button>

        <div v-if="openIndexes.has(idx)" class="px-5 sm:px-6 pb-6">
          <ul class="space-y-2.5 pl-9">
            <li
              v-for="topic in mod.topics"
              :key="topic"
              class="text-sm text-muted flex items-start gap-2.5"
            >
              <span class="mt-1.5 w-1.5 h-1.5 rounded-full bg-teal shrink-0"></span>
              <span>{{ topic }}</span>
            </li>
          </ul>
        </div>
      </div>
    </div>
  </section>
</template>
