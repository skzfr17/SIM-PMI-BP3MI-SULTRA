<script setup>
import { MapPin, Mail, Phone, Clipboard, MessageCircleWarning, GraduationCap, HandHeart } from '@lucide/vue'
import { FontAwesomeIcon } from '@fortawesome/vue-fontawesome'
import {
  faInstagram,
  faTiktok
} from '@fortawesome/free-brands-svg-icons'


import { ref, onMounted } from 'vue'

import api from '../services/api'

// Statistik PMI dari database
const statistikPMI = ref({
  total_penempatan: 0,
  total_pemulangan: 0,
  total_pengaduan: 0,
})

const loadingStatistik = ref(false)
const errorStatistik = ref('')

// Mengambil statistik dari API publik
const ambilStatistikPMI = async () => {
  loadingStatistik.value = true
  errorStatistik.value = ''

  try {
    const response = await api.get('pmi/statistik/')
    statistikPMI.value = response.data
  } catch (error) {
    console.error('Gagal mengambil statistik PMI:', error)
    errorStatistik.value = 'Statistik PMI belum dapat dimuat.'
  } finally {
    loadingStatistik.value = false
  }
}



// Animasi ketika elemen masuk ke layar
onMounted(() => {
  ambilStatistikPMI()
  const elements = document.querySelectorAll(
  '.statistics, .about-section, .services-section, .statistic-grid, .service-card, .smk-section'
)

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('show')
          observer.unobserve(entry.target)
        }
      })
    },
    {
      threshold: 0.12,
    }
  )

  elements.forEach((element) => {
    element.classList.add('scroll-reveal')
    observer.observe(element)
  })
})

</script>

<template>
  <main>
    <section class="home-hero">
  <div class="hero-background"></div>
  <div class="hero-overlay"></div>

  <div class="hero-content">
    <span class="hero-eyebrow">
      SELAMAT DATANG DI WEBSITE RESMI
    </span>

    <div class="hero-divider"></div>

    <h1>
      BP3MI
      <span>SULAWESI TENGGARA</span>
    </h1>

    <p class="hero-description">
      Balai Pelayanan Pelindungan Pekerja Migran Indonesia
      Sulawesi Tenggara
    </p>

    <p class="hero-subtitle">
      Melayani, Melindungi, dan Memberdayakan Pekerja Migran Indonesia.
    </p>

    <a href="#statistik" class="hero-button">
      Jelajahi Informasi
      <span>→</span>
    </a>
  </div>

</section>

   <!-- STATISTIK PMI -->
