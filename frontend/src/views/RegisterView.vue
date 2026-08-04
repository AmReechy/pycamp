<script setup>
import { reactive, ref } from 'vue'
import api from '../services/api'

const classOptions = [
  { value: 'JSS1', label: 'JSS 1' },
  { value: 'JSS2', label: 'JSS 2' },
  { value: 'JSS3', label: 'JSS 3' },
  { value: 'SS1', label: 'SS 1' },
  { value: 'SS2', label: 'SS 2' },
  { value: 'SS3', label: 'SS 3' },
  { value: 'OTHER', label: 'Other' },
]

const sessionOptions = [
  {value: 'MORNING', label:'Morning Session, 9AM - 12NOON' },
  {value: 'AFTERNOON', label: 'Afternoon Session, 2PM - 5PM'}
]

const stateOptions = [
  { value: "ABIA", label: "Abia" },
  { value: "ADAMAWA", label: "Adamawa" },
  { value: "AKWA_IBOM", label: "Akwa Ibom" },
  { value: "ANAMBRA", label: "Anambra" },
  { value: "BAUCHI", label: "Bauchi" },
  { value: "BAYELSA", label: "Bayelsa" },
  { value: "BENUE", label: "Benue" },
  { value: "BORNO", label: "Borno" },
  { value: "CROSS_RIVER", label: "Cross River" },
  { value: "DELTA", label: "Delta" },
  { value: "EBONYI", label: "Ebonyi" },
  { value: "EDO", label: "Edo" },
  { value: "EKITI", label: "Ekiti" },
  { value: "ENUGU", label: "Enugu" },
  { value: "FCT", label: "Federal Capital Territory (FCT)" },
  { value: "GOMBE", label: "Gombe" },
  { value: "IMO", label: "Imo" },
  { value: "JIGAWA", label: "Jigawa" },
  { value: "KADUNA", label: "Kaduna" },
  { value: "KANO", label: "Kano" },
  { value: "KATSINA", label: "Katsina" },
  { value: "KEBBI", label: "Kebbi" },
  { value: "KOGI", label: "Kogi" },
  { value: "KWARA", label: "Kwara" },
  { value: "LAGOS", label: "Lagos" },
  { value: "NASARAWA", label: "Nasarawa" },
  { value: "NIGER", label: "Niger" },
  { value: "OGUN", label: "Ogun" },
  { value: "ONDO", label: "Ondo" },
  { value: "OSUN", label: "Osun" },
  { value: "OYO", label: "Oyo" },
  { value: "PLATEAU", label: "Plateau" },
  { value: "RIVERS", label: "Rivers" },
  { value: "SOKOTO", label: "Sokoto" },
  { value: "TARABA", label: "Taraba" },
  { value: "YOBE", label: "Yobe" },
  { value: "ZAMFARA", label: "Zamfara" },
  //{ value: "NOT_A_NIGERIQN", label: "NOT A NIGERIAN" },
]

const form = reactive({
  first_name: '',
  last_name: '',
  age: '',
  gender: '',
  current_class: '',
  preferred_session: '',
  state_of_origin: '',
  parent_phone_number: '',
  student_email: '',
})

const errors = reactive({})
const isSubmitting = ref(false)
const submitStatus = ref(null) // null | 'success' | 'error'
const generalError = ref('')

function clearErrors() {
  Object.keys(errors).forEach((key) => delete errors[key])
  generalError.value = ''
}

function validate() {
  clearErrors()
  if (!form.first_name.trim()) errors.first_name = 'First name is required.'
  if (!form.last_name.trim()) errors.last_name = 'Last name is required.'
  if (!form.age || Number(form.age) < 10 || Number(form.age) > 18) {
    errors.age = 'Enter an age between 10 and 18.'
  }
  if (!form.gender) errors.gender = 'Please select a gender.'
  if (!form.preferred_session) errors.preferred_session = 'Please select your preferred session.'
  if (!form.state_of_origin) errors.state_of_origin = 'Please select your state of origin.'
  if (!form.current_class) errors.current_class = 'Please select your current class.'
  if (!/^\+?[0-9]{10,14}$/.test(form.parent_phone_number.trim())) {
    errors.parent_phone_number = 'Enter a valid phone number, e.g. 08012345678.'
  }
  if (form.student_email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.student_email.trim())) {
    errors.student_email = 'Enter a valid email address.'
  }
  return Object.keys(errors).length === 0
}

