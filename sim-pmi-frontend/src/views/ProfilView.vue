<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import api from '../services/api'

// Data Profil
const sambutanPimpinan = ref(null)
const visiMisi = ref(null)
const tugasFungsi = ref(null)

// Status halaman
const loading = ref(false)
const errorMessage = ref('')

// Mengambil data Profil dari API
const ambilDataProfil = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const [sambutan, visi, tugas] = await Promise.all([
      api.get('profil/sambutan-pimpinan/'),
      api.get('profil/visi-misi/'),
      api.get('profil/tugas-fungsi/'),
    ])

    sambutanPimpinan.value = sambutan.data
    visiMisi.value = visi.data
    tugasFungsi.value = tugas.data

  } catch (error) {
    console.error('Gagal mengambil data Profil:', error)
    errorMessage.value = 'Data Profil belum dapat ditampilkan. Silakan coba beberapa saat lagi.'
  } finally {
    loading.value = false
  }
}

// Animasi elemen saat halaman digulir
let observer = null

const inisialisasiAnimasiScroll = () => {
    const elemen = document.querySelectorAll('.scroll-reveal')

    observer = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible')
                observer.unobserve(entry.target)
            }
        })
    }, {
        threshold: 0.15
    })

    elemen.forEach((item) => observer.observe(item))
}

onBeforeUnmount(() => {
    if (observer) {
        observer.disconnect()
    }
})


onMounted(() => {
  ambilDataProfil()
  inisialisasiAnimasiScroll()
})
</script>

<template>
  <main class="profile-page">

    <div v-if="loading" class="profile-loading">
  Memuat informasi profil...
</div>

<div v-else-if="errorMessage" class="profile-error">
  {{ errorMessage }}
</div>

    <!-- Hero Profil -->
    <section class="profile-hero">
  <div class="container">
    <h1>
      BP3MI
      <span>Sulawesi Tenggara</span>
    </h1>

    <p class="hero-description">
      Mengenal lebih dekat Balai Pelayanan Pelindungan
      Pekerja Migran Indonesia Sulawesi Tenggara
    </p>
  </div>
</section>

    <!-- Navigasi Profil -->
    <nav class="profile-navigation">
      <div class="container profile-nav-list">
        <a href="#sambutan">Sambutan</a>
        <a href="#visi-misi">Visi & Misi</a>
        <a href="#tugas-fungsi">Tugas & Fungsi</a>
      </div>
    </nav>

<!-- Sambutan Pimpinan -->
<section id="sambutan" class="leader-section scroll reveal" >
  <div class="container">

    <div class="section-heading">
      <h2>Sambutan Pimpinan</h2>
    </div>

    <div v-if="sambutanPimpinan" class="leader-content">

      <div v-if="sambutanPimpinan.foto" class="leader-photo">
        <img
          :src="sambutanPimpinan.foto"
          :alt="`Foto ${sambutanPimpinan.nama_pimpinan}`"
        />
      </div>

      <div class="leader-message">
        <p class="leader-message-text">
          {{ sambutanPimpinan.isi_sambutan }}
        </p>

        <div class="leader-identity">
          <h3>{{ sambutanPimpinan.nama_pimpinan }}</h3>
          <span>{{ sambutanPimpinan.jabatan }}</span>
        </div>
      </div>

    </div>

    <div v-else-if="!loading && !errorMessage" class="profile-empty">
      Informasi Sambutan Pimpinan belum tersedia.
    </div>

  </div>
</section>

    <!-- Visi dan Misi -->
<!-- VISI DAN MISI -->
<section id="visi-misi" class="vision-section scroll-reveal">
  <div class="container">

    <div class="section-heading">
      <p>ARAH DAN TUJUAN</p>
      <h2>Visi dan Misi</h2>
      <span>
        Arah dan tujuan dalam pelaksanaan pelayanan
        serta pelindungan Pekerja Migran Indonesia.
      </span>
    </div>

    <!-- VISI -->
    <div v-if="visiMisi" class="vision-content">
      <div class="vision-card">
        <div class="vision-label">VISI</div>
        <h3>BP3MI Sulawesi Tenggara</h3>
        <p>{{ visiMisi.visi }}</p>
      </div>
    </div>

    <div v-else-if="!loading && !errorMessage" class="profile-empty">
      Informasi visi belum tersedia.
    </div>

    <!-- MISI -->
    <div class="mission-content">

      <div class="mission-heading">
        <span>LANGKAH STRATEGIS</span>
        <h3>Misi</h3>
      </div>

      <div
        v-if="visiMisi?.daftar_misi?.length"
        class="mission-list"
      >
        <article
          v-for="(misi, index) in visiMisi.daftar_misi"
          :key="misi.id"
          class="mission-item"
        >
          <div class="mission-number">
            {{ String(index + 1).padStart(2, '0') }}
          </div>

          <p>{{ misi.isi_misi }}</p>
        </article>
      </div>

      <div v-else-if="!loading && !errorMessage" class="profile-empty">
        Informasi misi belum tersedia.
      </div>

    </div>

  </div>
