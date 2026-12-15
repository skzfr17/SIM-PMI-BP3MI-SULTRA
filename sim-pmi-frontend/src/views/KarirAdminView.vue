<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const loading = ref(false)
const menyimpan = ref(false)

const errorMessage = ref('')
const successMessage = ref('')
const formError = ref('')

const idPengaturan = ref(null)

const pengaturanKarir = ref([])

const karirDipilih = ref(null)

const tampilkanForm = ref(false)
const tampilkanDetail = ref(false)
const modeForm = ref('tambah')

const form = ref({
  judul: '',
  deskripsi: '',
  tanggal_mulai: '',
  tanggal_selesai: '',
  persyaratan: '',
  tautan_lowongan: '',
  status_aktif: true,
})


const ambilPengaturanKarir = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('admin/karir/')

    pengaturanKarir.value = Array.isArray(response.data)
      ? response.data
      : []

  } catch (error) {
    console.error('Gagal mengambil pengaturan Karir:', error)

    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login telah berakhir. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki izin untuk mengakses pengaturan Karir.'
    } else {
      errorMessage.value = 'Gagal mengambil daftar Karir.'
    }
  } finally {
    loading.value = false
  }
}


const simpanPengaturanKarir = async () => {
  formError.value = ''
  successMessage.value = ''
  errorMessage.value = ''

  if (!form.value.judul.trim()) {
    formError.value = 'Judul halaman wajib diisi.'
    return
  }

  if (!form.value.deskripsi.trim()) {
    formError.value = 'Deskripsi halaman wajib diisi.'
    return
  }

  if (!form.value.tautan_lowongan.trim()) {
    formError.value = 'Tautan lowongan kerja wajib diisi.'
    return
  }

  if (
  form.value.tanggal_mulai &&
  form.value.tanggal_selesai &&
  form.value.tanggal_selesai < form.value.tanggal_mulai
) {
  formError.value = 'Tanggal akhir pendaftaran tidak boleh lebih awal dari tanggal mulai.'
  return
}

  menyimpan.value = true

  try {
    if (modeForm.value === 'edit' && idPengaturan.value) {
      await api.patch(
        `admin/karir/${idPengaturan.value}/`,
        form.value
      )
    } else {
      await api.post('admin/karir/', form.value)
    }

    await ambilPengaturanKarir()

    tampilkanForm.value = false
    tampilkanDetail.value = false

    successMessage.value = modeForm.value === 'edit'
      ? 'Informasi Karir berhasil diperbarui.'
      : 'Informasi Karir berhasil ditambahkan.'

    modeForm.value = 'tambah'
    idPengaturan.value = null

  } catch (error) {
    console.error('Gagal menyimpan pengaturan Karir:', error)
    console.log('Detail kesalahan:', error.response?.data)

    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login telah berakhir. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki izin untuk mengubah pengaturan Karir.'
    } else {
      errorMessage.value = 'Gagal menyimpan pengaturan Karir.'
    }
  } finally {
    menyimpan.value = false
  }
}

const tambahKarir = () => {
  modeForm.value = 'tambah'
  idPengaturan.value = null
  karirDipilih.value = null

  form.value = {
    judul: '',
    deskripsi: '',
    tanggal_mulai: '',
    tanggal_selesai: '',
    persyaratan: '',
    tautan_lowongan: '',
    status_aktif: true,
  }
  formError.value = ''
  errorMessage.value = ''
  successMessage.value = ''

  tampilkanDetail.value = false
  tampilkanForm.value = true
}

const detailKarir = (karir) => {
  if (!karir) return

  karirDipilih.value = karir
  idPengaturan.value = karir.id

  tampilkanForm.value = false
  tampilkanDetail.value = true

  successMessage.value = ''
  formError.value = ''
  errorMessage.value = ''
}