async function handleSubmit() {
  submitStatus.value = null
  if (!validate()) return

  isSubmitting.value = true
  try {
    await api.post('register/', {
      ...form,
      age: Number(form.age),
      student_email: form.student_email.trim() || null,
    })
    submitStatus.value = 'success'
    setTimeout(() => {
    // 1. Select your target element

    const element = document.getElementById("submit-success-show");

    // 2. Scroll to it smoothly
    element.scrollIntoView({ behavior: "smooth", block: "start" });
    },1500
    )

  } catch (err) {
    submitStatus.value = 'error'
    const data = err?.response?.data
    if (data && typeof data === 'object') {
      Object.entries(data).forEach(([key, value]) => {
        errors[key] = Array.isArray(value) ? value[0] : String(value)
      })
    } else {
      generalError.value = 'Something went wrong. Please check your connection and try again.'
    }
  } finally {
    isSubmitting.value = false
  }
}

function resetForm() {
  Object.assign(form, {
    first_name: '',
    last_name: '',
    age: '',
    gender: '',
    current_class: '',
    preferred_session: '',
    state_of_origin: '',
    parent_phone_number: '',
    student_email: '',
  })
  submitStatus.value = null
  clearErrors()
}
</script>

<template>
  <section class="max-w-2xl mx-auto px-5 sm:px-8 py-16 sm:py-20">
    <p class="font-mono text-sm text-amber mb-3">&gt;&gt;&gt; register(student)</p>
    <h1 class="font-display text-3xl sm:text-4xl font-bold text-mist mb-3">Reserve a spot</h1>
    <p class="text-muted mb-10 max-w-lg" id="submit-success-show">
      Kindly fill the form below and we'll reach out to the parent/guardian phone number with
      payment details and the class link before the first session. Ensure you provide correct information.
    </p>

    <!-- SUCCESS STATE -->
    <div v-if="submitStatus === 'success'" class="rounded-2xl bg-surface border border-teal/30 p-8 text-center" id="submit-successful">
      <div class="mx-auto mb-4 flex h-14 w-14 items-center justify-center rounded-full bg-teal/15 text-teal">
        <svg xmlns="http://www.w3.org/2000/svg" class="w-7 h-7" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7" />
        </svg>
      </div>
      <h2 class="font-display text-xl font-semibold text-mist mb-2">You're on the list! 🎉</h2>
      <p class="text-muted mb-6">
        Thanks for registering. We'll contact the parent/guardian phone number
        you provided with payment details and the Google Meet link before
        classes begin.
      </p>
      <div class="flex flex-wrap justify-center gap-3">
        <a
          href="https://wa.me/2348140968190"
          target="_blank"
          rel="noopener"
          class="rounded-full bg-teal text-ink font-semibold px-6 py-3 hover:bg-amber transition-colors"
        >
          Message us on WhatsApp
        </a>
        <button
          type="button"
          class="rounded-full border border-white/15 text-mist font-semibold px-6 py-3 hover:border-teal hover:text-teal transition-colors"
          @click="resetForm"
        >
          Register another student
        </button>
      </div>
    </div>

    <!-- FORM -->
    <form v-else @submit.prevent="handleSubmit" class="space-y-6" novalidate>
      <div class="grid sm:grid-cols-2 gap-6">
        <div>
          <label class="block text-sm font-medium text-mist mb-2" for="first_name">First name</label>
          <input
            id="first_name"
            v-model="form.first_name"
            type="text"
            placeholder="Chidinma"
            class="w-full rounded-lg bg-surface border border-white/10 px-4 py-3 text-mist placeholder:text-muted/60 focus:outline-none focus:ring-2 focus:ring-teal"
          />
          <p v-if="errors.first_name" class="mt-1.5 text-sm text-coral">{{ errors.first_name }}</p>
        </div>

        <div>
          <label class="block text-sm font-medium text-mist mb-2" for="last_name">Last name</label>
          <input
            id="last_name"
            v-model="form.last_name"
            type="text"
            placeholder="Okafor"
            class="w-full rounded-lg bg-surface border border-white/10 px-4 py-3 text-mist placeholder:text-muted/60 focus:outline-none focus:ring-2 focus:ring-teal"
          />
          <p v-if="errors.last_name" class="mt-1.5 text-sm text-coral">{{ errors.last_name }}</p>
        </div>
      </div>

      <div class="grid sm:grid-cols-2 gap-6">
        <div>
          <label class="block text-sm font-medium text-mist mb-2" for="age">Age</label>
          <input
            id="age"
            v-model="form.age"
            type="number"
            min="10"
            max="18"
            placeholder="12"
            class="w-full rounded-lg bg-surface border border-white/10 px-4 py-3 text-mist placeholder:text-muted/60 focus:outline-none focus:ring-2 focus:ring-teal"
          />
          <p v-if="errors.age" class="mt-1.5 text-sm text-coral">{{ errors.age }}</p>
        </div>

        <div>
          <label class="block text-sm font-medium text-mist mb-2" for="gender">Gender</label>
          <select
            id="gender"
            v-model="form.gender"
            class="w-full rounded-lg bg-surface border border-white/10 px-4 py-3 text-mist focus:outline-none focus:ring-2 focus:ring-teal"
          >
            <option value="" disabled>Select gender</option>
            <option value="M">Male</option>
            <option value="F">Female</option>
          </select>
          <p v-if="errors.gender" class="mt-1.5 text-sm text-coral">{{ errors.gender }}</p>
        </div>
      </div>

      <div>
        <label class="block text-sm font-medium text-mist mb-2" for="current_class">Current class</label>
        <select
          id="current_class"
          v-model="form.current_class"
          class="w-full rounded-lg bg-surface border border-white/10 px-4 py-3 text-mist focus:outline-none focus:ring-2 focus:ring-teal"
        >
          <option value="" disabled>Select current class</option>
          <option v-for="opt in classOptions" :key="opt.value" :value="opt.value">{{ opt.label }}</option>
        </select>
        <p v-if="errors.current_class" class="mt-1.5 text-sm text-coral">{{ errors.current_class }}</p>
      </div>

      <div>
        <label class="block text-sm font-medium text-mist mb-2" for="current_class">Preferred Training Session</label>
        <select
          id="preferred_session"
          v-model="form.preferred_session"
          class="w-full rounded-lg bg-surface border border-white/10 px-4 py-3 text-mist focus:outline-none focus:ring-2 focus:ring-teal"
        >
          <option value="" disabled>Select preferred session</option>
          <option v-for="opt in sessionOptions" :key="opt.value" :value="opt.value">{{ opt.label }}</option>
        </select>
        <p v-if="errors.preferred_session" class="mt-1.5 text-sm text-coral">{{ errors.preferred_session }}</p>
      </div>

      <div>
        <label class="block text-sm font-medium text-mist mb-2" for="current_class">State of Origin</label>
        <select
          id="state_of_origin"
          v-model="form.state_of_origin"
          class="w-full rounded-lg bg-surface border border-white/10 px-4 py-3 text-mist focus:outline-none focus:ring-2 focus:ring-teal"
        >
          <option value="" disabled>Select state of origin</option>
          <option v-for="opt in stateOptions" :key="opt.value" :value="opt.value">{{ opt.label }}</option>
        </select>
        <p v-if="errors.state_of_origin" class="mt-1.5 text-sm text-coral">{{ errors.state_of_origin }}</p>
      </div>

      <div>
        <label class="block text-sm font-medium text-mist mb-2" for="parent_phone_number">
          Parent / guardian phone number
        </label>
        <input
          id="parent_phone_number"
          v-model="form.parent_phone_number"
          type="tel"
          placeholder="08012345678"
          class="w-full rounded-lg bg-surface border border-white/10 px-4 py-3 text-mist placeholder:text-muted/60 focus:outline-none focus:ring-2 focus:ring-teal"
        />
        <p class="mt-1.5 text-xs text-muted">We'll use this to share payment details and the class link.</p>
        <p v-if="errors.parent_phone_number" class="mt-1.5 text-sm text-coral">{{ errors.parent_phone_number }}</p>
      </div>

      <div>
        <label class="block text-sm font-medium text-mist mb-2" for="student_email">
          Student's email <span class="text-muted font-normal">(optional)</span>
        </label>
        <input
          id="student_email"
          v-model="form.student_email"
          type="email"
          placeholder="student@example.com"
          class="w-full rounded-lg bg-surface border border-white/10 px-4 py-3 text-mist placeholder:text-muted/60 focus:outline-none focus:ring-2 focus:ring-teal"
        />
        <p v-if="errors.student_email" class="mt-1.5 text-sm text-coral">{{ errors.student_email }}</p>
      </div>

      <p v-if="generalError" class="text-sm text-coral">{{ generalError }}</p>

      <button
        type="submit"
        :disabled="isSubmitting"
        class="w-full sm:w-auto rounded-full bg-teal text-ink font-semibold px-8 py-3.5 hover:bg-amber transition-colors disabled:opacity-60 disabled:cursor-not-allowed"
      >
        {{ isSubmitting ? 'Submitting…' : 'Submit registration' }}
      </button>
    </form>
  </section>
</template>