<section id="statistik" class="statistics">
  <div class="container">

    <div class="section-heading">
      <p>DATA DAN INFORMASI</p>
      <h2>Statistik Pekerja Migran Indonesia</h2>
      <span>
        Informasi statistik PMI wilayah Sulawesi Tenggara.
      </span>
    </div>

    <!-- Kartu statistik -->
    <div class="statistic-grid">

      <!-- Penempatan -->
      <div class="stat-card">
        <div class="stat-icon placement">
          <svg
            xmlns="http://www.w3.org/2000/svg"
            width="30"
            height="30"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            stroke-width="1.8"
            stroke-linecap="round"
            stroke-linejoin="round"
          >
            <path d="M2 22h20"/>
            <path d="M6.36 17.4 4 10l3.5 1 3.5-5 2 1-1 5 5 2 3-1 2 2-5 2-7-1-3 1.4Z"/>
          </svg>
        </div>

        <p>Data PMI Penempatan</p>
        <h3>
          {{ loadingStatistik ? '...' : statistikPMI.total_penempatan.toLocaleString('id-ID') }}
        </h3>
        <span>Orang</span>
      </div>

      <!-- Pemulangan -->
      <div class="stat-card">
        <div class="stat-icon return">
          <svg
            xmlns="http://www.w3.org/2000/svg"
            width="30"
            height="30"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            stroke-width="1.8"
            stroke-linecap="round"
            stroke-linejoin="round"
          >
            <path d="M2 22h20"/>
            <path d="M3 15 21 9l-2-2-6 1-3-5-2 1 2 6-7 2-2-2-1 1 3 5Z"/>
          </svg>
        </div>

        <p>Data PMI Pemulangan</p>
        <h3>
          {{ loadingStatistik ? '...' : statistikPMI.total_pemulangan.toLocaleString('id-ID') }}
        </h3>
        <span>Orang</span>
      </div>

      <!-- Pengaduan -->
      <div class="stat-card">
        <div class="stat-icon complaint">
          <svg
            xmlns="http://www.w3.org/2000/svg"
            width="30"
            height="30"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            stroke-width="1.8"
            stroke-linecap="round"
            stroke-linejoin="round"
          >
            <path d="M21 15a4 4 0 0 1-4 4H7l-4 3V7a4 4 0 0 1 4-4h10a4 4 0 0 1 4 4z"/>
            <path d="M12 8v4"/>
            <path d="M12 16h.01"/>
          </svg>
        </div>

        <p>Data PMI Pengaduan</p>
        <h3>
          {{ loadingStatistik ? '...' : statistikPMI.total_pengaduan.toLocaleString('id-ID') }}
        </h3>
        <span>Pengaduan</span>
      </div>

    </div>

    <!-- Detail informasi -->
    <div class="statistic-detail">
      <p>
        Ingin mengetahui informasi penempatan dan pemulangan PMI
        berdasarkan wilayah asal dan negara tujuan?
      </p>

      <router-link
        to="/informasi-pmi"
        class="statistic-detail-button"
      >
        Lihat Detail Informasi PMI
        <span>→</span>
      </router-link>
    </div>

  </div>
</section>

    <!-- TENTANG KAMI -->
<section class="about-section">
  <div class="container about-content">
    <div class="about-text">
      <p class="section-label">TENTANG KAMI</p>
      <h2>Mengenal BP3MI Sulawesi Tenggara</h2>
      <p>
        Balai Pelayanan Pelindungan Pekerja Migran Indonesia (BP3MI)
        Sulawesi Tenggara merupakan unit pelaksana teknis yang
        melaksanakan pelayanan dan pelindungan bagi Pekerja Migran
        Indonesia, khususnya di wilayah Sulawesi Tenggara.
      </p>
      <p>
        Melalui berbagai layanan dan program, BP3MI Sulawesi Tenggara
        berupaya mendukung calon pekerja migran dan pekerja migran
        Indonesia agar memperoleh informasi, pelayanan, serta
        pelindungan sesuai ketentuan yang berlaku.
      </p>
    </div>

    <div class="about-decoration">
      <div class="about-accent"></div>
      <div class="about-card">
        <span>BP3MI</span>
        <h3>Sulawesi Tenggara</h3>
        <p>Melayani dan Melindungi Pekerja Migran Indonesia</p>
      </div>
    </div>
  </div>
</section>

