<script setup>
import { ref, onMounted, computed } from 'vue'
import api from '../services/api'


// Status halaman
const loading = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

// Data Sambutan Pimpinan
const sambutanPimpinan = ref(null)

// Form Sambutan Pimpinan
const tampilkanFormSambutan = ref(false)
const menyimpanSambutan = ref(false)
const errorFormSambutan = ref('')

const formSambutan = ref({
  nama_pimpinan: '',
  jabatan: '',
  isi_sambutan: '',
  foto: null,
})

// Membuka formulir Sambutan Pimpinan
const bukaFormSambutan = () => {
  errorFormSambutan.value = ''
  successMessage.value = ''

  if (sambutanPimpinan.value) {
    // Mode Edit
    formSambutan.value = {
      nama_pimpinan: sambutanPimpinan.value.nama_pimpinan,
      jabatan: sambutanPimpinan.value.jabatan,
      isi_sambutan: sambutanPimpinan.value.isi_sambutan,
      foto: null,
    }
  } else {
    // Mode Tambah
    formSambutan.value = {
      nama_pimpinan: '',
      jabatan: '',
      isi_sambutan: '',
      foto: null,
    }
  }

  tampilkanFormSambutan.value = true
}

// Memilih foto pimpinan
const pilihFotoSambutan = (event) => {
  formSambutan.value.foto = event.target.files[0] || null
}

// Menyimpan data Sambutan Pimpinan
const simpanSambutan = async () => {
  menyimpanSambutan.value = true
  errorFormSambutan.value = ''
  successMessage.value = ''

  try {
    const formData = new FormData()

    formData.append('nama_pimpinan', formSambutan.value.nama_pimpinan)
    formData.append('jabatan', formSambutan.value.jabatan)
    formData.append('isi_sambutan', formSambutan.value.isi_sambutan)

    if (formSambutan.value.foto) {
      formData.append('foto', formSambutan.value.foto)
    }

    if (sambutanPimpinan.value?.id) {
      await api.patch(
        `admin/profil/sambutan-pimpinan/${sambutanPimpinan.value.id}/`,
        formData
      )

      successMessage.value = 'Data Sambutan Pimpinan berhasil diperbarui.'
    } else {
      await api.post(
        'admin/profil/sambutan-pimpinan/',
        formData
      )

      successMessage.value = 'Data Sambutan Pimpinan berhasil ditambahkan.'
    }

    tampilkanFormSambutan.value = false
    await ambilDataProfil()

  } catch (error) {
    console.error('Gagal menyimpan Sambutan Pimpinan:', error)

    const dataError = error.response?.data

    if (dataError && typeof dataError === 'object') {
        const namaField = {
            nama_pimpinan: 'Nama pimpinan',
            jabatan: 'Jabatan',
            isi_sambutan: 'Isi sambutan',
            foto: 'Foto pimpinan',
        }

        const pesanError = Object.entries(dataError)
        .map(([field, pesan]) => {
        const detail = Array.isArray(pesan) ? pesan.join(', ') : pesan

        if (detail.includes('may not be blank')) {
            return `${namaField[field] || field} wajib diisi.`
        }

        return `${namaField[field] || field}: ${detail}`
        })
    .join('\n')

      errorFormSambutan.value = pesanError
    } else {
      errorFormSambutan.value = 'Gagal menyimpan data Sambutan Pimpinan.'
    }

  } finally {
    menyimpanSambutan.value = false
  }
}


// Data Visi dan Misi
const visiMisi = ref({
  visi: '',
  daftar_misi: [],
})

// Form Visi dan Misi
const tampilkanFormVisiMisi = ref(false)
const menyimpanVisiMisi = ref(false)
const errorFormVisiMisi = ref('')

const formVisiMisi = ref({
  visi: '',
  daftar_misi: [],
})

