<script setup>
import { ref, computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import api from '../services/api.js'

// Kategori berita
const categories = [
  'Semua',
  'Berita',
  'Pengumuman',
  'Kegiatan',
  'Informasi PMI',
]

// State
const newsList = ref([])
const selectedCategory = ref('Semua')
const searchQuery = ref('')
const loading = ref(false)
const errorMessage = ref('')

// Mengambil berita dari Django API
const fetchNews = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('berita/')

    newsList.value = response.data
  } catch (error) {
    console.error('Gagal mengambil berita:', error)
    errorMessage.value = 'Gagal memuat berita. Silakan coba kembali.'
  } finally {
    loading.value = false
  }
}

// Memuat berita ketika halaman dibuka
onMounted(() => {
  fetchNews()
})

// Format tanggal publikasi
const formatDate = (date) => {
  if (!date) return '-'

  return new Date(date).toLocaleDateString('id-ID', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
  })
}

// Berita utama
const featuredNews = computed(() => newsList.value[0] || null)

// Daftar berita berdasarkan kategori dan pencarian

const filteredNews = computed(() => {
  return newsList.value.filter((news) => {
    const categoryMatch =
      selectedCategory.value === 'Semua' ||
      news.kategori === selectedCategory.value

    const searchMatch = news.judul
      .toLowerCase()
      .includes(searchQuery.value.toLowerCase())

    return categoryMatch && searchMatch
  })
})

</script>




<template>
  <main class="news-page">
    <!-- Header halaman -->
    <section class="news-hero">
      <div class="container">
        <p class="hero-label">INFORMASI DAN PUBLIKASI</p>
        <h1>Berita dan Informasi</h1>
        <p>
          Informasi terbaru, kegiatan, dan pengumuman resmi
          BP3MI Sulawesi Tenggara.
        </p>
      </div>
    </section>

    <section class="container news-content">

      <!-- Indikator loading -->
      <div v-if="loading" class="empty-news">
        <p>Sedang memuat berita...</p>
      </div>

      <!-- Pesan error -->
      <div v-else-if="errorMessage" class="empty-news">
        <p>{{ errorMessage }}</p>
      </div>

      <template v-else>

        <!-- Berita utama -->
        <div v-if="featuredNews" class="featured-section">
          <div class="section-heading">
            <p>BERITA UTAMA</p>
            <h2>Informasi Pilihan</h2>
          </div>

          <article class="featured-card">
            <img
              v-if="featuredNews.gambar"
              :src="featuredNews.gambar"
              :alt="featuredNews.judul"
            />

            <div class="featured-info">
              <span class="news-category">
                {{ featuredNews.kategori }}
              </span>

              <h2>{{ featuredNews.judul }}</h2>

              <p>{{ featuredNews.ringkasan }}</p>

              <div class="news-meta">
                <span>{{ formatDate(featuredNews.tanggal_publikasi) }}</span>
                <span>{{ featuredNews.sumber }}</span>
              </div>

              <RouterLink
                :to="`/berita/${featuredNews.slug}`"
                class="read-more"
              >
                Baca Selengkapnya
              </RouterLink>
            </div>
          </article>
        </div>

        <!-- Daftar berita -->
        <div class="latest-section">
          <div class="latest-heading">
            <div class="section-heading">
              <p>PEMBARUAN INFORMASI</p>
              <h2>Berita Terbaru</h2>
            </div>

            <div class="news-search">
              <input
                v-model="searchQuery"
                type="text"
                placeholder="Cari berita..."
              />
            </div>
          </div>

          <!-- Filter kategori -->
          <div class="category-filter">
            <button
              v-for="category in categories"
              :key="category"
              type="button"
              :class="{ active: selectedCategory === category }"
              @click="selectedCategory = category"
            >
              {{ category }}
            </button>
          </div>

          <!-- Kartu berita -->
          <div v-if="filteredNews.length > 0" class="news-grid">
            <article
              v-for="news in filteredNews"
              :key="news.id"
              class="news-card"
            >
              <img
                v-if="news.gambar"
                :src="news.gambar"
                :alt="news.judul"
              />

              <div class="news-card-info">
                <span class="news-category">{{ news.kategori }}</span>

                <h3>{{ news.judul }}</h3>

                <p>{{ news.ringkasan }}</p>

                <div class="news-meta">
                  <span>{{ formatDate(news.tanggal_publikasi) }}</span>
                  <span>{{ news.sumber }}</span>
                </div>

                <RouterLink
                  :to="`/berita/${news.slug}`"
                  class="read-more"
                >
                  Baca Selengkapnya
                </RouterLink>
              </div>
            </article>
          </div>

          <div v-else class="empty-news">
            <p>Berita yang kamu cari belum ditemukan.</p>
          </div>
        </div>

      </template>
    </section>
  </main>
</template>


<style scoped>
.news-page {
  background: #ffffff;
  min-height: 100vh;
}

/* Hero halaman */
/* HERO BERITA */
.news-hero {
  position: relative;
  min-height: 420px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  background: #172B4D;
  color: #FFFFFF;
  text-align: center;
}

.news-hero .container {
  position: relative;
  z-index: 2;
  width: 100%;
  max-width: 900px;
  padding: 75px 24px;
}

.news-hero .hero-label {
  display: inline-block;
  margin-bottom: 18px;
  color: #E5C477;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 3px;
}