<!-- LAYANAN KAMI -->
<section class="services-section">
  <div class="container">
    <div class="section-heading">
      <p>LAYANAN KAMI</p>
      <h2>Informasi dan Pelayanan</h2>
      <span>
        Temukan informasi dan layanan terkait Pekerja Migran Indonesia.
      </span>
    </div>

    <div class="services-grid">
      <div class="service-card">
        <div class="service-icon">
          <Clipboard :size="22"/>
        </div>
        <h3>Prosedur Menjadi PMI</h3>
        <p>
          Informasi mengenai persyaratan dan tahapan bekerja ke luar negeri
          secara prosedural.
        </p>
        <a href="/tata-cara-pmi">Selengkapnya →</a>
      </div>

      <div class="service-card">
        <div class="service-icon">
          <MessageCircleWarning :size="22" />
        </div>
        <h3>Pengaduan PMI</h3>
        <p>
          Informasi mengenai penyampaian pengaduan dan pelindungan
          bagi Pekerja Migran Indonesia.
        </p>
        <a href="/layanan-pengaduan">Selengkapnya →</a>
      </div>

      <div class="service-card">
        <div class="service-icon">
          <GraduationCap :size="22" />
        </div>
        <h3>Pelatihan Calon Pekerja Migran Indonesia</h3>
        <p>
          Akses informasi mengenai pelatihan bagi Calon Pekerja Migran Indonesia (CPMI)
        </p>
        <a href="/smk-go-global">Selengkapnya →</a>
      </div>

      <div class="service-card">
        <div class="service-icon">
          <HandHeart :size="22" />
        </div>
        <h3>Pemberdayaan PMI Purna</h3>
        <p>
          Akses informasi mengenai program pemberdayaan bagi PMI Purna Sulawesi Tenggara
        </p>
        <a href="/pemberdayaan-pmi-purna">Selengkapnya →</a>
      </div>
    </div>
  </div>
</section>

<!-- SMK GO GLOBAL -->
<section class="smk-section">
  <div class="container smk-content">
    <div class="smk-text">
      <p class="section-label">PROGRAM UNGGULAN</p>
      <h2>SMK Go Global</h2>

      <p>
        Program SMK Go Global merupakan salah satu upaya untuk
        mempersiapkan lulusan Sekolah Menengah Kejuruan agar memiliki
        kompetensi dan kesiapan untuk bersaing di dunia kerja
        internasional.
      </p>

      <p>
        Melalui program ini, peserta memperoleh informasi dan
        kesempatan pengembangan kompetensi sebagai bekal memasuki
        dunia kerja global.
      </p>

      <a href="/smk-go-global" class="smk-button">
        Jelajahi Program
        <span>→</span>
      </a>
    </div>

    <div class="smk-visual">
      <div class="smk-visual-inner">
        <span>SMK</span>
        <h3>GO GLOBAL</h3>
        <p>Mempersiapkan Generasi Siap Kerja Global</p>
      </div>
    </div>
  </div>
</section>

<!-- FOOTER -->

<!-- FOOTER -->
<footer class="home-footer">
  
<div class="container footer-content">

  <!-- IDENTITAS BP3MI -->
  <div class="footer-brand">
    <div class="footer-brand-header">
      <img
        src="/image/logo-bp3mi.svg"
        alt="Logo BP3MI Sulawesi Tenggara"
        class="footer-logo"
      />

      <div class="footer-brand-title">
        <h2>BP3MI</h2>
        <h3>Sulawesi Tenggara</h3>
      </div>
    </div>

    <p>
      Balai Pelayanan Pelindungan Pekerja Migran Indonesia
      Sulawesi Tenggara
    </p>
  </div>

  <!-- NAVIGASI -->
  <div class="footer-links">
    <h3>Navigasi</h3>

    <a href="/">Home</a>
    <a href="/profil">Profil</a>
    <a href="/tata-cara-pmi">Tata Cara Menjadi PMI</a>
    <a href="/layanan-pengaduan">Layanan Pengaduan</a>
    <a href="/pemberdayaan-pmi-purna">Pemberdayaan PMI Purna</a>
    <a href="/informasi-pmi">Informasi PMI</a>
    <a href="/karir">Karir</a>
    <a href="/berita">Berita</a>
    <a href="/smk-go-global">SMK Go Global</a>
  </div>

  <!-- WEBSITE PUSAT -->
  <div class="footer-website">
    <h3>Website Pusat</h3>

    <a
      href="https://kp2mi.go.id/"
      target="_blank"
      rel="noopener noreferrer"
    >
      KP2MI
    </a>

    <a
      href="https://siskop2mi.bp2mi.go.id/"
      target="_blank"
      rel="noopener noreferrer"
    >
      SISKOP2MI
    </a>
  </div>

  <!-- INFORMASI KONTAK -->
  <div class="footer-contact">
    <h3>Informasi Kontak</h3>

    <div class="footer-contact-list">

      <div class="footer-contact-item">
        <MapPin class="footer-contact-icon" />
        <a
          href="https://maps.app.goo.gl/zjwkSRVyjbRav6Ev8"
          target="_blank"
          rel="noopener noreferrer"
        >
          Jl. Mayjend. S. Parman, Watu-Watu,
          Kec. Kendari Barat, Kota Kendari,
          Sulawesi Tenggara
        </a>
      </div>

      <div class="footer-contact-item">
        <Mail class="footer-contact-icon" />
        <a href="mailto:info@bp3mi-sulawesi-tenggara.go.id">
          info@bp3mi-sulawesi-tenggara.go.id
        </a>
      </div>

      <div class="footer-contact-item">
        <Phone class="footer-contact-icon" />
        <a href="tel:+6281234567890">
          +62 812 3456 7890
        </a>
      </div>

    </div>
  </div>

  <!-- SOSIAL MEDIA -->
  <div class="footer-social">
    <h3>Sosial Media</h3>

    <div class="footer-social-list">
      <a
        href="https://www.instagram.com/bp3mi_sulawesi_tenggara/"
        target="_blank"
        rel="noopener noreferrer"
      >
        <FontAwesomeIcon
          :icon="faInstagram"
          class="footer-social-icon"
        />
        <span>Instagram</span>
      </a>

      <a
        href="https://www.tiktok.com/@bp3mi_sulawesi_tenggara"
        target="_blank"
        rel="noopener noreferrer"
      >
        <FontAwesomeIcon
          :icon="faTiktok"
          class="footer-social-icon"
        />
        <span>TikTok</span>
      </a>
    </div>
  </div>