const editKarir = (karir) => {
  if (!karir) return

  modeForm.value = 'edit'
  idPengaturan.value = karir.id

  form.value = {
  judul: karir.judul || '',
  deskripsi: karir.deskripsi || '',
  tanggal_mulai: karir.tanggal_mulai || '',
  tanggal_selesai: karir.tanggal_selesai || '',
  persyaratan: karir.persyaratan || '',
  tautan_lowongan: karir.tautan_lowongan || '',
  status_aktif: karir.status_aktif,
}

  tampilkanDetail.value = false
  tampilkanForm.value = true

  formError.value = ''
  errorMessage.value = ''
  successMessage.value = ''
}

const hapusKarir = async (karir) => {
  if (!karir?.id) return

  const konfirmasi = window.confirm(
    `Apakah Anda yakin ingin menghapus data Karir "${karir.judul}"?`
  )

  if (!konfirmasi) return

  errorMessage.value = ''
  successMessage.value = ''

  try {
    await api.delete(`admin/karir/${karir.id}/`)

    await ambilPengaturanKarir()

    karirDipilih.value = null
    idPengaturan.value = null
    tampilkanForm.value = false
    tampilkanDetail.value = false

    successMessage.value = 'Data Karir berhasil dihapus.'

  } catch (error) {
    console.error('Gagal menghapus data Karir:', error)

    if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki izin untuk menghapus Karir.'
    } else if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login telah berakhir. Silakan login kembali.'
    } else {
      errorMessage.value = 'Data Karir gagal dihapus. Silakan coba kembali.'
    }
  }
}

const batalFormKarir = () => {
  tampilkanForm.value = false
  karirDipilih.value = null
  idPengaturan.value = null
  modeForm.value = 'tambah'
  formError.value = ''
}

onMounted(() => {
  ambilPengaturanKarir()
})
</script>



<template>
  <main class="karir-container">
    <!-- Header Halaman -->
    <header class="page-header">
      <div>
        <h1>Manajemen Karir</h1>
        <p>
          Kelola informasi dan tautan lowongan kerja luar negeri
          BP3MI Sulawesi Tenggara.
        </p>
      </div>

      <button
        type="button"
        class="btn-back"
        @click="$router.push('/dashboard')"
      >
        ← Kembali ke Dashboard
      </button>
    </header>

    <!-- Daftar Karir -->
    <section class="content-card">
      <div class="section-header">
        <div>
          <h2>Daftar Karir</h2>
          <p>
            Daftar pengaturan informasi lowongan kerja pada halaman publik.
          </p>
        </div>

        <button
          type="button"
          class="btn-primary"
          @click="tambahKarir"
          :disabled="loading"
        >
          + Tambah Karir
        </button>
      </div>
    </section>

    <!-- Notifikasi -->
    <div v-if="successMessage" class="alert alert-success">
      {{ successMessage }}
    </div>

    <div v-if="errorMessage" class="alert alert-error">
      {{ errorMessage }}
    </div>

    <!-- Form Tambah / Edit -->
    <section
      v-if="tampilkanForm"
      class="content-card form-card"
    >
      
<div class="section-header">
  <div>
    <h2>
      {{ modeForm === 'edit' ? 'Formulir Edit Karir' : 'Formulir Tambah Karir' }}
    </h2>
    <p>Lengkapi informasi halaman Karir.</p>
  </div>

  <button
    type="button"
    class="btn-close-form"
    @click="batalFormKarir"
    :disabled="menyimpan"
    aria-label="Tutup formulir"
  >
    &times;
  </button>
</div>


      <!-- Form lama akan kita pindahkan ke sini pada langkah berikutnya -->

<form @submit.prevent="simpanPengaturanKarir" class="karir-form" novalidate>
  <div class="form-grid">

    <div class="form-group full-width">
      <label>Judul Halaman</label>
      <input
        v-model="form.judul"
        type="text"
        placeholder="Masukkan judul halaman Karir"
      >
    </div>

    <div class="form-group full-width">
      <label>Deskripsi</label>
      <textarea
        v-model="form.deskripsi"
        rows="4"
        placeholder="Masukkan deskripsi informasi Karir"
      ></textarea>
    </div>


