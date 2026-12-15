<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const message = ref('Sedang menghubungkan ke backend...')
const error = ref('')
const berita = ref([])
const loadingBerita = ref(false)
const statusBerita = ref('')

onMounted(async () => {
  // Menguji koneksi backend
  try {
    const response = await api.get('')
    message.value = response.data.message
  } catch (err) {
    message.value = ''
    error.value = 'Gagal menghubungkan ke backend.'
    console.error(err)
  }
})

// Menguji akses API Admin Berita
const ujiAdminBerita = async () => {
  loadingBerita.value = true
  statusBerita.value = ''
  error.value = ''
  berita.value = []

  try {
    const response = await api.get('admin/berita/')

    berita.value = response.data
    statusBerita.value = 'Berhasil! API Admin Berita dapat diakses.'
  } catch (err) {
    console.error(err)

    if (err.response?.status === 401) {
      error.value = '401: Token tidak valid atau belum dikirim.'
    } else if (err.response?.status === 403) {
      error.value = '403: Akun tidak memiliki izin mengakses berita.'
    } else {
      error.value = 'Gagal mengakses API Admin Berita.'
    }
  } finally {
    loadingBerita.value = false
  }
}
</script>

<template>
  <main>
    <h1>Uji Koneksi Backend</h1>

    <p v-if="message">{{ message }}</p>
    <p v-if="error">{{ error }}</p>

    <hr />

    <h2>Uji Hak Akses Admin Berita</h2>

    <button
      @click="ujiAdminBerita"
      :disabled="loadingBerita"
    >
      {{ loadingBerita ? 'Sedang Menguji...' : 'Uji API Admin Berita' }}
    </button>

    <p v-if="statusBerita">{{ statusBerita }}</p>
    <p v-if="error">{{ error }}</p>

    <div v-if="berita.length">
      <h3>Daftar Berita</h3>

      <ul>
        <li v-for="item in berita" :key="item.id">
          {{ item.judul }} — {{ item.status }}
        </li>
      </ul>
    </div>

    <p v-else-if="statusBerita">
      Belum ada data berita.
    </p>
  </main>
</template>