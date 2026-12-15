<script setup>
import { ref, onMounted, computed } from 'vue'
import { Eye, Search, X } from '@lucide/vue'

import api from '../services/api'



const loading = ref(false)
const errorMessage = ref('')
const daftarKarir = ref([])

const pencarian = ref('')
// Filter Informasi Karir
const bulanPendaftaran = ref('')
const statusPendaftaranFilter = ref('Semua')

// Detail Karir
const karirTerpilih = ref(null)

const bukaDetailKarir = (karir) => {
  karirTerpilih.value = karir
}

const tutupDetailKarir = () => {
  karirTerpilih.value = null
}

const formatTanggalKarir = (tanggal) => {
  if (!tanggal) return 'Belum tersedia'

  return new Date(`${tanggal}T00:00:00`).toLocaleDateString('id-ID', {
    day: 'numeric',
    month: 'long',
    year: 'numeric'
  })
}


const daftarKarirTerfilter = computed(() => {
  const kataKunci = pencarian.value.toLowerCase().trim()

  return daftarKarir.value.filter((karir) => {
    // Filter nama dan deskripsi
    const cocokPencarian =
      !kataKunci ||
      karir.judul.toLowerCase().includes(kataKunci) ||
      karir.deskripsi.toLowerCase().includes(kataKunci)

    // Filter bulan pendaftaran berdasarkan tanggal mulai
    const cocokBulan =
      !bulanPendaftaran.value ||
      karir.tanggal_mulai?.startsWith(bulanPendaftaran.value)

    // Filter status pendaftaran
    const statusKarir =
      karir.status_pendaftaran || 'Informasi Belum Tersedia'

    const cocokStatus =
      statusPendaftaranFilter.value === 'Semua' ||
      statusKarir === statusPendaftaranFilter.value

    return cocokPencarian && cocokBulan && cocokStatus
  })
})

const ambilDaftarKarir = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('karir/')

    daftarKarir.value = Array.isArray(response.data)
      ? response.data
      : []

  } catch (error) {
    console.error('Gagal mengambil data Karir:', error)
    errorMessage.value = 'Informasi Karir gagal dimuat. Silakan coba kembali.'
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  ambilDaftarKarir()
})
</script>