<!-- PERIODE PENDAFTARAN -->
<div class="form-group">
  <label>Tanggal Mulai Pendaftaran</label>
  <input
    v-model="form.tanggal_mulai"
    type="date"
  >
</div>

<div class="form-group">
  <label>Tanggal Akhir Pendaftaran</label>
  <input
    v-model="form.tanggal_selesai"
    type="date"
  >
</div>

<!-- PERSYARATAN -->
<div class="form-group full-width">
  <label>Persyaratan Lowongan</label>
  <textarea
    v-model="form.persyaratan"
    rows="5"
    placeholder="Tuliskan persyaratan, satu persyaratan dalam setiap baris..."
  ></textarea>
  <small>
    Pisahkan setiap persyaratan dengan menekan Enter.
  </small>
</div>


    <div class="form-group">
      <label>Tautan Lowongan Kerja</label>
      <input
        v-model="form.tautan_lowongan"
        type="url"
        placeholder="https://..."
      >
    </div>

    <div class="form-group">
      <label>Status Publikasi</label>
      <select v-model="form.status_aktif">
        <option :value="false">Draft</option>
        <option :value="true">Publish</option>
      </select>
    </div>

  </div>

  <p v-if="formError" class="form-error">
    {{ formError }}
  </p>

  <div class="form-actions">
    <button type="submit" class="btn-primary" :disabled="menyimpan">
      {{ menyimpan ? 'Menyimpan...' : 'Simpan Karir' }}
    </button>

    <button
  type="button"
  class="btn-secondary"
  @click="batalFormKarir"
  :disabled="menyimpan"
>
  Batal
</button>
  </div>
</form>

    </section>

    <!-- Modal Detail Karir -->
<div
  v-if="tampilkanDetail"
  class="modal-overlay"
  @click.self="tampilkanDetail = false"
>
  <section class="modal-content">
    <div class="modal-header">
      <div>
        <h2>Detail Informasi Karir</h2>
        <p>Informasi pengaturan halaman Karir.</p>
      </div>

      <button
        type="button"
        class="btn-close"
        @click="tampilkanDetail = false"
      >
        &times;
      </button>
    </div>

    <div v-if="karirDipilih" class="detail-content">
      <div class="detail-item">
        <label>Judul Halaman</label>
        <p>{{ karirDipilih.judul }}</p>
      </div>

      <div class="detail-item">
        <label>Deskripsi</label>
        <p>{{ karirDipilih.deskripsi }}</p>
      </div>

      <div class="detail-item">
        <label>Tautan Lowongan Kerja</label>
        <a
          :href="karirDipilih.tautan_lowongan"
          target="_blank"
          rel="noopener noreferrer"
        >
          {{ karirDipilih.tautan_lowongan }}
        </a>
      </div>

      <div class="detail-item">
        <label>Status Publikasi</label>
        <span
          :class="[
            'status-badge',
            karirDipilih.status_aktif
              ? 'status-published'
              : 'status-draft'
          ]"
        >
          {{karirDipilih.status_aktif ? 'Publish' : 'Draft' }}
        </span>
      </div>

      <div class="detail-actions">
        <button
          type="button"
          class="btn-edit"
          @click="editKarir(karirDipilih)"
        >
          Edit Karir
        </button>
      </div>
    </div>
  

  </section>


<div class="detail-item">
  <label>Periode Pendaftaran</label>
  <p>
    {{ karirDipilih.tanggal_mulai || 'Belum ditentukan' }}
    -
    {{ karirDipilih.tanggal_selesai || 'Belum ditentukan' }}
  </p>
</div>

<div class="detail-item">
  <label>Persyaratan Lowongan</label>
  <p class="detail-persyaratan">
    {{ karirDipilih.persyaratan || 'Belum ada persyaratan.' }}
  </p>
</div>

</div>