// Membuka formulir Visi dan Misi
const bukaFormVisiMisi = () => {
  errorFormVisiMisi.value = ''
  successMessage.value = ''

  if (visiMisi.value.id) {
    // Mode Edit
    formVisiMisi.value = {
      visi: visiMisi.value.visi,
      daftar_misi: visiMisi.value.daftar_misi.map((misi) => ({
        id: misi.id,
        isi_misi: misi.isi_misi,
      })),
    }
  } else {
    // Mode Tambah
    formVisiMisi.value = {
      visi: '',
      daftar_misi: [
        { isi_misi: '' },
      ],
    }
  }

  tampilkanFormVisiMisi.value = true
}

// Menyimpan data Visi dan Misi
const simpanVisiMisi = async () => {
  menyimpanVisiMisi.value = true
  errorFormVisiMisi.value = ''
  successMessage.value = ''

  try {
    const payload = {
      visi: formVisiMisi.value.visi,
      daftar_misi: formVisiMisi.value.daftar_misi,
    }

    if (visiMisi.value.id) {
      await api.patch(
        `admin/profil/visi-misi/${visiMisi.value.id}/`,
        payload
      )

      successMessage.value = 'Data Visi dan Misi berhasil diperbarui.'
    } else {
      await api.post(
        'admin/profil/visi-misi/',
        payload
      )

      successMessage.value = 'Data Visi dan Misi berhasil ditambahkan.'
    }

    tampilkanFormVisiMisi.value = false
    await ambilDataProfil()

  } catch (error) {
    console.error('Gagal menyimpan Visi dan Misi:', error)

    const dataError = error.response?.data

    if (dataError && typeof dataError === 'object') {
      errorFormVisiMisi.value = Object.entries(dataError)
        .map(([field, pesan]) => {
          const detail = Array.isArray(pesan)
            ? pesan.join(', ')
            : pesan

          return `${field}: ${detail}`
        })
        .join('\n')
    } else {
      errorFormVisiMisi.value = 'Gagal menyimpan data Visi dan Misi.'
    }

  } finally {
    menyimpanVisiMisi.value = false
  }
}

// Data Tugas dan Fungsi
const tugasFungsi = ref(null)

// Mengubah isi Tugas dan Fungsi menjadi daftar
const daftarTugasFungsi = computed(() => {
  if (!tugasFungsi.value?.isi) return []

  return tugasFungsi.value.isi
    .split('\n')
    .map((item) => item.trim())
    .filter((item) => item !== '')
})
// Form Tugas dan Fungsi
const tampilkanFormTugasFungsi = ref(false)
const menyimpanTugasFungsi = ref(false)
const errorFormTugasFungsi = ref('')

const formTugasFungsi = ref({
  isi: '',
})

// Membuka formulir Tugas dan Fungsi
const bukaFormTugasFungsi = () => {
  errorFormTugasFungsi.value = ''
  successMessage.value = ''

  if (tugasFungsi.value) {
    // Mode Edit
    formTugasFungsi.value = {
      isi: tugasFungsi.value.isi,
    }
  } else {
    // Mode Tambah
    formTugasFungsi.value = {
      isi: '',
    }
  }

  tampilkanFormTugasFungsi.value = true
}

// Menyimpan data Tugas dan Fungsi
const simpanTugasFungsi = async () => {
  menyimpanTugasFungsi.value = true
  errorFormTugasFungsi.value = ''
  successMessage.value = ''

  try {
    const payload = {
      isi: formTugasFungsi.value.isi,
    }

    if (tugasFungsi.value?.id) {
      await api.patch(
        `admin/profil/tugas-fungsi/${tugasFungsi.value.id}/`,
        payload
      )

      successMessage.value = 'Data Tugas dan Fungsi berhasil diperbarui.'
    } else {
      await api.post(
        'admin/profil/tugas-fungsi/',
        payload
      )

      successMessage.value = 'Data Tugas dan Fungsi berhasil ditambahkan.'
    }

    tampilkanFormTugasFungsi.value = false
    await ambilDataProfil()

  } catch (error) {
    console.error('Gagal menyimpan Tugas dan Fungsi:', error)

    const dataError = error.response?.data

    if (dataError && typeof dataError === 'object') {
      errorFormTugasFungsi.value = Object.entries(dataError)
        .map(([field, pesan]) => {
          const detail = Array.isArray(pesan)
            ? pesan.join(', ')
            : pesan

          return `${field}: ${detail}`
        })
        .join('\n')
    } else {
      errorFormTugasFungsi.value = 'Gagal menyimpan data Tugas dan Fungsi.'
    }

  } finally {
    menyimpanTugasFungsi.value = false
  }
}