</div>


  <!-- FOOTER BOTTOM -->
  <div class="footer-bottom">
    <p>
      © {{ new Date().getFullYear() }}
      BP3MI Sulawesi Tenggara. Seluruh hak cipta dilindungi.
    </p>
  </div>
</footer>


  </main>
</template>



<style scoped>

/* HERO SECTION */
.home-hero {
  position: relative;
  min-height: 620px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
  background: #172B4D;
  color: #FFFFFF;
  text-align: center;
}

.hero-background {
  position: absolute;
  inset: 0;
  background-image: url('/image/hero-template.jpeg');
  background-size: cover;
  background-position: center;
  animation: heroZoom 18s ease-in-out infinite alternate;
}

.hero-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(
    135deg,
    rgba(23, 43, 77, 0.88),
    rgba(23, 43, 77, 0.58)
  );
}

.hero-content {
  position: relative;
  z-index: 2;
  max-width: 900px;
  padding: 80px 24px;
  animation: heroFadeIn 1.2s ease both;
}

.hero-eyebrow {
  display: inline-block;
  color: #E5C477;
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 3px;
  margin-bottom: 20px;
}

.hero-divider {
  width: 65px;
  height: 3px;
  background: #D6A638;
  margin: 0 auto 25px;
}

.home-hero h1 {
  font-size: clamp(42px, 5vw, 64px);
  line-height: 1.2;
  font-weight: 800;
  letter-spacing: 1px;
  margin-bottom: 22px;
}

.home-hero h1 span {
  display: block;
  white-space: nowrap;
  font-size: 0.72em;
  color: #E5C477;
}

.home-hero .hero-description {
  max-width: 650px;
  margin: 0 auto 12px;
  color: #FFFFFF;
  font-size: 17px;
  line-height: 1.7;
}

.hero-subtitle {
  color: #E4E8EF;
  font-size: 14px;
  line-height: 1.7;
  margin-bottom: 32px;
}

.hero-button {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  padding: 14px 25px;
  border-radius: 7px;
  background: #D6A638;
  color: #172B4D;
  text-decoration: none;
  font-size: 14px;
  font-weight: 700;
  transition: all 0.3s ease;
}