<template>
  <main class="karir-public">
    <!-- Hero Karir -->
    <section class="karir-hero">
      <div class="karir-hero-content">
        <span class="hero-label">INFORMASI KARIR</span>
        <h1>Peluang Kerja Luar Negeri</h1>
        <p>
          Temukan informasi dan peluang kerja luar negeri melalui
          layanan resmi pemerintah Indonesia.
        </p>
      </div>
    </section>

    <!-- Daftar Informasi Karir -->
    <section class="karir-section">

      <!-- Header Section -->
      <div class="karir-section-header">
        <div>
          <span class="section-label">PELUANG KERJA</span>
          <h2>Informasi Karir</h2>
          <p>
            Jelajahi informasi peluang kerja yang tersedia.
          </p>
        </div>
      </div>

      <!-- Filter Informasi Karir -->
      <div class="filter-informasi-karir">
        <!-- Pencarian Lowongan -->
        <div class="filter-karir-group">
          <label for="cari-karir">Cari Nama Lowongan</label>

          <div class="input-pencarian-karir">
            <Search :size="17" />

            <input
              id="cari-karir"
              v-model="pencarian"
              type="text"
              placeholder="Masukkan nama lowongan..."
            />
          </div>
        </div>

        <!-- Filter Bulan Pendaftaran -->
        <div class="filter-karir-group">
          <label for="bulan-karir">Bulan Pendaftaran</label>

          <input
            id="bulan-karir"
            v-model="bulanPendaftaran"
            type="month"
          />
        </div>

        <!-- Filter Status Pendaftaran -->
        <div class="filter-karir-group">
          <label for="status-karir-filter">Status Pendaftaran</label>

          <select
            id="status-karir-filter"
            v-model="statusPendaftaranFilter"
          >
            <option value="Semua">Semua Status</option>
            <option value="Belum Dibuka">Belum Dibuka</option>
            <option value="Pendaftaran Dibuka">Pendaftaran Dibuka</option>
            <option value="Pendaftaran Ditutup">Pendaftaran Ditutup</option>
            <option value="Informasi Belum Tersedia">
              Informasi Belum Tersedia
            </option>
          </select>
        </div>

        <!-- Tombol Reset -->
        <button
          type="button"
          class="tombol-reset-filter"
          @click="
            pencarian = '';
            bulanPendaftaran = '';
            statusPendaftaranFilter = 'Semua'
          "
        >
          <X :size="15" />
          Reset
        </button>
      </div>

      <!-- Loading -->
      <div v-if="loading" class="karir-state">
        Memuat informasi Karir...
      </div>

      <!-- Error -->
      <div v-else-if="errorMessage" class="karir-state error">
        {{ errorMessage }}
      </div>

      <!-- Data Karir Kosong -->
      <div v-else-if="daftarKarir.length === 0" class="karir-state">
        Belum ada informasi Karir yang tersedia saat ini.
      </div>

      <!-- Daftar Kartu Karir -->
      <div
        v-else-if="daftarKarirTerfilter.length > 0"
        class="karir-grid"
      >
        <article
          v-for="karir in daftarKarirTerfilter"
          :key="karir.id"
          class="karir-card"
        >
          <div class="karir-card-icon">
            <span>↗</span>
          </div>

          <h3>{{ karir.judul }}</h3>

          <p>{{ karir.deskripsi }}</p>

          <!-- Status Pendaftaran -->
          <span
            class="status-karir"
            :class="{
              'status-dibuka': karir.status_pendaftaran === 'Pendaftaran Dibuka',
              'status-ditutup': karir.status_pendaftaran === 'Pendaftaran Ditutup',
              'status-belum-dibuka': karir.status_pendaftaran === 'Belum Dibuka',
              'status-belum-tersedia': karir.status_pendaftaran === 'Informasi Belum Tersedia'
            }"
          >
            {{ karir.status_pendaftaran || 'Informasi Belum Tersedia' }}
          </span>

          <!-- Tombol Detail -->
          <button
            type="button"
            class="tombol-detail"
            @click="bukaDetailKarir(karir)"
          >
            <Eye :size="14" />
            Lihat Detail
          </button>
        </article>
      </div>

      <!-- Hasil Filter Tidak Ditemukan -->
      <div v-else class="karir-state">
        Informasi karir yang Anda cari tidak ditemukan.
      </div>

    </section>

    <!-- Modal Detail Karir -->
    <div
      v-if="karirTerpilih"
      class="modal-karir-overlay"
      @click.self="tutupDetailKarir"
    >
      <div class="modal-karir">

        <!-- Header Modal -->
        <div class="modal-karir-header">
          <div>
            <span class="section-label">INFORMASI LOWONGAN</span>
            <h2>{{ karirTerpilih.judul }}</h2>
          </div>

          <button
            type="button"
            class="modal-karir-close"
            @click="tutupDetailKarir"
          >
            ×
          </button>
        </div>

        <!-- Isi Modal -->
        <div class="modal-karir-body">

          <!-- Status Pendaftaran -->
          <div class="detail-status">
            <span class="detail-label">Status Pendaftaran</span>

            <span
              class="status-karir"
              :class="{
                'status-dibuka': karirTerpilih.status_pendaftaran === 'Pendaftaran Dibuka',
                'status-ditutup': karirTerpilih.status_pendaftaran === 'Pendaftaran Ditutup',
                'status-belum-dibuka': karirTerpilih.status_pendaftaran === 'Belum Dibuka',
                'status-belum-tersedia': karirTerpilih.status_pendaftaran === 'Informasi Belum Tersedia'
              }"
            >
              {{ karirTerpilih.status_pendaftaran || 'Informasi Belum Tersedia' }}
            </span>
          </div>

          <!-- Deskripsi Lowongan -->
          <div class="detail-item">
            <h4>Deskripsi Lowongan</h4>
            <p>
              {{ karirTerpilih.deskripsi || 'Deskripsi belum tersedia.' }}
            </p>
          </div>

          <!-- Periode Pendaftaran -->
          <div class="detail-item">
            <h4>Periode Pendaftaran</h4>

            <div class="detail-periode">
              <div>
                <span>Mulai Pendaftaran</span>
                <p>
                  {{ formatTanggalKarir(karirTerpilih.tanggal_mulai) }}
                </p>
              </div>

              <div>
                <span>Akhir Pendaftaran</span>
                <p>
                  {{ formatTanggalKarir(karirTerpilih.tanggal_selesai) }}
                </p>
              </div>
            </div>
          </div>

          <!-- Persyaratan -->
          <div class="detail-item">
            <h4>Persyaratan</h4>
            <p class="detail-persyaratan">
              {{ karirTerpilih.persyaratan || 'Persyaratan belum tersedia.' }}
            </p>
          </div>

        </div>

        <!-- Footer Modal -->
        <div class="modal-karir-footer">
          <button
            type="button"
            class="btn-modal-tutup"
            @click="tutupDetailKarir"
          >
            Tutup
          </button>

          <a
            v-if="karirTerpilih.tautan_lowongan"
            :href="karirTerpilih.tautan_lowongan"
            target="_blank"
            rel="noopener noreferrer"
            class="btn-modal-lowongan"
          >
            Lihat Lowongan
            <span>→</span>
          </a>
        </div>

      </div>
    </div>

  </main>