// Mengambil seluruh data Profil dari API
const ambilDataProfil = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const [sambutan, visi, tugas] = await Promise.all([
      api.get('admin/profil/sambutan-pimpinan/'),
      api.get('admin/profil/visi-misi/'),
      api.get('admin/profil/tugas-fungsi/'),
    ])

    sambutanPimpinan.value = sambutan.data

    visiMisi.value = visi.data || {
      visi: '',
      daftar_misi: [],
    }

    tugasFungsi.value = tugas.data

  } catch (error) {
    console.error('Gagal mengambil data Profil:', error)

    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login tidak valid. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk mengelola Profil.'
    } else {
      errorMessage.value = 'Gagal mengambil data Profil.'
    }

  } finally {
    loading.value = false
  }
}

onMounted(() => {
  ambilDataProfil()
})
</script>


<template>
  <main class="profil-container">

    <header class="page-header">
  <div>
    <h1>Manajemen Profil</h1>
    <p>Kelola informasi Profil BP3MI Sulawesi Tenggara.</p>
  </div>

  <button
    type="button"
    class="btn-back"
    @click="$router.push('/dashboard')"
  >
    ← Kembali ke Dashboard
  </button>
</header>

    <div v-if="successMessage" class="success-message">
      {{ successMessage }}
    </div>

    <div v-if="errorMessage" class="error-message">
      {{ errorMessage }}
    </div>

    <div v-if="loading" class="loading">
      Memuat data Profil...
    </div>

    <template v-else>

      <!-- Sambutan Pimpinan -->
      <section class="profil-section">
        <h2>Sambutan Pimpinan</h2>
        <p>Kelola informasi sambutan pimpinan BP3MI.</p>

        <button
            type="button"
            @click="bukaFormSambutan"
        >
            {{ sambutanPimpinan ? 'Edit Sambutan' : 'Tambah Sambutan' }}
        </button>

        <div v-if="tampilkanFormSambutan" class="form-container">

        <h3>
            {{ sambutanPimpinan ? 'Edit Sambutan Pimpinan' : 'Tambah Sambutan Pimpinan' }}
        </h3>

        <div class="form-group">
            <label>Nama Pimpinan</label>
                <input
                    type="text"
                    v-model="formSambutan.nama_pimpinan"
                    placeholder="Masukkan nama pimpinan"
                />
        </div>

        <div class="form-group">
            <label>Jabatan</label>
            <input
                type="text"
                v-model="formSambutan.jabatan"
                placeholder="Masukkan jabatan pimpinan"
             />
        </div>

        <div class="form-group">
            <label>Foto Pimpinan (Opsional)</label>
                <input
                    type="file"
                    accept="image/*"
                    @change="pilihFotoSambutan"
                />
        </div>

        <div class="form-group">
            <label>Isi Sambutan</label>
                <textarea
                    v-model="formSambutan.isi_sambutan"
                    rows="7"
                    placeholder="Masukkan isi sambutan pimpinan"
                ></textarea>
        </div>

        <div v-if="errorFormSambutan" class="error-message">
            {{ errorFormSambutan }}
        </div>

        <div class="form-actions">
            <button
                type="button"
                @click="simpanSambutan"
                :disabled="menyimpanSambutan"
            >
                {{ menyimpanSambutan ? 'Menyimpan...' : 'Simpan' }}
            </button>

            <button
                type="button"
                @click="tampilkanFormSambutan = false"
                :disabled="menyimpanSambutan"
            >
                Batal
            </button>
        </div>

    </div>

<div v-if="!sambutanPimpinan" class="empty-data">
  Data sambutan pimpinan belum tersedia.