.hero-button:hover {
  background: #E8C36F;
  transform: translateY(-3px);
}

.hero-scroll {
  position: absolute;
  bottom: 22px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 2;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.hero-scroll span {
  width: 20px;
  height: 32px;
  border: 2px solid rgba(255, 255, 255, 0.7);
  border-radius: 15px;
  position: relative;
}

.hero-scroll span::after {
  content: '';
  position: absolute;
  top: 5px;
  left: 7px;
  width: 3px;
  height: 7px;
  background: #D6A638;
  border-radius: 3px;
  animation: scrollMove 1.5s infinite;
}

.hero-scroll p {
  font-size: 9px;
  letter-spacing: 2px;
  color: #FFFFFF;
}

@keyframes heroZoom {
  from { transform: scale(1); }
  to { transform: scale(1.08); }
}

@keyframes heroFadeIn {
  from {
    opacity: 0;
    transform: translateY(25px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes scrollMove {
  from {
    opacity: 1;
    transform: translateY(0);
  }
  to {
    opacity: 0;
    transform: translateY(10px);
  }
}

@media (max-width: 600px) {
  .home-hero {
    min-height: 540px;
  }

  .hero-eyebrow {
    font-size: 10px;
    letter-spacing: 2px;
  }

  .home-hero .hero-description {
    font-size: 14px;
  }

  .hero-subtitle {
    font-size: 12px;
  }
}


/* STATISTIK PMI */
.statistics {
  width: 100%;
  padding: 90px 0;
  background: #FFFFFF;
  box-sizing: border-box;
}

.statistics .section-heading {
  margin-bottom: 45px;
  text-align: center;
}

.statistics .section-heading > p {
  color: #B28A32;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 2px;
  margin-bottom: 12px;
}

.statistics .section-heading h2 {
  color: #172B4D;
  font-size: clamp(27px, 3vw, 36px);
  line-height: 1.3;
  margin: 0 0 12px;
}

.statistics .section-heading span {
  color: #718096;
  font-size: 14px;
  line-height: 1.7;
}

.statistic-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 25px;
}

.stat-card {
  min-height: 205px;
  padding: 28px 24px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  background: #FFFFFF;
  border: 1px solid #EAE7E0;
  border-radius: 12px;
  transition: all 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-6px);
  border-color: #D6A638;
  box-shadow: 0 14px 30px rgba(23, 43, 77, 0.09);
}

.stat-icon {
  width: 52px;
  height: 52px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 17px;
  border-radius: 12px;
  background: #F8F3E6;
  color: #B28A32;
}

.stat-icon.placement {
  background: #EAF0F7;
  color: #17365D;
}

.stat-icon.return {
  background: #F7F3EA;
  color: #B28A32;
}

.stat-icon.complaint {
  background: #FCEDEE;
  color: #B42332;
}

.stat-card p {
  margin: 0 0 10px;
  color: #596579;
  font-size: 14px;
  font-weight: 600;
}

.stat-card h3 {
  margin: 0 0 5px;
  color: #172B4D;
  font-size: 34px;
  font-weight: 800;
  line-height: 1.2;
}

.stat-card > span {
  color: #8792A2;
  font-size: 12px;
}

.statistic-detail {
  margin-top: 32px;
  padding: 0;
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  border-radius: 0;
  text-align: center;
}

.statistic-detail::before,
.statistic-detail::after {
  display: none !important;
  content: none !important;
}

.statistic-detail p {
  margin: 0 0 17px;
  padding: 0;
  color: #596579;
  font-size: 14px;
  line-height: 1.8;
  background: transparent !important;
}

.statistic-detail-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 13px 23px;
  color: #FFFFFF;
  background: #172B4D;
  border-radius: 7px;
  font-size: 14px;
  font-weight: 700;
  text-decoration: none;
  transition: all 0.3s ease;
}

.statistic-detail-button:hover {
  background: #D6A638;
  color: #172B4D;
  transform: translateY(-2px);
}

@media (max-width: 768px) {
  .statistics {
    padding: 65px 0;
  }

  .statistic-grid {
    grid-template-columns: 1fr;
    gap: 16px;
  }

  .stat-card {
    min-height: 180px;
  }

  .statistic-detail {
    padding: 20px 16px;
  }
}


/* LAYANAN KAMI */
.services-section {
  padding: 90px 0;
  background: #FFFFFF;
}

.services-section .section-heading {
  margin-bottom: 45px;
}

.services-section .section-heading > p {
  color: #B28A32;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 2px;
}

.services-section .section-heading h2 {
  color: #172B4D;
  font-size: clamp(27px, 3vw, 36px);
  margin: 12px 0;
}

.services-section .section-heading span {
  color: #718096;
  font-size: 14px;
}

/* SERVICES GRID */
.services-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 20px;
}