</template>



<style scoped>
/* ========================================
   HALAMAN UTAMA
======================================== */
.karir-public {
  min-height: 100vh;
  background: #f8f7f3;
  color: #263445;
}

/* ========================================
   HERO SECTION
======================================== */
.karir-hero {
  position: relative;
  overflow: hidden;
  padding: 85px 30px;
  background: #17365d;
}

.karir-hero::after {
  content: '';
  position: absolute;
  top: -100px;
  right: 10%;
  width: 280px;
  height: 280px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 50%;
}

.karir-hero-content {
  position: relative;
  z-index: 1;
  max-width: 1150px;
  margin: 0 auto;
}

.hero-label,
.section-label {
  display: inline-block;
  margin-bottom: 15px;
  color: #d6a638;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 1.5px;
}

.karir-hero h1 {
  margin: 0 0 16px;
  color: #ffffff;
  font-size: 38px;
  font-weight: 700;
}

.karir-hero p {
  max-width: 650px;
  margin: 0;
  color: #e1e8f0;
  font-size: 16px;
  line-height: 1.8;
}

/* ========================================
   SECTION INFORMASI KARIR
======================================== */
.karir-section {
  max-width: 1150px;
  margin: 0 auto;
  padding: 65px 30px 85px;
}

.karir-section-header {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  width: 100%;
  margin-bottom: 25px;
}

.karir-section h2 {
  margin: 0 0 10px;
  color: #17365d;
  font-size: 27px;
}

.karir-section-header p {
  max-width: 600px;
  margin: 0;
  color: #778394;
  font-size: 14px;
  line-height: 1.6;
}

/* ========================================
   FILTER INFORMASI KARIR
======================================== */
.filter-informasi-karir {
  display: grid;
  grid-template-columns: 1.5fr 1fr 1fr auto;
  align-items: end;
  gap: 14px;
  margin-bottom: 25px;
  padding: 20px;
  background: #ffffff;
  border: 1px solid #e8ecf1;
  border-radius: 10px;
}

.filter-karir-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 0;
}

.filter-karir-group label {
  color: #334155;
  font-size: 12px;
  font-weight: 600;
}

