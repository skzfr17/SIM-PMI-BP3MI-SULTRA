<script setup>
const pesan = 'Halo, saya ingin bertanya mengenai layanan dan informasi Pekerja Migran Indonesia di BP3MI Sulawesi Tenggara.'

const whatsappLink = `https://wa.me/6285394551800?text=${encodeURIComponent(pesan)}`
</script>


<template>
  <a
    :href="whatsappLink"
    class="whatsapp-floating"
    target="_blank"
    rel="noopener noreferrer"
    aria-label="Hubungi kami melalui WhatsApp"
  >
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 32 32"
      width="25"
      height="25"
      fill="currentColor"
      aria-hidden="true"
    >
      <path
        d="M16 .5A15.5 15.5 0 0 0 2.7 24L.5 31.5l7.7-2A15.5 15.5 0 1 0 16 .5Zm0 28.3a12.7 12.7 0 0 1-6.5-1.8l-.5-.3-4.6 1.2 1.2-4.5-.3-.5A12.8 12.8 0 1 1 16 28.8Zm7-9.6c-.4-.2-2.2-1.1-2.5-1.2-.3-.1-.6-.2-.8.2-.2.4-.9 1.2-1.1 1.4-.2.2-.4.3-.8.1-.4-.2-1.6-.6-3-1.9-1.1-1-1.9-2.2-2.1-2.6-.2-.4 0-.6.2-.8l.6-.7c.2-.2.3-.4.4-.7.1-.2 0-.5 0-.7l-1.1-2.7c-.3-.7-.6-.6-.8-.6h-.7c-.2 0-.7.1-1 .5-.3.4-1.3 1.3-1.3 3.1s1.3 3.5 1.5 3.7c.2.2 2.6 4 6.4 5.6 2.4 1 3.3 1.1 4.5.9.7-.1 2.2-.9 2.5-1.8.3-.9.3-1.6.2-1.8-.1-.1-.3-.2-.7-.4Z"
      />
    </svg>

    <span>Butuh Bantuan?</span>
  </a>
</template>


<style scoped>
.whatsapp-floating {
  position: fixed;
  right: 24px;
  bottom: 24px;
  z-index: 9999;
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 20px;
  background: #25d366;
  color: #fff;
  border-radius: 50px;
  text-decoration: none;
  font-size: 14px;
  font-weight: 600;
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.18);
  transition: all 0.2s ease;
}

.whatsapp-floating i {
  font-size: 23px;
}

.whatsapp-floating:hover {
  background: #1ebe5d;
  transform: translateY(-3px);
}

@media (max-width: 576px) {
  .whatsapp-floating {
    right: 16px;
    bottom: 18px;
    padding: 13px;
  }

  .whatsapp-floating span {
    display: none;
  }
}
</style>