
<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const loading = ref(false)
const errorMessage = ref('')
const daftarBagian = ref([])

const bagianTerbuka = ref(null)

const toggleBagian = (id) => {
  bagianTerbuka.value =
    bagianTerbuka.value === id ? null : id
}



const formatDeskripsi = (teks) => {
  if (!teks) return []

  return teks
    .split('\n')
    .map(baris => baris.trim())
    .filter(baris => baris !== '')
    .map(baris => {
      const nomor = baris.match(/^(\d+)\.\s+(.*)/)
      const bullet = baris.match(/^[-•]\s+(.*)/)

      if (nomor) {
        return {
          tipe: 'nomor',
          nomor: nomor[1],
          isi: nomor[2]
        }
      }

      if (bullet) {
        return {
          tipe: 'bullet',
          isi: bullet[1]
        }
      }

      return {
        tipe: 'paragraf',
        isi: baris
      }
    })
}


const ambilDataTataCara = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('tata-cara-pmi/')
    daftarBagian.value = response.data

  } catch (error) {
    console.error('Gagal mengambil data Tata Cara PMI:', error)
    errorMessage.value =
      'Informasi Tata Cara PMI belum dapat dimuat. Silakan coba kembali.'

  } finally {
    loading.value = false
  }
}

onMounted(() => {
  ambilDataTataCara()
})
</script>


<template>
  <main class="tata-cara-public">

    <!-- Header Halaman -->
    <section class="page-intro">
      <div class="intro-content">
        <span class="intro-label">INFORMASI PMI</span>

        <h1>
          Tata Cara Menjadi
          <span>Pekerja Migran Indonesia</span>
        </h1>

        <p>
          Pelajari tahapan dan informasi yang perlu diketahui
          sebelum bekerja ke luar negeri melalui jalur resmi.
        </p>
      </div>
    </section>

    <!-- Konten Tata Cara -->
    <section class="panduan-section">

      <div class="section-heading">
        <h2>Panduan Menjadi PMI</h2>
        <p>
          Ikuti setiap bagian panduan berikut untuk memahami
          proses menjadi Pekerja Migran Indonesia.
        </p>
      </div>

      <!-- Loading -->
      <div v-if="loading" class="loading">
        <div class="loader"></div>
        <p>Memuat informasi tata cara...</p>
      </div>

      <!-- Pesan Error -->
      <div v-else-if="errorMessage" class="empty-state">
        <h3>Informasi Belum Tersedia</h3>
        <p>{{ errorMessage }}</p>

        <button @click="ambilDataTataCara">
          Coba Lagi
        </button>
      </div>

      <!-- Data Kosong -->
      <div
        v-else-if="daftarBagian.length === 0"
        class="empty-state"
      >
        <h3>Informasi Sedang Disiapkan</h3>
        <p>
          Panduan tata cara menjadi Pekerja Migran Indonesia
          belum tersedia.
        </p>
      </div>

      <!-- Daftar Bagian -->

<div v-else class="panduan-list">

  <article
    v-for="(bagian, index) in daftarBagian"
    :key="bagian.id"
    class="panduan-card"
    :class="{ 'panduan-card-aktif': bagianTerbuka === bagian.id }"
  >

    <!-- Tombol Buka/Tutup Bagian -->
    <button
      type="button"
      class="panduan-toggle"
      @click="toggleBagian(bagian.id)"
      :aria-expanded="bagianTerbuka === bagian.id"
    >
      <div class="panduan-header">
        <div class="nomor-bagian">
          {{ index + 1 }}
        </div>

        <div class="panduan-info">
          <h3>{{ bagian.judul }}</h3>

          <p v-if="bagian.deskripsi">
            {{ bagian.deskripsi }}
          </p>
        </div>
      </div>

      <span class="icon-toggle">
        {{ bagianTerbuka === bagian.id ? '−' : '+' }}
      </span>
    </button>

    <!-- Isi Tata Cara -->
    <div
      v-if="bagianTerbuka === bagian.id"
      class="isi-list"
    >

      <template v-if="bagian.daftar_isi?.length">

        <div
          v-for="(isi, isiIndex) in bagian.daftar_isi"
          :key="isi.id"
          class="isi-item"
        >
          <div class="nomor-isi">
            {{ isiIndex + 1 }}
          </div>

          <div class="isi-info">
            <h4>{{ isi.judul }}</h4>


<div v-if="isi.deskripsi" class="deskripsi-content">
  <div
    v-for="(baris, barisIndex) in formatDeskripsi(isi.deskripsi)"
    :key="barisIndex"
    class="deskripsi-baris"
  >
    <p
      v-if="baris.tipe === 'paragraf'"
      class="deskripsi-paragraf"
    >
      {{ baris.isi }}
    </p>

    <div
      v-else-if="baris.tipe === 'nomor'"
      class="deskripsi-list-item"
    >
      <span class="deskripsi-nomor">{{ baris.nomor }}.</span>
      <span>{{ baris.isi }}</span>
    </div>

    <div
      v-else-if="baris.tipe === 'bullet'"
      class="deskripsi-list-item"
    >
      <span class="deskripsi-bullet">•</span>
      <span>{{ baris.isi }}</span>
    </div>
  </div>
</div>

            
          </div>
        </div>

      </template>

      <p v-else class="isi-kosong">
        Belum ada informasi pada bagian ini.
      </p>

    </div>

  </article>

</div>


    </section>

  </main>
</template>

<style scoped>
.tata-cara-public {
  min-height: 100vh;
  background: #f5f7fa;
  color: #263445;
  font-family: Arial, sans-serif;
}

/* Header Halaman */
.page-intro {
  padding: 65px 25px;
  background: #17365d;
  color: white;
}