<!-- Tabel Karir -->
<p v-if="loading" class="loading-state">
  Memuat data Karir...
</p>

<div
  v-else-if="!tampilkanForm && !tampilkanDetail && pengaturanKarir.length > 0"
  class="table-wrapper"
>
  <table class="karir-table">
    <thead>
      <tr>
        <th>No.</th>
        <th>Judul Halaman</th>
        <th>Tautan Lowongan</th>
        <th>Status</th>
        <th>Aksi</th>
      </tr>
    </thead>

    <tbody>
      <tr v-for="(karir, index) in pengaturanKarir" :key="karir.id">
        <td>{{ index + 1 }}</td>

        <td class="judul-karir">
          {{ karir.judul }}
        </td>

        <td>
          <a
            :href="karir.tautan_lowongan"
            target="_blank"
            rel="noopener noreferrer"
            class="link-karir"
          >
            Lihat Tautan
          </a>
        </td>

        <td>
          <span
            :class="[
              'status-badge',
              karir.status_aktif ? 'status-published' : 'status-draft'
            ]"
          >
            {{ karir.status_aktif ? 'Publish' : 'Draft' }}
          </span>
        </td>

        <td>
          <div class="action-buttons">
            <button
              type="button"
              class="btn-detail"
              @click="detailKarir(karir)"
            >
              Detail
            </button>

            <button
              type="button"
              class="btn-edit"
              @click="editKarir(karir)"
            >
              Edit
            </button>

            <button
              type="button"
              class="btn-delete"
              @click="hapusKarir(karir)"
            >
              Hapus
            </button>
          </div>
        </td>
      </tr>
    </tbody>
  </table>
</div>

<p
  v-else-if="!loading && !tampilkanForm && !tampilkanDetail"
  class="empty-state"
>
  Belum ada data Karir.
</p>
  </main>
</template>



<style scoped>
.karir-admin {
  padding: 24px;
  color: #263449;
}

.page-header {
  margin-bottom: 24px;
}

.page-header h1 {
  margin: 0 0 8px;
  color: #ffffff;
  font-size: 24px;
  font-weight: 700;
}

.page-header p {
  margin: 0;
  color: #718096;
  font-size: 14px;
  line-height: 1.6;
}

/* ==============================
   FORMULIR KARIR
============================== */

.form-card {
  margin-top: 20px;
}

.karir-form {
  width: 100%;
  margin-top: 24px;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  column-gap: 28px;
  row-gap: 24px;
  align-items: start;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 7px;
  min-width: 0;
  width: 100%;
  margin: 0;
}

.form-group.full-width {
  grid-column: 1 / -1;
}

.form-group label {
  color: #263445;
  font-size: 13px;
  font-weight: 600;
  letter-spacing: 0.1px;
}

.form-group input,
.form-group select,
.form-group textarea {
  display: block;
  width: 100%;
  min-width: 0;
  min-height: 44px;
  padding: 11px 13px;
  box-sizing: border-box;
  border: 1px solid #d5dce5;
  border-radius: 7px;
  background: #fff;
  color: #263445;
  font-family: inherit;
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.form-group textarea {
  min-height: 120px;
  resize: vertical;
  line-height: 1.6;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  border-color: #17365d;
  box-shadow: 0 0 0 3px rgba(23, 54, 93, 0.1);
}

/* Tombol Formulir */

.form-actions {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 25px;
  padding-top: 20px;
  border-top: 1px solid #edf0f4;
}

.form-actions button {
  min-width: 120px;
  min-height: 40px;
  padding: 10px 20px;
  border: none;
  border-radius: 7px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s ease;
}

.form-actions .btn-primary {
  background: #17365d;
  color: #fff;
}

.form-actions .btn-primary:hover {
  background: #102744;
}

.form-actions .btn-secondary {
  background: #e9edf2;
  color: #465365;
}

.form-actions .btn-secondary:hover {
  background: #f1f3f6;
  color: #465365;
  box-shadow: none;
}

.form-actions button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.header-info {
  flex: 1;
}

.status-badge {
  display: inline-flex;
  align-items: center;
  width: fit-content;
  padding: 5px 10px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  line-height: 1.2;
  white-space: nowrap;
}

.status-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: currentColor;
}

