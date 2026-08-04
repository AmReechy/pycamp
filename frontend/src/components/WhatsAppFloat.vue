<script setup>
//const number = import.meta.env.VITE_WHATSAPP_NUMBER || '2348140968190'
const number = '2348140968190'
const message = encodeURIComponent(
  "Hi! I'd like to know more about the summer holiday Python Programming Training program."
)
const link = `https://wa.me/${number}?text=${message}`
</script>

<template>
  <a
    :href="link"
    target="_blank"
    rel="noopener"
    aria-label="Chat with us on WhatsApp"
    class="fixed bottom-6 right-6 z-50 flex items-center justify-center w-14 h-14 rounded-full bg-[#25D366] text-white shadow-xl shadow-black/30 hover:scale-110 transition-transform animate-pulseSoft"
  >
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" class="w-7 h-7" fill="currentColor">
      <path
        d="M16.004 3C9.377 3 3.997 8.38 3.997 15.007c0 2.386.665 4.688 1.928 6.706L3 29l7.472-2.878a12.94 12.94 0 0 0 5.532 1.24h.005c6.627 0 12.007-5.38 12.007-12.007C28.016 8.38 22.636 3 16.004 3zm0 21.87h-.004a10.85 10.85 0 0 1-5.53-1.514l-.397-.235-4.433 1.707 1.463-4.32-.258-.444a10.83 10.83 0 0 1-1.665-5.79C5.18 9.47 9.98 4.67 16.004 4.67c2.9 0 5.626 1.13 7.677 3.183a10.775 10.775 0 0 1 3.176 7.657c0 6.025-4.802 10.825-10.853 10.825zm5.94-8.104c-.325-.163-1.923-.95-2.222-1.058-.298-.109-.516-.163-.733.163-.217.326-.84 1.058-1.03 1.276-.19.217-.38.245-.705.082-.325-.163-1.373-.506-2.615-1.612-.967-.862-1.62-1.927-1.81-2.253-.19-.326-.02-.502.143-.664.146-.146.325-.38.488-.57.163-.19.217-.326.325-.543.109-.217.054-.407-.027-.57-.082-.163-.733-1.767-1.005-2.419-.264-.634-.533-.548-.733-.558l-.624-.011c-.217 0-.57.082-.868.408-.298.326-1.138 1.112-1.138 2.713 0 1.6 1.165 3.147 1.328 3.364.163.217 2.293 3.5 5.556 4.909.776.335 1.382.535 1.854.685.779.248 1.489.213 2.05.129.625-.093 1.923-.786 2.194-1.545.271-.76.271-1.41.19-1.545-.082-.136-.298-.217-.624-.38z"
      />
    </svg>
  </a>
</template>