.intro-content {
  max-width: 1100px;
  margin: 0 auto;
}

.intro-label {
  display: inline-block;
  margin-bottom: 15px;
  color: #e9d9b8;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 1.5px;
}

.intro-content h1 {
  max-width: 750px;
  margin: 0 0 15px;
  font-size: 34px;
  line-height: 1.35;
}

.intro-content h1 span {
  color: #e9d9b8;
}

.intro-content p {
  max-width: 650px;
  margin: 0;
  color: #dbe4ef;
  font-size: 15px;
  line-height: 1.8;
}

/* Bagian Panduan */
.panduan-section {
  max-width: 1100px;
  margin: 0 auto;
  padding: 45px 25px 65px;
}

.section-heading {
  margin-bottom: 25px;
}

.section-heading h2 {
  margin: 0 0 8px;
  color: #17365d;
  font-size: 22px;
}

.section-heading p {
  margin: 0;
  color: #64748b;
  font-size: 14px;
  line-height: 1.7;
}

/* Daftar Panduan */
.panduan-list {
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.panduan-card {
  padding: 24px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 9px;
  box-shadow: 0 2px 7px rgba(23, 54, 93, 0.03);
}

.panduan-header {
  display: flex;
  align-items: flex-start;
  gap: 17px;
}

.nomor-bagian {
  display: flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 42px;
  width: 42px;
  height: 42px;
  background: #f2e8d5;
  color: #17365d;
  border: 1px solid #e7dbc3;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 700;
}

.panduan-info {
  flex: 1;
  min-width: 0;
}

.panduan-info h3 {
  margin: 3px 0 8px;
  color: #17365d;
  font-size: 17px;
}

.panduan-info p {
  margin: 0;
  color: #64748b;
  font-size: 14px;
  line-height: 1.8;
}

/* Isi Tata Cara */
.isi-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin: 22px 0 0 21px;
  padding-left: 30px;
  border-left: 2px solid #e2e8f0;
}

.isi-item {
  display: flex;
  align-items: flex-start;
  gap: 13px;
}

.nomor-isi {
  display: flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 27px;
  width: 27px;
  height: 27px;
  background: #f2e8d5;
  color: #17365d;
  border: 1px solid #e7dbc3;
  border-radius: 50%;
  font-size: 12px;
  font-weight: 700;
}

.isi-info {
  flex: 1;
  min-width: 0;
}

.isi-info h4 {
  margin: 3px 0 6px;
  color: #334155;
  font-size: 14px;
}

.isi-info p {
  margin: 0;
  color: #64748b;
  font-size: 13px;
  line-height: 1.8;
}

/* Loading */
.loading {
  padding: 40px;
  text-align: center;
  color: #64748b;
  font-size: 14px;
}

.loader {
  width: 28px;
  height: 28px;
  margin: 0 auto 12px;
  border: 3px solid #e2e8f0;
  border-top-color: #17365d;
  border-radius: 50%;
  animation: putar 0.8s linear infinite;
}

@keyframes putar {
  to {
    transform: rotate(360deg);
  }
}

/* Data Kosong */
.empty-state {
  padding: 45px 25px;
  background: white;
  border: 1px dashed #cbd5e1;
  border-radius: 9px;
  text-align: center;
}

.empty-state h3 {
  margin: 0 0 10px;
  color: #17365d;
  font-size: 17px;
}

.empty-state p {
  margin: 0;
  color: #64748b;
  font-size: 14px;
  line-height: 1.7;
}

.empty-state button {
  margin-top: 18px;
  padding: 9px 16px;
  background: #17365d;
  color: white;
  border: none;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
}

/* Responsif */
@media (max-width: 600px) {
  .page-intro {
    padding: 45px 20px;
  }

  .intro-content h1 {
    font-size: 26px;
  }

  .intro-content p {
    font-size: 14px;
  }

  .panduan-section {
    padding: 30px 18px 45px;
  }

  .section-heading h2 {
    font-size: 19px;
  }

  .panduan-card {
    padding: 18px;
  }

  .panduan-info h3 {
    font-size: 15px;
  }

  .isi-list {
    margin-left: 10px;
    padding-left: 18px;
  }
}

/* Accordion Tata Cara */
.panduan-toggle {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  width: 100%;
  padding: 0;
  background: transparent;
  border: none;
  text-align: left;
  cursor: pointer;
}

.panduan-toggle .panduan-header {
  flex: 1;
  min-width: 0;
}

.icon-toggle {
  display: flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 30px;
  width: 30px;
  height: 30px;
  background: #f2e8d5;
  color: #17365d;
  border-radius: 50%;
  font-size: 21px;
  font-weight: 600;
}

.panduan-card-aktif {
  border-color: #d6c5a5;
}

.isi-kosong {
  margin: 20px 0 0 21px;
  color: #64748b;
  font-size: 13px;
  font-style: italic;
}

.panduan-toggle:focus-visible {
  outline: 2px solid #17365d;
  outline-offset: 5px;
}



/* Format Deskripsi */
.deskripsi-content {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-top: 4px;
}

.deskripsi-baris {
  width: 100%;
}

.deskripsi-paragraf {
  margin: 0;
  color: #64748b;
  font-size: 13px;
  line-height: 1.8;
}

.deskripsi-list-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  color: #64748b;
  font-size: 13px;
  line-height: 1.8;
}

.deskripsi-nomor {
  flex: 0 0 22px;
  color: #17365d;
  font-weight: 700;
}

.deskripsi-bullet {
  flex: 0 0 22px;
  color: #17365d;
  font-weight: 700;
  text-align: center;
}


</style>