/* SERVICE CARD */
.service-card {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  padding: 26px 23px;
  background: #fff;
  border: 1px solid #e8e6e0;
  border-radius: 11px;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.service-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 10px 25px rgba(30, 45, 65, 0.07);
}

/* SERVICE ICON */
.service-icon {
  width: 44px;
  height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 18px;
  background: #f8f4e9;
  color: #a38650;
  border-radius: 10px;
  flex-shrink: 0;
}

.service-card h3 {
  margin: 0 0 10px;
  font-size: 16px;
  font-weight: 650;
  line-height: 1.45;
  color: #263b55;
}

.service-card p {
  margin: 0 0 20px;
  font-size: 12px;
  line-height: 1.8;
  color: #718096;
  flex-grow: 1;
}

.service-card a {
  margin-top: auto;
  font-size: 12px;
  font-weight: 600;
  color: #263b55;
  text-decoration: none;
  transition: color 0.2s ease;
}

.service-card a:hover {
  color: #a38650;
}

/* RESPONSIVE */
@media (max-width: 992px) {
  .services-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 576px) {
  .services-grid {
    grid-template-columns: 1fr;
    gap: 15px;
  }

  .service-card {
    padding: 22px;
  }
}

/* TENTANG KAMI */
.about-section {
  padding: 90px 0;
  background: #F8F6F1;
}

.about-content {
  display: grid;
  grid-template-columns: 1.2fr 0.8fr;
  align-items: center;
  gap: 70px;
}

.section-label {
  color: #B28A32;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 2px;
  margin-bottom: 14px;
}

.about-text h2 {
  color: #172B4D;
  font-size: clamp(27px, 3vw, 38px);
  line-height: 1.3;
  margin-bottom: 22px;
}

.about-text p:not(.section-label) {
  color: #596579;
  font-size: 15px;
  line-height: 1.9;
  margin-bottom: 14px;
  text-align: justify;
}

.about-decoration {
  position: relative;
  padding: 25px;
}

.about-accent {
  position: absolute;
  top: 0;
  right: 0;
  width: 75%;
  height: 75%;
  background: #D6A638;
  border-radius: 12px;
  opacity: 0.25;
}

.about-card {
  position: relative;
  z-index: 1;
  min-height: 260px;
  padding: 45px 35px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  background: #172B4D;
  color: #FFFFFF;
  border-radius: 12px;
  box-shadow: 0 15px 35px rgba(23, 43, 77, 0.15);
}

.about-card span {
  color: #E5C477;
  font-size: 14px;
  font-weight: 700;
  letter-spacing: 3px;
  margin-bottom: 12px;
}

.about-card h3 {
  font-size: 28px;
  margin-bottom: 14px;
}

.about-card p {
  color: #E4E8EF;
  font-size: 14px;
  line-height: 1.7;
}

@media (max-width: 768px) {
  .about-section {
    padding: 65px 0;
  }

  .about-content {
    grid-template-columns: 1fr;
    gap: 25px;
  }

  .about-decoration {
    padding: 15px;
  }
}