</div>

<div v-else class="sambutan-display">
  <div v-if="sambutanPimpinan.foto" class="sambutan-foto">
    <img
      :src="sambutanPimpinan.foto"
      alt="Foto Pimpinan BP3MI"
    />
  </div>

  <div class="sambutan-content">
    <h3>{{ sambutanPimpinan.nama_pimpinan }}</h3>
    <p class="sambutan-jabatan">
      {{ sambutanPimpinan.jabatan }}
    </p>

    <div class="sambutan-isi">
      {{ sambutanPimpinan.isi_sambutan }}
    </div>
  </div>
</div>

      </section>

      <!-- Visi dan Misi -->
      <section class="profil-section">
        <h2>Visi dan Misi</h2>
        <p>Kelola visi dan misi BP3MI.</p>

        <button
            type="button"
            @click="bukaFormVisiMisi"
        >
            {{ visiMisi.id ? 'Edit Visi dan Misi' : 'Tambah Visi dan Misi' }}
        </button>

        <div v-if="tampilkanFormVisiMisi" class="form-container">
  <h3>
    {{ visiMisi.id ? 'Edit Visi dan Misi' : 'Tambah Visi dan Misi' }}
  </h3>

  <div class="form-group">
    <label>Visi</label>
    <textarea
      v-model="formVisiMisi.visi"
      rows="4"
      placeholder="Masukkan visi BP3MI"
    ></textarea>
  </div>

  <div class="form-group">
    <label>Daftar Misi</label>

    <div
      v-for="(misi, index) in formVisiMisi.daftar_misi"
      :key="index"
      class="misi-form-item"
    >
      <label>Misi {{ index + 1 }}</label>

      <div class="misi-input-row">
        <textarea
          v-model="misi.isi_misi"
          rows="2"
          :placeholder="`Masukkan misi ke-${index + 1}`"
        ></textarea>

        <button
  type="button"
  class="btn-hapus-misi"
  @click="formVisiMisi.daftar_misi.splice(index, 1)"
  :disabled="formVisiMisi.daftar_misi.length === 1"
>
  Hapus
</button>

      </div>
    </div>

    <button
      type="button"
      class="btn-tambah-misi"
      @click="formVisiMisi.daftar_misi.push({ isi_misi: '' })"
    >
      + Tambah Misi
    </button>
  </div>

  <div v-if="errorFormVisiMisi" class="error-message">
    {{ errorFormVisiMisi }}
  </div>

  <div class="form-actions">
  <button
    type="button"
    @click="simpanVisiMisi"
    :disabled="menyimpanVisiMisi"
  >
    {{ menyimpanVisiMisi ? 'Menyimpan...' : 'Simpan' }}
  </button>

    <button
      type="button"
      @click="tampilkanFormVisiMisi = false"
    >
      Batal
    </button>
  </div>
</div>

        <div v-if="!visiMisi.id">
          Data visi dan misi belum tersedia.
        </div>

        <div v-else>
          <p><strong>Visi:</strong> {{ visiMisi.visi }}</p>

          <strong>Misi:</strong>
          <ol>
            <li
              v-for="misi in visiMisi.daftar_misi"
              :key="misi.id"
            >
              {{ misi.isi_misi }}
            </li>
          </ol>
        </div>
      </section>

      <!-- Tugas dan Fungsi -->
      <section class="profil-section">
        <h2>Tugas dan Fungsi</h2>
        <p>Kelola informasi tugas dan fungsi BP3MI.</p>
        <button
  type="button"
  @click="bukaFormTugasFungsi"
>
  {{ tugasFungsi ? 'Edit Tugas dan Fungsi' : 'Tambah Tugas dan Fungsi' }}