.news-hero h1 {
  margin-bottom: 20px;
  color: #FFFFFF;
  font-size: clamp(32px, 5vw, 52px);
  font-weight: 800;
  line-height: 1.2;
}

.news-hero p:last-child {
  max-width: 680px;
  margin: 0 auto;
  color: #E4E8EF;
  font-size: 15px;
  line-height: 1.8;
}

/* Konten */
.news-content {
  padding-top: 45px;
  padding-bottom: 65px;
}

.section-heading {
  margin-bottom: 22px;
}

.section-heading p {
  color: #b28a32;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 1.5px;
  margin-bottom: 8px;
}

.section-heading h2 {
  font-size: 24px;
  color: #263445;
}

/* Berita utama */
.featured-card {
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  background: #ffffff;
  border: 1px solid #e8edf2;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 5px 20px rgba(20, 45, 78, 0.06);
}

.featured-card img {
  width: 100%;
  height: 360px;
  object-fit: cover;
  background: #e8edf2;
}

.featured-info {
  padding: 32px;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.news-category {
  display: inline-block;
  color: #142d4e;
  background: #f5edda;
  font-size: 11px;
  font-weight: 700;
  padding: 6px 11px;
  border-radius: 4px;
  margin-bottom: 14px;
}

.featured-info h2 {
  font-size: 23px;
  line-height: 1.5;
  color: #263445;
  margin-bottom: 15px;
}

.featured-info p,
.news-card-info p {
  font-size: 14px;
  color: #718096;
  line-height: 1.7;
}

.news-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 8px 15px;
  color: #718096;
  font-size: 11px;
  margin: 20px 0;
}

.read-more {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: #142d4e;
  color: #ffffff;
  border: 1px solid #142d4e;
  padding: 11px 18px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 600;
  text-decoration: none;
  transition: all 0.25s ease;
}

.read-more:hover {
  background: #d8b45a;
  border-color: #d8b45a;
  color: #142d4e;
}

/* Berita terbaru */
/* Berita terbaru */
.latest-section {
  margin-top: 65px;
}

.latest-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  margin-bottom: 22px;
}

.news-search input {
  width: 260px;
  padding: 12px 15px;
  border: 1px solid #dce3eb;
  border-radius: 7px;
  font-size: 13px;
  color: #263445;
  outline: none;
  transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

.news-search input:focus {
  border-color: #142d4e;
  box-shadow: 0 0 0 3px rgba(20, 45, 78, 0.08);
}

.news-search input::placeholder {
  color: #9aa6b2;
}

.category-filter {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 28px;
}

.category-filter button {
  padding: 9px 17px;
  border: 1px solid #e0e5eb;
  background: #ffffff;
  color: #526174;
  border-radius: 6px;
  cursor: pointer;
  font-size: 13px;
  font-weight: 500;
  transition: all 0.25s ease;
}

.category-filter button.active {
  background: #142d4e;
  color: #ffffff;
  border-color: #142d4e;
}

.category-filter button.active {
  background: #142d4e;
  color: #ffffff;
  border-color: #142d4e;
}

/* Kartu berita */
.news-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 24px;
}

.news-card {
  display: flex;
  flex-direction: column;
  background: #ffffff;
  border: 1px solid #e8edf2;
  border-radius: 10px;
  overflow: hidden;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.news-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(20, 45, 78, 0.09);
}

.news-card img {
  width: 100%;
  height: 200px;
  object-fit: cover;
  background: #e8edf2;
}

.news-card-info {
  display: flex;
  flex-direction: column;
  flex: 1;
  padding: 22px;
}

.news-card-info h3 {
  color: #263445;
  font-size: 16px;
  line-height: 1.5;
  margin-bottom: 10px;
}

.news-card-info p {
  margin-bottom: 0;
}

.news-card-info .news-meta {
  margin-top: auto;
  padding-top: 18px;
}

.news-card-info .read-more {
  align-self: flex-start;
}

.empty-news {
  text-align: center;
  padding: 45px;
  color: #718096;
  background: #ffffff;
  border: 1px solid #e8edf2;
  border-radius: 8px;
}

/* Tablet */
@media (max-width: 900px) {
  .featured-card {
    grid-template-columns: 1fr;
  }

  .featured-card img {
    height: 320px;
  }

  .news-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 20px;
  }
}

/* Mobile */
@media (max-width: 600px) {
  .news-hero {
    padding: 50px 0;
  }

  .news-hero h1 {
    font-size: 28px;
  }

  .news-hero p:last-child {
    font-size: 14px;
  }

  .news-content {
    padding-top: 35px;
    padding-bottom: 45px;
  }

  .section-heading h2 {
    font-size: 21px;
  }

  .news-grid {
    grid-template-columns: 1fr;
    gap: 18px;
  }

  .latest-heading {
    flex-direction: column;
    align-items: stretch;
    gap: 5px;
  }

  .news-search input {
    width: 100%;
    box-sizing: border-box;
  }

  .category-filter {
    gap: 8px;
  }

  .category-filter button {
    padding: 8px 12px;
    font-size: 12px;
  }

  .featured-card img {
    height: 220px;
  }

  .featured-info {
    padding: 22px;
  }

  .featured-info h2 {
    font-size: 20px;
  }

  .news-card img {
    height: 210px;
  }

  .news-card-info {
    padding: 18px;
  }

  .empty-news {
    padding: 30px 18px;
  }
}
</style>