</section>

    <!-- Tugas dan Fungsi -->
    <section id="tugas-fungsi" class="function-section scroll-reveal">
      <div class="container">

        <div class="section-heading">
          <p>PERAN INSTANSI</p>
          <h2>Tugas dan Fungsi</h2>
          <span>
            Pelaksanaan tugas dan fungsi BP3MI Sulawesi Tenggara.
          </span>
        </div>
        <div v-if="tugasFungsi?.isi" class="function-list">
  <div class="function-grid">
    <article
      v-for="(item, index) in tugasFungsi.isi
        .split('\n')
        .map((isi) => isi.trim())
        .filter((isi) => isi !== '')"
      :key="index"
      class="function-card"
    >
      <div class="function-number">
        {{ String(index + 1).padStart(2, '0') }}
      </div>

      <p>{{ item }}</p>
    </article>
  </div>
</div>

<div v-else-if="!loading && !errorMessage" class="profile-empty">
  Informasi tugas dan fungsi belum tersedia.
</div>

      </div>
    </section>

  </main>
</template>

<style scoped>
/* DASAR HALAMAN */
.profile-page {
  color: #263445;
  background: #FFFFFF;
  font-family: Arial, sans-serif;
}

.profile-page * {
  box-sizing: border-box;
}

/* HERO SECTION */
.profile-hero {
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

.profile-hero::before {
  content: '';
  position: absolute;
  inset: 0;
  background-image: url('/image/hero-template.jpeg');
  background-size: cover;
  background-position: center;
  animation: profileHeroZoom 18s ease-in-out infinite alternate;
}

.profile-hero::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(
    135deg,
    rgba(23, 43, 77, 0.90),
    rgba(23, 43, 77, 0.65)
  );
}

.profile-hero .container {
  position: relative;
  z-index: 2;
  max-width: 900px;
  padding: 75px 24px;
}

.profile-hero .hero-label {
  display: inline-block;
  color: #E5C477;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 3px;
  margin-bottom: 18px;
}

.profile-hero h1 {
  color: #FFFFFF;
  font-size: clamp(32px, 5vw, 52px);
  font-weight: 800;
  line-height: 1.2;
  margin-bottom: 20px;
}

.profile-hero p {
  max-width: 680px;
  margin: 0 auto;
  color: #E4E8EF;
  font-size: 15px;
  line-height: 1.8;
}

/* ANIMASI HERO */
@keyframes profileHeroZoom {
  from {
    transform: scale(1);
  }
  to {
    transform: scale(1.08);
  }
}

/* NAVIGASI PROFIL */
.profile-navigation {
  position: sticky;
  top: 0;
  z-index: 50;
  display: flex;
  justify-content: center;
  flex-wrap: wrap;
  gap: 10px;
  padding: 16px 20px;
  background: #FFFFFF;
  border-bottom: 1px solid #EAE7E0;
  box-shadow: 0 4px 15px rgba(23, 43, 77, 0.05);
}

.profile-navigation a {
  padding: 10px 15px;
  color: #596579;
  font-size: 13px;
  font-weight: 600;
  text-decoration: none;
  border-radius: 6px;
  transition: all 0.3s ease;
}

.profile-navigation a:hover {
  color: #172B4D;
  background: #F8F6F1;
}

/* UMUM SECTION */
.profile-page section {
  padding: 80px 24px;
  scroll-margin-top: 90px;
}

.profile-page section h2 {
  color: #172B4D;
  font-size: clamp(26px, 3vw, 36px);
  font-weight: 800;
  line-height: 1.3;
  margin-bottom: 20px;
}

.profile-page section h2::after {
  content: '';
  display: block;
  width: 55px;
  height: 3px;
  margin-top: 15px;
  background: #D6A638;
}

.profile-page section p {
  color: #596579;
  font-size: 15px;
  line-height: 1.9;
}