.filter-karir-group input,
.filter-karir-group select {
  box-sizing: border-box;
  width: 100%;
  min-width: 0;
  height: 42px;
  padding: 10px 12px;
  color: #263445;
  background: #ffffff;
  border: 1px solid #dce3eb;
  border-radius: 8px;
  outline: none;
  font-family: inherit;
  font-size: 13px;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.filter-karir-group input:focus,
.filter-karir-group select:focus {
  border-color: #d8b45a;
  box-shadow: 0 0 0 3px rgba(216, 180, 90, 0.15);
}

.filter-karir-group input::placeholder {
  color: #94a3b8;
}

/* Input Pencarian */
.input-pencarian-karir {
  position: relative;
  display: flex;
  align-items: center;
}

.input-pencarian-karir svg {
  position: absolute;
  left: 12px;
  color: #94a3b8;
  pointer-events: none;
}

.input-pencarian-karir input {
  padding-left: 38px;
}

/* Tombol Reset */
.tombol-reset-filter {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  height: 42px;
  padding: 0 15px;
  color: #17365d;
  background: #ffffff;
  border: 1px solid #dce3eb;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.tombol-reset-filter:hover {
  color: #ffffff;
  background: #17365d;
  border-color: #17365d;
}

/* ========================================
   DAFTAR KARTU KARIR
======================================== */
.karir-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 22px;
}

.karir-card {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  padding: 27px;
  background: #ffffff;
  border: 1px solid #e8ecf1;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(23, 54, 93, 0.05);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.karir-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 9px 24px rgba(23, 54, 93, 0.09);
}

/* Ikon Kartu */
.karir-card-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  margin-bottom: 20px;
  color: #b58a28;
  background: #f5f0e3;
  border-radius: 11px;
  font-size: 22px;
}

.karir-card h3 {
  margin: 0 0 12px;
  color: #17365d;
  font-size: 19px;
  line-height: 1.5;
}

.karir-card p {
  flex: 1;
  margin: 0 0 25px;
  color: #687587;
  font-size: 14px;
  line-height: 1.8;
  white-space: pre-line;
}

/* Tombol Detail */
.tombol-detail {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 9px 12px;
  color: #ffffff;
  background: #1d3553;
  border: none;
  border-radius: 7px;
  font-size: 12px;
  cursor: pointer;
  transition: background 0.2s ease;
}

.tombol-detail:hover {
  background: #304d70;
}

/* ========================================
   STATUS PENDAFTARAN
======================================== */
.status-karir {
  display: inline-flex;
  align-items: center;
  margin-bottom: 20px;
  padding: 6px 11px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 600;
}

.status-dibuka {
  color: #21834a;
  background: #e8f6ed;
}

.status-ditutup {
  color: #c0392b;
  background: #fdecec;
}

.status-belum-dibuka {
  color: #2863a5;
  background: #eaf2fc;
}

.status-belum-tersedia {
  color: #687587;
  background: #f0f1f3;
}

/* ========================================
   LOADING, ERROR, DAN EMPTY STATE
======================================== */
.karir-state {
  padding: 35px 20px;
  color: #778394;
  background: #ffffff;
  border: 1px solid #e8ecf1;
  border-radius: 10px;
  font-size: 14px;
  text-align: center;
}

.karir-state.error {
  color: #b42318;
}

/* ========================================
   MODAL DETAIL KARIR
======================================== */
.modal-karir-overlay {
  position: fixed;
  inset: 0;
  z-index: 9999;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  background: rgba(15, 30, 48, 0.65);
  overflow-y: auto;
}

.modal-karir {
  display: flex;
  flex-direction: column;
  width: 100%;
  max-width: 650px;
  max-height: 90vh;
  background: #ffffff;
  border-radius: 14px;
  box-shadow: 0 15px 45px rgba(0, 0, 0, 0.2);
  overflow: hidden;
}

