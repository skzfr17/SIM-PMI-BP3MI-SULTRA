<script setup>
import { ref, watch } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import api from '../services/api.js'

const route = useRoute()

const news = ref(null)
const loading = ref(false)
const errorMessage = ref('')

// Mengambil detail berita berdasarkan slug
const fetchNews = async () => {
  loading.value = true
  news.value = null
  errorMessage.value = ''

  try {
    const response = await api.get(`berita/${route.params.id}/`)
    news.value = response.data
  } catch (error) {
    console.error('Gagal mengambil detail berita:', error)
    errorMessage.value = 'Berita tidak ditemukan atau gagal dimuat.'
  } finally {
    loading.value = false
  }
}

// Mengambil data saat halaman dibuka atau slug berubah
watch(
  () => route.params.id,
  () => fetchNews(),
  { immediate: true }
)

const formatDate = (date) => {
  if (!date) return '-'

  return new Date(date).toLocaleDateString('id-ID', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
  })
}
</script>



<template>
  <main class="news-detail-page">
    <div class="container">
      <RouterLink to="/berita" class="back-link">
        Kembali ke Berita
      </RouterLink>

      <div v-if="loading" class="not-found">
        <p>Sedang memuat detail berita...</p>
      </div>

      <div v-else-if="errorMessage" class="not-found">
        <h2>Berita Tidak Ditemukan</h2>
        <p>{{ errorMessage }}</p>
      </div>

      <article v-else-if="news" class="news-detail">
        <span class="news-category">
          {{ news.kategori }}
        </span>

        <h1>{{ news.judul }}</h1>

        <div class="news-meta">
          <span>{{ formatDate(news.tanggal_publikasi) }}</span>
          <span>{{ news.sumber || 'BP3MI Sulawesi Tenggara' }}</span>
        </div>

        <img
          v-if="news.gambar"
          :src="news.gambar"
          :alt="news.judul"
          class="news-detail-image"
        />

        <p class="news-description">
          {{ news.ringkasan }}
        </p>

        <div class="news-content">
          {{ news.isi }}
        </div>
      </article>
    </div>
  </main>
</template>


<style scoped>
.news-detail-page {
  background: #f7f9fc;
  min-height: 80vh;
  padding: 45px 0 80px;
}

.container {
  width: 90%;
  max-width: 900px;
  margin: 0 auto;
}
.back-link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 11px 18px;
  background: #142d4e;
  color: #ffffff;
  border: 1px solid #142d4e;
  border-radius: 6px;
  text-decoration: none;
  font-size: 13px;
  font-weight: 600;
  margin-bottom: 25px;
  transition: all 0.25s ease;
}

.back-link:hover {
  background: #d8b45a;
  border-color: #d8b45a;
  color: #142d4e;
}

.news-detail {
  background: #ffffff;
  padding: 40px;
  border: 1px solid #e8edf2;
  border-radius: 12px;
  box-shadow: 0 5px 20px rgba(20, 45, 78, 0.05);
}

.news-category {
  display: inline-block;
  width: fit-content;
  background: #f5edda;
  color: #142d4e;
  padding: 6px 11px;
  border-radius: 5px;
  font-size: 11px;
  font-weight: 700;
}

.news-detail h1 {
  color: #142d4e;
  font-size: 30px;
  font-weight: 700;
  line-height: 1.4;
  margin: 20px 0;
}

.news-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 10px 20px;
  color: #718096;
  font-size: 12px;
  margin-bottom: 28px;
  padding-bottom: 20px;
  border-bottom: 1px solid #edf0f4;
}

.news-detail-image {
  display: block;
  width: 100%;
  max-height: 460px;
  object-fit: cover;
  object-position: center;
  border-radius: 9px;
  margin-bottom: 28px;
  background: #e8edf2;
}
.news-description {
  color: #263445;
  font-size: 16px;
  font-weight: 600;
  line-height: 1.9;
  padding: 20px 22px;
  background: #f7f9fc;
  border-left: 3px solid #b28a32;
  border-radius: 0 7px 7px 0;
  margin-bottom: 25px;
}

.news-content {
  color: #4a5568;
  font-size: 15px;
  line-height: 2;
  white-space: pre-line;
  overflow-wrap: anywhere;
  margin-top: 20px;
}

.news-content :deep(p) {
  margin-bottom: 18px;
}


.not-found {
  text-align: center;
  padding: 70px 25px;
  background: #ffffff;
  border: 1px solid #e8edf2;
  border-radius: 10px;
  color: #718096;
}

.not-found h2 {
  color: #142d4e;
  font-size: 22px;
  margin-bottom: 12px;
}

.not-found p {
  font-size: 14px;
  line-height: 1.7;
}

/* Tablet dan mobile */
@media (max-width: 600px) {
  .news-detail-page {
    padding: 30px 0 50px;
  }

  .container {
    width: 92%;
  }

  .back-link {
    margin-bottom: 18px;
    font-size: 13px;
  }

  .news-detail {
    padding: 22px 18px;
    border-radius: 9px;
  }

  .news-detail h1 {
    font-size: 23px;
    line-height: 1.45;
    margin: 16px 0;
  }

  .news-meta {
    gap: 8px 14px;
    font-size: 11px;
    margin-bottom: 20px;
    padding-bottom: 16px;
  }

  .news-detail-image {
    max-height: 260px;
    margin-bottom: 22px;
  }

  .news-description {
    font-size: 14px;
    padding: 16px;
    line-height: 1.8;
  }

  .news-content {
    font-size: 14px;
    line-height: 1.9;
  }

  .not-found {
    padding: 50px 18px;
  }
}


</style>