/* SAMBUTAN PIMPINAN */
.leader-section {
  background: #FFFFFF;
}


.leader-content {
  max-width: 1050px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 0.7fr 1.3fr;
  align-items: center;
  gap: 45px;
}

.leader-photo {
  width: 100%;
  max-width: 320px;
  margin: 0 auto;
  overflow: hidden;
  border-radius: 12px;
  background: #F8F6F1;
  box-shadow: 0 10px 25px rgba(23, 43, 77, 0.10);
}

.leader-photo img {
  display: block;
  width: 100%;
  height: 320px;
  object-fit: cover;
}


.leader-message {
  padding: 10px 0;
}

.leader-message-text {
  margin-bottom: 25px;
  text-align: justify;
}

.leader-identity {
  padding: 18px 22px;
  border-left: 4px solid #D6A638;
  background: #F8F6F1;
  border-radius: 0 8px 8px 0;
}

.leader-identity h3 {
  color: #172B4D;
  font-size: 18px;
  margin-bottom: 6px;
}

.leader-identity p {
  color: #718096;
  font-size: 13px;
}

/* VISI DAN MISI */
/* VISI DAN MISI */
.vision-section {
  background: #F8F6F1;
}

.vision-section .container {
  max-width: 1150px;
  margin: 0 auto;
}

.vision-section .section-heading {
  margin-bottom: 40px;
}

.vision-section .section-heading > p {
  color: #B28A32;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 2px;
}

.vision-section .section-heading h2 {
  color: #172B4D;
  font-size: clamp(27px, 3vw, 36px);
  margin: 12px 0;
}

.vision-section .section-heading span {
  color: #718096;
  font-size: 14px;
  line-height: 1.8;
}

/* VISI */
.vision-content {
  max-width: 1050px;
  margin: 0 auto 65px;
}

.vision-card {
  position: relative;
  padding: 42px 48px;
  background: linear-gradient(135deg, #172B4D 0%, #233F65 100%);
  border-radius: 12px;
  border: none;
  box-shadow: 0 12px 30px rgba(23, 43, 77, 0.12);
  overflow: hidden;
  text-align: center;
}


.vision-label {
  display: inline-block;
  color: #E5C477;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 3px;
  margin-bottom: 15px;
}

.vision-card h3 {
  color: #FFFFFF;
  font-size: 22px;
  font-weight: 700;
  margin: 0 0 18px;
}

.vision-card p {
  position: relative;
  z-index: 1;
  color: #FFFFFF !important;
  font-size: 15px;
  line-height: 2;
  text-align: center;
  margin: 0;
  max-width: 900px;
}

/* MISI */
.mission-content {
  max-width: 1050px;
  margin: 0 auto;
}

.mission-heading {
  margin-bottom: 22px;
}

.mission-heading > span {
  display: block;
  color: #B28A32;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 2px;
  margin-bottom: 8px;
}

.mission-heading h3 {
  color: #172B4D;
  font-size: 26px;
  margin: 0;
}

.mission-list {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
  align-items: stretch;
}

.mission-item {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 16px;
  padding: 26px;
  background: #FFFFFF;
  border: 1px solid #EAE7E0;
  border-radius: 12px;
  transition: border-color 0.3s ease, box-shadow 0.3s ease;
  height: 100%;
}


.mission-item:hover {
  border-color: #D6A638;
  box-shadow: 0 10px 25px rgba(23, 43, 77, 0.07);
  transform: translateY(-3px);
}

.mission-number {
  flex-shrink: 0;
  color: #B28A32;
  font-size: 23px;
  font-weight: 800;
  line-height: 1.5;
}

.mission-item p {
  color: #465467;
  font-size: 14px;
  line-height: 1.8;
  text-align: left;
  margin: 0;
}

@media (max-width: 768px) {
  .mission-list {
    grid-template-columns: 1fr;
  }

  .mission-item {
    padding: 20px;
  }
}

/* RESPONSIVE VISI MISI */
@media (max-width: 768px) {
  .vision-card {
    padding: 28px 24px;
  }

  .mission-item {
    grid-template-columns: 45px 1fr;
    gap: 12px;
    padding: 20px 5px;
  }

  .mission-number {
    font-size: 20px;
  }
}

/* Tugas dan Fungsi */
.function-list {
  max-width: 1050px;
  margin: 0 auto;
}
.function-section .section-heading > p {
  color: #B28A32;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 2px;
  text-transform: uppercase;
}

.function-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
}