.status-badge {
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  white-space: nowrap;
}

.status-badge.published {
  color: #23734b;
  background: #e8f5ed;
}

.status-badge.draft {
  color: #9a5b25;
  background: #fff3e5;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 22px;
}

.form-group > label,
.status-group > div > label {
  color: #34445c;
  font-size: 14px;
  font-weight: 600;
}

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 12px 14px;
  border: 1px solid #dce2ea;
  border-radius: 8px;
  outline: none;
  color: #263449;
  background: #ffffff;
  font-family: inherit;
  font-size: 14px;
  transition: border-color 0.2s, box-shadow 0.2s;
}

.form-group input:focus,
.form-group textarea:focus,
.form-group select:focus {
  border-color: #253e63;
  box-shadow: 0 0 0 3px rgba(37, 62, 99, 0.08);
}

.form-group small,
.status-group small {
  color: #8792a2;
  font-size: 12px;
  line-height: 1.5;
}

.form-group select {
  width: 100%;
  padding: 12px 14px;
  border: 1px solid #d7dce3;
  border-radius: 8px;
  background-color: #fff;
  color: #263445;
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s ease;
}

.form-group select:focus {
  border-color: #1d3557;
}

.status-group {
  flex-direction: row;
  align-items: center;
  justify-content: space-between;
  padding: 16px;
  background: #f8f9fb;
  border: 1px solid #edf0f4;
  border-radius: 8px;
}

.status-group > div {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.switch {
  position: relative;
  display: inline-block;
  width: 44px;
  height: 24px;
  flex-shrink: 0;
}

.switch input {
  width: 0;
  height: 0;
  opacity: 0;
}

.slider {
  position: absolute;
  inset: 0;
  cursor: pointer;
  background: #cbd2dc;
  border-radius: 24px;
  transition: 0.2s;
}

.slider::before {
  position: absolute;
  content: '';
  width: 18px;
  height: 18px;
  left: 3px;
  bottom: 3px;
  background: #ffffff;
  border-radius: 50%;
  transition: 0.2s;
}

.switch input:checked + .slider {
  background: #253e63;
}

.switch input:checked + .slider::before {
  transform: translateX(20px);
}

.switch input:focus-visible + .slider {
  outline: 3px solid rgba(37, 62, 99, 0.2);
  outline-offset: 2px;
}

.form-error {
  margin: 0 0 16px;
  color: #c0392b;
  font-size: 13px;
}

.alert {
  padding: 12px 14px;
  margin-bottom: 20px;
  border-radius: 8px;
  font-size: 13px;
}

.alert.success {
  color: #23734b;
  background: #e8f5ed;
  border: 1px solid #cce8d6;
}

.alert.error {
  color: #b42318;
  background: #fef0ef;
  border: 1px solid #f5d0cc;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  padding-top: 8px;
}

.form-actions button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 170px;
  padding: 12px 22px;
  color: #ffffff;
  background: #253e63;
  border: 1px solid #253e63;
  border-radius: 8px;
  font-family: inherit;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.form-actions button:hover:not(:disabled) {
  background: #1a2e4b;
  border-color: #1a2e4b;
  box-shadow: 0 3px 8px rgba(26, 46, 75, 0.18);
  transform: translateY(-1px);
}

.form-actions button:active:not(:disabled) {
  transform: translateY(0);
  box-shadow: none;
}

.loading-state {
  padding: 40px 20px;
  color: #718096;
  text-align: center;
  background: #ffffff;
  border: 1px solid #e7ebf0;
  border-radius: 12px;
}

@media (max-width: 600px) {
  .karir-admin {
    padding: 14px;
  }

  .page-header {
    margin-bottom: 18px;
  }

  .page-header h1 {
    font-size: 21px;
  }

  .page-header p {
    font-size: 13px;
  }

  .form-card {
    padding: 18px 16px;
    border-radius: 10px;
  }

  .form-card-header {
    flex-direction: column;
    gap: 12px;
    padding-bottom: 16px;
    margin-bottom: 20px;
  }

  .status-badge {
    align-self: flex-start;
  }

  .form-group {
    margin-bottom: 18px;
  }

  .form-actions {
    padding-top: 4px;
  }

  .form-actions button {
    width: 100%;
  }
}


/* ==============================
   TAMPILAN MANAJEMEN KARIR
============================== */

/* ==============================
   KERANGKA HALAMAN
============================== */

.karir-container {
  min-height: 100vh;
  padding: 30px;
  box-sizing: border-box;
  background: #f4f6f9;
  color: #263445;
}

.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
  padding: 25px 28px;
  background: #17365d;
  border-left: 5px solid #d6a638;
  border-radius: 10px;
  color: #fff;
}