/* Header Modal */
.modal-karir-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 20px;
  padding: 25px 28px;
  border-bottom: 1px solid #edf0f3;
}

.modal-karir-header .section-label {
  margin-bottom: 9px;
}

.modal-karir-header h2 {
  margin: 0;
  color: #17365d;
  font-size: 21px;
  line-height: 1.5;
}

.modal-karir-close {
  flex-shrink: 0;
  width: 34px;
  height: 34px;
  color: #526174;
  background: #f1f3f5;
  border: none;
  border-radius: 8px;
  font-size: 24px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.modal-karir-close:hover {
  color: #17365d;
  background: #f5f0e3;
}

/* Isi Modal */
.modal-karir-body {
  padding: 25px 28px;
  overflow-y: auto;
}

.detail-status {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 25px;
}

.detail-label {
  color: #687587;
  font-size: 13px;
  font-weight: 600;
}

.detail-status .status-karir {
  margin-bottom: 0;
}

.detail-item {
  margin-bottom: 24px;
}

.detail-item h4 {
  margin: 0 0 10px;
  color: #17365d;
  font-size: 14px;
}

.detail-item > p {
  margin: 0;
  color: #687587;
  font-size: 13px;
  line-height: 1.8;
}

/* Periode Pendaftaran */
.detail-periode {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 15px;
}

.detail-periode > div {
  padding: 14px;
  background: #f8f7f3;
  border: 1px solid #ece8dc;
  border-radius: 9px;
}

.detail-periode span {
  color: #8793a2;
  font-size: 11px;
}

.detail-periode p {
  margin: 7px 0 0;
  color: #17365d;
  font-size: 13px;
  font-weight: 600;
}

.detail-persyaratan {
  white-space: pre-line;
}

/* Footer Modal */
.modal-karir-footer {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 10px;
  padding: 18px 28px;
  border-top: 1px solid #edf0f3;
}

.btn-modal-tutup {
  padding: 10px 17px;
  color: #526174;
  background: #f1f3f5;
  border: none;
  border-radius: 7px;
  font-size: 13px;
  cursor: pointer;
  transition: background 0.2s ease;
}

.btn-modal-tutup:hover {
  background: #e5e9ee;
}

.btn-modal-lowongan {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 10px 17px;
  color: #ffffff;
  background: #17365d;
  border-radius: 7px;
  font-size: 13px;
  font-weight: 600;
  text-decoration: none;
  transition: background 0.2s ease;
}

.btn-modal-lowongan:hover {
  background: #304d70;
}

/* ========================================
   RESPONSIVE TABLET
======================================== */
@media (max-width: 900px) {
  .filter-informasi-karir {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .tombol-reset-filter {
    width: fit-content;
  }
}

/* ========================================
   RESPONSIVE MOBILE
======================================== */
@media (max-width: 600px) {
  .karir-hero {
    padding: 65px 22px;
  }

  .karir-hero h1 {
    font-size: 29px;
  }

  .karir-hero p {
    font-size: 14px;
  }

  .karir-section {
    padding: 45px 20px 60px;
  }

  .karir-section h2 {
    font-size: 23px;
  }

  /* Filter */
  .filter-informasi-karir {
    grid-template-columns: 1fr;
    gap: 13px;
    padding: 16px;
  }

  .tombol-reset-filter {
    width: 100%;
  }

  /* Kartu Karir */
  .karir-grid {
    grid-template-columns: 1fr;
    gap: 16px;
  }

  .karir-card {
    padding: 22px;
  }

  /* Modal */
  .modal-karir-overlay {
    padding: 12px;
  }

  .modal-karir {
    max-height: 94vh;
  }

  .modal-karir-header,
  .modal-karir-body {
    padding: 20px;
  }

  .modal-karir-header h2 {
    font-size: 18px;
  }

  .detail-periode {
    grid-template-columns: 1fr;
  }

  .modal-karir-footer {
    flex-wrap: wrap;
    padding: 15px 20px;
  }
}
</style>