.function-card {
  display: flex;
  align-items: flex-start;
  gap: 20px;
  padding: 28px;
  background: #F8F6F1;
  border: 1px solid #EAE7E0;
  border-radius: 12px;
  transition: all 0.35s ease;
}

.function-card:hover {
  border-color: #D5DCE6;
  box-shadow: 0 6px 18px rgba(23, 43, 77, 0.06);
  transform: translateY(-2px);
}

.function-number {
  flex-shrink: 0;
  width: 42px;
  height: 42px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #FFFFFF;
  color: #172B4D;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 700;
  line-height: 1;
}

.function-card p {
  flex: 1;
  margin: 0;
  color: #465467;
  font-size: 15px;
  line-height: 1.8;
  text-align: left;
}

@media (max-width: 768px) {
  .function-grid {
    grid-template-columns: 1fr;
    gap: 16px;
  }

  .function-card {
    padding: 22px;
    gap: 14px;
  }

  .function-number {
    width: 38px;
    height: 38px;
    font-size: 15px;
  }

  .function-card p {
    font-size: 14px;
  }
}


/* LOADING DAN ERROR */
.profile-page .loading,
.profile-page .error-message {
  padding: 35px 20px;
  text-align: center;
  font-size: 14px;
}

.profile-page .error-message {
  color: #B42318;
  background: #FEF3F2;
}

/* RESPONSIVE */
@media (max-width: 768px) {
  .profile-hero {
    min-height: 360px;
  }

  .profile-hero .container {
    padding: 60px 20px;
  }

  .profile-navigation {
    gap: 5px;
    padding: 12px 8px;
  }

  .profile-navigation a {
    padding: 8px 10px;
    font-size: 11px;
  }

  .profile-page section {
    padding: 60px 20px;
  }

  .leader-content {
    grid-template-columns: 1fr;
    gap: 30px;
  }

  .leader-photo {
    max-width: 300px;
  }

  .leader-photo img {
    height: 280px;
  }

  .mission-grid {
    grid-template-columns: 1fr;
  }

  .vision-card {
    padding: 25px;
  }

  .function-list {
    padding: 22px;
  }
}

@media (max-width: 480px) {
  .profile-hero h1 {
    font-size: 30px;
  }

  .profile-hero p {
    font-size: 13px;
  }

  .profile-navigation {
    justify-content: flex-start;
    overflow-x: auto;
    flex-wrap: nowrap;
  }

  .profile-navigation a {
    white-space: nowrap;
  }
}

/* REDUCED MOTION */
@media (prefers-reduced-motion: reduce) {
  .profile-hero::before {
    animation: none;
  }

  .mission-grid > div {
    transition: none;
  }
}

/* ==================================
   HERO - JUDUL PROFIL
================================== */

/* HERO - JUDUL PROFIL */


.profile-hero h1 {
  max-width: 950px;
  margin: 0 auto 12px;
  color: #FFFFFF;
  font-size: clamp(42px, 5vw, 60px);
  font-weight: 800;
  line-height: 1.08;
}

.profile-hero h1 span {
  display: block;
  white-space: nowrap;
  color: #E5C477;
  font-size: 0.82em;
  line-height: 1.08;
  margin-top: 0;
}

/* DESKRIPSI HERO */
.profile-hero .hero-description {
  max-width: 680px;
  margin: 0 auto;
  color: #FFFFFF !important;
  font-size: 15px;
  line-height: 1.8;
  text-shadow: 0 1px 4px rgba(0, 0, 0, 0.65);
}

/* ==================================
   VISI
================================== */