.filter-container {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  margin: 25px 0;
}

.filter-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 220px;
}

.filter-item label {
  font-size: 14px;
  font-weight: 600;
  color: #263445;
}

.filter-item select {
  padding: 12px;
  border: 1px solid #e8edf2;
  border-radius: 6px;
  background: white;
  color: #263445;
  font-size: 14px;
  cursor: pointer;
}

.filter-item select:focus {
  outline: 2px solid #b8dfd0;
  border-color: #14765b;
}

@media (max-width: 600px) {
  .filter-item {
    width: 100%;
  }
}

/* SCROLL REVEAL ANIMATION */
.scroll-reveal {
  opacity: 0;
  transform: translateY(35px);
  transition:
    opacity 0.8s ease,
    transform 0.8s ease;
}

.scroll-reveal.show {
  opacity: 1;
  transform: translateY(0);
}

/* Animasi bertahap pada kartu layanan */
.service-card:nth-child(2) {
  transition-delay: 0.15s;
}

.service-card:nth-child(3) {
  transition-delay: 0.3s;
}

/* Mengurangi animasi jika pengguna memilih reduced motion */
@media (prefers-reduced-motion: reduce) {
  .scroll-reveal,
  .service-card {
    transition: none;
    transform: none;
  }
}

/* SMK GO GLOBAL */
.smk-section {
  padding: 90px 0;
  background: #F8F6F1;
}

.smk-content {
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  align-items: center;
  gap: 70px;
}

.smk-text h2 {
  color: #172B4D;
  font-size: clamp(30px, 3vw, 40px);
  margin: 12px 0 22px;
}

.smk-text > p:not(.section-label) {
  color: #596579;
  font-size: 15px;
  line-height: 1.9;
  margin-bottom: 14px;
  text-align: justify;
}

.smk-button {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  margin-top: 15px;
  padding: 14px 24px;
  background: #172B4D;
  color: #FFFFFF;
  text-decoration: none;
  border-radius: 7px;
  font-size: 14px;
  font-weight: 700;
  transition: all 0.3s ease;
}

.smk-button:hover {
  background: #D6A638;
  color: #172B4D;
  transform: translateY(-3px);
}

.smk-visual {
  position: relative;
  padding: 25px;
}

.smk-visual::before {
  content: '';
  position: absolute;
  inset: 0 0 25px 25px;
  background: #D6A638;
  opacity: 0.25;
  border-radius: 12px;
}

.smk-visual-inner {
  position: relative;
  z-index: 1;
  min-height: 280px;
  padding: 40px 30px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  background: #172B4D;
  color: #FFFFFF;
  border-radius: 12px;
  box-shadow: 0 15px 35px rgba(23, 43, 77, 0.15);
}

.smk-visual-inner span {
  color: #E5C477;
  font-size: 22px;
  font-weight: 700;
  letter-spacing: 5px;
}

.smk-visual-inner h3 {
  font-size: clamp(32px, 4vw, 48px);
  font-weight: 800;
  letter-spacing: 2px;
  margin: 10px 0 15px;
}

.smk-visual-inner p {
  color: #E4E8EF;
  font-size: 13px;
  line-height: 1.7;
}

@media (max-width: 768px) {
  .smk-section {
    padding: 65px 0;
  }

  .smk-content {
    grid-template-columns: 1fr;
    gap: 30px;
  }

  .smk-visual {
    padding: 15px;
  }
}


/* ==============================
   FOOTER
================================ */


/* ==============================
   FOOTER UTAMA
================================ */

.home-footer {
  background: #172B4D;
  color: #FFFFFF;
  padding-top: 32px;
}

.footer-content {
  display: grid;
  grid-template-columns: 1.2fr 1.15fr 0.8fr 1.5fr 0.75fr;
  gap: 28px;
  align-items: start;
  padding-top: 20px;
  padding-bottom: 35px;
}