</button>

        <div v-if="tampilkanFormTugasFungsi" class="form-container">
  <h3>
    {{ tugasFungsi ? 'Edit Tugas dan Fungsi' : 'Tambah Tugas dan Fungsi' }}
  </h3>

  <div class="form-group">
    <label>Isi Tugas dan Fungsi</label>
    <textarea
      v-model="formTugasFungsi.isi"
      rows="10"
      placeholder="Masukkan tugas dan fungsi BP3MI. Tekan Enter untuk menambahkan daftar berikutnya."
    ></textarea>
  </div>

  <div v-if="errorFormTugasFungsi" class="error-message">
    {{ errorFormTugasFungsi }}
  </div>

  <div class="form-actions">
    <button
      type="button"
      @click="simpanTugasFungsi"
      :disabled="menyimpanTugasFungsi"
    >
      {{ menyimpanTugasFungsi ? 'Menyimpan...' : 'Simpan' }}
    </button>

    <button
      type="button"
      @click="tampilkanFormTugasFungsi = false"
      :disabled="menyimpanTugasFungsi"
    >
      Batal
    </button>
  </div>
</div>

        <div v-if="!tugasFungsi">
          Data tugas dan fungsi belum tersedia.
        </div>

        <div v-else class="tugas-fungsi-display">
  <ol>
    <li
      v-for="(item, index) in daftarTugasFungsi"
      :key="index"
    >
      {{ item }}
    </li>
  </ol>
</div>

        </section>

    </template>

  </main>
</template>

<style scoped>
* {
  box-sizing: border-box;
}

.profil-container {
  min-height: 100vh;
  padding: 32px;
  background: #F4F6F9;
  color: #263445;
  font-family: Arial, sans-serif;
  max-width: 1600px;
  margin: 0 auto;
}

.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
  padding: 28px 32px;
  margin-bottom: 28px;
  background: linear-gradient(120deg, #172B4D, #233F65);
  border-radius: 12px;
  color: white;
  box-shadow: 0 5px 16px rgba(23, 43, 77, 0.10);
  border-left: 5px solid #D6A638;
}

.page-header h1 {
  margin: 0 0 9px;
  font-size: 25px;
  font-weight: 700;
  color: #FFFFFF;
}

.page-header p {
  margin: 0;
  color: #D9E2EF;
  font-size: 14px;
  line-height: 1.6;
}

.btn-back {
  padding: 11px 18px;
  background: #FFFFFF;
  color: #172B4D;
  border: 1px solid rgba(255, 255, 255, 0.5);
  border-radius: 7px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.25s ease;
  white-space: nowrap;
}

.btn-back:hover {
  background: #F8F6F1;
  transform: translateY(-2px);
}

.profil-section {
  background: #FFFFFF;
  padding: 28px;
  margin-bottom: 24px;
  border: 1px solid #E2E8F0;
  border-left: none;
  border-radius: 12px;
  box-shadow: 0 3px 12px rgba(23, 43, 77, 0.04);
  transition: box-shadow 0.3s ease;
}

.profil-section:hover {
  box-shadow: 0 6px 18px rgba(23, 43, 77, 0.07);
}

.form-container {
  margin-top: 22px;
  padding: 22px;
  background: #f8fafc;
  border: 1px solid #dce3eb;
  border-radius: 8px;
}

.form-container h3 {
  margin: 0 0 20px;
  font-size: 16px;
  color: #263445;
}

.form-group {
  margin-bottom: 18px;
}

.form-group label {
  display: block;
  margin-bottom: 7px;
  font-size: 13px;
  font-weight: 600;
  color: #263445;
}

.form-group input,
.form-group textarea {
  width: 100%;
  padding: 11px 12px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  font-family: Arial, sans-serif;
  font-size: 13px;
  color: #263445;
  background: white;
}

.form-group input:focus,
.form-group textarea:focus {
  outline: none;
  border-color: #263445;
  box-shadow: 0 0 0 2px rgba(38, 52, 69, 0.1);
}

.form-group textarea {
  resize: vertical;
  line-height: 1.6;
}