.page-header h1 {
  margin: 0 0 8px;
  font-size: 25px;
  font-weight: 700;
}

.page-header p {
  margin: 0;
  color: #e1e8f0;
  font-size: 14px;
}

.btn-back {
  padding: 10px 16px;
  background: white;
  color: #263445;
  border: 1px solid #d1d5db;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s ease;
}

.btn-back:hover {
  background: #f1f5f9;
  border-color: #94a3b8;
}

/* ==============================
   KARTU KONTEN
============================== */

.content-card {
  margin-bottom: 24px;
  padding: 25px;
  background: #fff;
  border: 1px solid #e8ecf1;
  border-radius: 10px;
  box-shadow: 0 2px 8px rgba(30, 45, 65, 0.04);
}

.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
}

.section-header h2 {
  margin: 0 0 7px;
  color: #17365d;
  font-size: 19px;
  font-weight: 700;
}

.section-header p {
  margin: 0;
  color: #778394;
  font-size: 13px;
}


.btn-primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 40px;
  padding: 10px 19px;
  background: #17365d;
  color: #fff;
  border: none;
  border-radius: 7px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s ease;
}

.btn-primary:hover:not(:disabled) {
  background: #102744;
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* TABEL */

.table-wrapper {
  width: 100%;
  margin-top: 20px;
  overflow-x: auto;
  border: 1px solid #e1e6ed;
  border-radius: 9px;
}

.karir-table {
  width: 100%;
  min-width: 750px;
  border-collapse: collapse;
  background: #fff;
  font-size: 13px;
}

.karir-table thead {
  background: #17365d;
  color: #fff;
}

.karir-table th {
  padding: 15px 14px;
  text-align: left;
  font-weight: 600;
  white-space: nowrap;
}

.karir-table td {
  padding: 14px;
  border-bottom: 1px solid #edf0f4;
  color: #465365;
  vertical-align: middle;
}

.karir-table tbody tr:hover {
  background: #f7f9fc;
}

.karir-table tbody tr:last-child td {
  border-bottom: none;
}

.judul-karir {
  min-width: 220px;
  color: #263445 !important;
  font-weight: 600;
}

.link-karir {
  color: #17365d;
  font-weight: 600;
  text-decoration: none;
}

.link-karir:hover {
  text-decoration: underline;
}

/* STATUS */

.status-badge {
  display: inline-block;
  padding: 5px 10px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 600;
  white-space: nowrap;
}

.status-published {
  background: #e5f4eb;
  color: #237647;
}

.status-draft {
  background: #fff2df;
  color: #a76713;
}

/* TOMBOL AKSI */

.action-buttons {
  display: flex;
  align-items: center;
  gap: 7px;
}

.btn-detail,
.btn-edit,
.btn-delete {
  padding: 7px 12px;
  border: none;
  border-radius: 5px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
}

.btn-detail {
  background: #e8f1f8;
  color: #285477;
}

.btn-detail:hover {
  background: #d6e6f2;
}

.btn-edit {
  background: #e8eef7;
  color: #17365d;
}

.btn-edit:hover {
  background: #d5e1f1;
}

.btn-delete {
  background: #fbe9e7;
  color: #b83227;
}

.btn-delete:hover {
  background: #f5d4d0;
}

/* NOTIFIKASI DAN KONDISI KOSONG */

.alert {
  margin-bottom: 18px;
  padding: 13px 16px;
  border-radius: 7px;
  font-size: 13px;
}

.alert-success {
  background: #e8f5ec;
  border: 1px solid #c8e6d1;
  color: #237647;
}

.alert-error {
  background: #fbeceb;
  border: 1px solid #f1ceca;
  color: #b83227;
}

.empty-state,
.loading-state {
  padding: 35px 20px;
  color: #778394;
  text-align: center;
  background: #fff;
  border: 1px solid #e8ecf1;
  border-radius: 9px;
}

/* RESPONSIVE */

@media (max-width: 700px) {
  .karir-container {
    padding: 16px;
  }

  .page-header {
    align-items: flex-start;
    flex-direction: column;
    padding: 20px;
  }

  .page-header h1 {
    font-size: 21px;
  }

  .btn-back {
    width: 100%;
  }

  .content-card {
    padding: 18px;
  }

  .section-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .section-header .btn-primary {
    width: 100%;
  }
}

.detail-content {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

.detail-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.detail-item label {
  color: #718096;
  font-size: 13px;
  font-weight: 600;
}

.detail-item p,
.detail-item a {
  margin: 0;
  color: #263445;
  font-size: 14px;
  line-height: 1.7;
  overflow-wrap: anywhere;
}

.detail-item a {
  color: #17365d;
  text-decoration: none;
}

.detail-item a:hover {
  text-decoration: underline;
}

.detail-actions {
  display: flex;
  gap: 10px;
  padding-top: 18px;
  border-top: 1px solid #edf0f4;
}

.btn-secondary {
  padding: 8px 16px;
  background: #f1f3f6;
  color: #465365;
  border: none;
  border-radius: 5px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
}

/* MODAL DETAIL KARIR */

.modal-overlay {
  position: fixed;
  inset: 0;
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  background: rgba(15, 30, 50, 0.55);
}

.modal-content {
  width: 100%;
  max-width: 600px;
  max-height: 85vh;
  overflow-y: auto;
  padding: 26px;
  background: #ffffff;
  border-radius: 12px;
  box-shadow: 0 15px 45px rgba(0, 0, 0, 0.2);
}

.modal-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
  padding-bottom: 20px;
  margin-bottom: 22px;
  border-bottom: 1px solid #edf0f4;
}

.modal-header h2 {
  margin: 0 0 7px;
  color: #17365d;
  font-size: 19px;
}

.modal-header p {
  margin: 0;
  color: #778394;
  font-size: 13px;
}

.btn-close {
  width: 32px;
  height: 32px;
  flex-shrink: 0;
  color: #64748b;
  background: #f1f3f6;
  border: none;
  border-radius: 50%;
  font-size: 23px;
  cursor: pointer;
}

.btn-close:hover {
  color: #b83227;
  background: #fbe9e7;
}

@media (max-width: 600px) {
  .modal-content {
    padding: 20px;
    border-radius: 10px;
  }
}

.detail-persyaratan {
  white-space: pre-line;
}

/* TOMBOL TUTUP FORM KARIR */
.btn-close-form {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 34px;
  height: 34px;
  flex-shrink: 0;
  background: #f1f3f6;
  color: #64748b;
  border: none;
  border-radius: 50%;
  font-size: 24px;
  line-height: 1;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-close-form:hover:not(:disabled) {
  background: #f5edda;
  color: #17365d;
}

.btn-close-form:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* HOVER TOMBOL BATAL */
.form-actions .btn-secondary:hover:not(:disabled) {
  background: #f5edda;
  color: #17365d;
}

</style>