/* JUDUL KOLOM */
.footer-links h3,
.footer-website h3,
.footer-contact h3,
.footer-social h3 {
  color: #E5C477;
  font-size: 15px;
  font-weight: 700;
  margin: 0 0 17px;
}

/* ==============================
   IDENTITAS BP3MI
================================ */

.footer-brand-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 15px;
}

.footer-brand {
  transform: translateX(-30px);
}

.footer-logo {
  width: 62px;
  height: 62px;
  object-fit: contain;
  flex-shrink: 0;
}

.footer-brand-title h2 {
  margin: 0;
  color: #FFFFFF;
  font-size: 21px;
  font-weight: 700;
  letter-spacing: 1px;
}

.footer-brand-title h3 {
  margin: 4px 0 0;
  color: #D8B45A;
  font-size: 13px;
  font-weight: 500;
}

.footer-brand p {
  max-width: 300px;
  margin: 0;
  color: #D5DCE7;
  font-size: 13px;
  line-height: 1.8;
}

/* ==============================
   NAVIGASI
================================ */

.footer-links,
.footer-website {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 10px;
}

.footer-links a,
.footer-website a {
  color: #D5DCE7;
  font-size: 13px;
  line-height: 1.6;
  text-decoration: none;
  transition: color 0.2s ease;
}

.footer-links a:hover,
.footer-website a:hover {
  color: #E5C477;
}

/* ==============================
   INFORMASI KONTAK
================================ */

.footer-contact-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.footer-contact-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
}

.footer-contact-icon {
  width: 17px;
  height: 17px;
  min-width: 17px;
  color: #E5C477;
  margin-top: 2px;
}

.footer-contact-item a {
  color: #D5DCE7;
  font-size: 13px;
  line-height: 1.7;
  text-decoration: none;
  overflow-wrap: anywhere;
  transition: color 0.2s ease;
}

.footer-contact-item a:hover {
  color: #E5C477;
}

/* ==============================
   SOSIAL MEDIA
================================ */

.footer-social-list {
  display: flex;
  flex-direction: column;
  gap: 13px;
}

.footer-social-list a {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #DCE4ED;
  font-size: 13px;
  text-decoration: none;
  transition: color 0.2s ease;
}

.footer-social-icon {
  width: 18px;
  font-size: 17px;
  color: #D8B45A;
}

.footer-social-list a:hover {
  color: #E5C477;
}

/* ==============================
   FOOTER BOTTOM
================================ */

.footer-bottom {
  border-top: 1px solid rgba(255, 255, 255, 0.15);
  padding: 17px 20px;
  text-align: center;
}

.footer-bottom p {
  margin: 0;
  color: #BFC9D8;
  font-size: 12px;
  line-height: 1.7;
}

/* ==============================
   RESPONSIVE TABLET
================================ */

@media (max-width: 1100px) {
  .footer-content {
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 30px 35px;
  }

  .footer-brand p {
    max-width: 100%;
  }
}

/* ==============================
   RESPONSIVE MOBILE
================================ */

@media (max-width: 650px) {
  .home-footer {
    padding-top: 28px;
  }

  .footer-content {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 28px 20px;
    padding: 15px 20px 30px;
  }

  .footer-brand,
  .footer-contact {
    grid-column: 1 / -1;
  }

   .footer-brand {
    transform: translateX(0);
  }

  .footer-logo {
    width: 56px;
    height: 56px;
  }

  .footer-brand-title h2 {
    font-size: 20px;
  }

  .footer-brand p {
    max-width: 100%;
  }

  .footer-links h3,
  .footer-website h3,
  .footer-contact h3,
  .footer-social h3 {
    margin-bottom: 13px;
  }

  .footer-bottom {
    padding: 15px;
  }
}

/* LAYAR SANGAT KECIL */
@media (max-width: 380px) {
  .footer-content {
    grid-template-columns: 1fr;
  }

  .footer-brand,
  .footer-contact {
    grid-column: auto;
  }
}


</style>