.form-actions {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.form-actions button,
.profil-section > button {
  padding: 10px 18px;
  border: none;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
}

.profil-section > button,
.form-actions button:first-child {
  background: #263445;
  color: white;
}

.profil-section > button:hover {
  background: #f0e3c4;
  color: #172B4D;
  transform: translateY(-1px);
}

.form-actions button:last-child {
  background: #e2e8f0;
  color: #334155;
}

.form-actions button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.profil-section h2 {
  margin: 0 0 9px;
  font-size: 19px;
  font-weight: 700;
  color: #172B4D;
}

.profil-section > p {
  color: #718096;
  font-size: 13px;
  line-height: 1.7;
  margin: 0 0 20px;
}

.profil-section div {
  font-size: 14px;
  line-height: 1.7;
}

.profil-section ol {
  padding-left: 22px;
  line-height: 1.8;
}

.loading {
  padding: 25px;
  text-align: center;
  color: #64748b;
}

.success-message,
.error-message {
  padding: 12px 15px;
  border-radius: 6px;
  margin-bottom: 18px;
  font-size: 13px;
}

.success-message {
  background: #e8f5e9;
  color: #256b35;
  border: 1px solid #b7dfbd;
}

.error-message {
  background: #fdecec;
  color: #a92d32;
  border: 1px solid #f2c2c2;
}

@media (max-width: 600px) {
  .profil-container {
    padding: 18px;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .btn-back {
    width: 100%;
  }

  .page-header,
  .profil-section {
    padding: 20px;
  }

  .sambutan-display {
    flex-direction: column;
    align-items: center;
  }

  .sambutan-foto {
    flex: none;
    width: 160px;
  }

  .sambutan-foto img {
    width: 160px;
    height: 195px;
  }

  .sambutan-content {
    width: 100%;
  }
}


/* Tampilan Sambutan Pimpinan */
.empty-data {
  padding: 20px;
  background: #f8fafc;
  border: 1px dashed #cbd5e1;
  border-radius: 8px;
  color: #64748b;
  font-size: 14px;
}

.sambutan-display {
  display: flex;
  align-items: flex-start;
  gap: 25px;
  margin-top: 25px;
  padding: 22px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}

.sambutan-foto {
  flex: 0 0 180px;
}

.sambutan-foto img {
  width: 180px;
  height: 220px;
  object-fit: cover;
  border-radius: 8px;
  border: 2px solid #d6a638;
}

.sambutan-content {
  flex: 1;
  min-width: 0;
}

.sambutan-content h3 {
  margin: 0 0 6px;
  color: #17365d;
  font-size: 19px;
}

.sambutan-jabatan {
  margin: 0 0 18px;
  color: #64748b;
  font-size: 13px;
  font-weight: 600;
}

.sambutan-isi {
  color: #334155;
  font-size: 14px;
  line-height: 1.8;
  white-space: pre-line;
}

/* Formulir Visi dan Misi */
.misi-form-item {
  margin-bottom: 18px;
  padding: 16px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 7px;
}

.misi-form-item > label {
  display: block;
  margin-bottom: 10px;
  font-size: 13px;
  font-weight: 600;
  color: #263445;
}

.misi-input-row {
  display: flex;
  align-items: flex-start;
  gap: 10px;
}

.misi-input-row textarea {
  flex: 1;
  min-width: 0;
}

.btn-hapus-misi,
.btn-tambah-misi {
  padding: 9px 13px;
  border: none;
  border-radius: 5px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
}

.btn-hapus-misi {
  background: #fdecec;
  color: #a92d32;
}

.btn-hapus-misi:disabled {
  opacity: 0.45;
  cursor: not-allowed;
}

.btn-tambah-misi {
  margin-top: 5px;
  background: #e8eef5;
  color: #17365d;
}

.btn-tambah-misi:hover {
  background: #dce6f0;
}


/* Tampilan Tugas dan Fungsi */
.tugas-fungsi-display {
  margin-top: 20px;
  padding: 20px 24px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}

.tugas-fungsi-display ol {
  margin: 0;
  padding-left: 24px;
}

.tugas-fungsi-display li {
  padding-left: 8px;
  margin-bottom: 12px;
  color: #334155;
  font-size: 14px;
  line-height: 1.8;
}

.tugas-fungsi-display li:last-child {
  margin-bottom: 0;
}


</style>