.vision-content {
  max-width: 1050px;
  margin: 35px auto 55px;
}
.vision-card {
  position: relative;
  padding: 42px 48px;
  background: linear-gradient(135deg, #172B4D 0%, #233F65 100%);
  border: none;
  border-left: none;
  border-radius: 12px;
  box-shadow: 0 12px 30px rgba(23, 43, 77, 0.12);
  overflow: hidden;
  text-align: center;
}

.vision-label {
  display: block;
  color: #E5C477;
  font-size: 14px;
  font-weight: 800;
  letter-spacing: 4px;
  margin-bottom: 18px;
  text-align: center;
}

.vision-card h3 {
  color: #FFFFFF;
  font-size: 25px;
  font-weight: 700;
  margin: 0 0 22px;
  text-align: center;
}

.vision-card p {
  position: relative;
  z-index: 1;
  color: #FFFFFF !important;
  font-size: 17px;
  line-height: 1.9;
  text-align: center;
  margin: 0 auto;
  max-width: 850px;
}

/* ==================================
   MISI
================================== */

.mission-content {
  max-width: 1050px;
  margin: 0 auto;
}

.mission-heading {
  margin-bottom: 25px;
}

.mission-heading > span {
  display: block;
  color: #B28A32;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 2px;
  margin-bottom: 8px;
}

.mission-heading h3 {
  color: #172B4D;
  font-size: 27px;
  margin-bottom: 8px;
}

.mission-heading p {
  color: #718096;
  font-size: 14px;
}

/* .mission-list {
  display: flex;
  flex-direction: column;
  border-top: 1px solid #E6E2D9;
} */

.mission-item {
  display: flex;
  align-items: flex-start;
  gap: 20px;
  padding: 28px;
  background: #FFFFFF;
  border: 1px solid #EAE7E0;
  border-radius: 12px;
  transition: all 0.35s ease;
}

.mission-item:hover {
  border-color: #D5DCE6;
  box-shadow: 0 6px 18px rgba(23, 43, 77, 0.06);
  transform: translateY(-2px);
}

.mission-number {
  flex-shrink: 0;
  width: 42px;
  height: 42px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f3ead2;
  color: #172B4D;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 700;
  line-height: 1;
}

.mission-item p {
  color: #465467;
  font-size: 15px;
  line-height: 1.8;
  text-align: left;
  margin: 0;
  flex: 1;
}

/* ==================================
   SEJARAH - TIMELINE
================================== */

.history-content {
  position: relative;
  max-width: 1000px;
  margin: 45px auto 0;
  padding-left: 35px;
}

.history-content::before {
  content: '';
  position: absolute;
  top: 10px;
  bottom: 10px;
  left: 12px;
  width: 2px;
  background: #D6A638;
}

.history-section .history-item {
  position: relative;
  display: grid;
  grid-template-columns: 65px 1fr;
  align-items: start;
  gap: 22px;
  padding: 8px 0 40px;
  margin: 0;
  background: transparent;
  border: none;
  border-radius: 0;
  box-shadow: none;
}

.history-section .history-item:last-child {
  padding-bottom: 0;
}

.history-number {
  position: relative;
  z-index: 2;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 42px;
  height: 42px;
  color: #172B4D;
  background: #E5C477;
  border: 5px solid #F8F6F1;
  border-radius: 50%;
  font-size: 12px;
  font-weight: 800;
}

.history-description {
  padding-top: 5px;
}

.history-description h3 {
  color: #172B4D;
  font-size: 19px;
  margin-bottom: 10px;
}

.history-description p {
  color: #596579;
  font-size: 14px;
  line-height: 1.8;
  margin: 0;
}

/* ==================================
   RESPONSIVE
================================== */

@media (max-width: 768px) {
  .profile-hero h1 {
    font-size: 34px;
  }

  .profile-hero h1 span {
    font-size: 0.78em;
  }

  .vision-card {
    padding: 28px 24px;
  }

  .vision-card h3 {
    font-size: 20px;
  }

  .mission-item {
    grid-template-columns: 45px 1fr;
    gap: 12px;
    padding: 20px 5px;
  }

  .mission-number {
    font-size: 20px;
  }

  .history-content {
    padding-left: 25px;
  }

  .history-content::before {
    left: 10px;
  }

  .history-section .history-item {
    grid-template-columns: 45px 1fr;
    gap: 12px;
    padding-bottom: 32px;
  }

  .history-number {
    width: 36px;
    height: 36px;
  }
}

@media (max-width: 480px) {
  .profile-hero h1 {
    font-size: 29px;
  }

  .profile-hero h1 span {
    font-size: 0.75em;
  }

  .mission-item p {
    font-size: 14px;
  }

  .history-description h3 {
    font-size: 17px;
  }
}

/* Animasi saat elemen masuk ke layar */
.scroll-reveal {
    opacity: 0;
    transform: translateY(35px);
    transition:
        opacity 0.8s ease,
        transform 0.8s ease;
}

.scroll-reveal.is-visible {
    opacity: 1;
    transform: translateY(0);
}

/* Hormati pengaturan pengguna yang mengurangi animasi */
@media (prefers-reduced-motion: reduce) {
    .scroll-reveal {
        opacity: 1;
        transform: none;
        transition: none;
    }
}

</style>
