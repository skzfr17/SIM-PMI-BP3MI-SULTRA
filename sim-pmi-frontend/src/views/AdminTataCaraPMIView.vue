<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const loading = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

const daftarBagian = ref([])
const tampilFormIsi = ref(false)
const sedangMenyimpanIsi = ref(false)

const bagianTerpilih = ref(null)
const daftarIsi = ref([])

const formIsi = ref({
  bagian: null,
  judul: '',
  deskripsi: '',
  urutan: 1,
  status_aktif: true
})

const isiSedangDiedit = ref(null)


const bukaKelolaIsi = async (bagian) => {
  bagianTerpilih.value = bagian
  isiSedangDiedit.value = null
  tampilFormIsi.value = true
  errorMessage.value = ''
  successMessage.value = ''

  formIsi.value = {
    bagian: bagian.id,
    judul: '',
    deskripsi: '',
    urutan: 1,
    status_aktif: true
  }

  await ambilDataIsi(bagian.id)

  formIsi.value.urutan = daftarIsi.value.length + 1
}

const ambilDataIsi = async (bagianId) => {
  try {
    const response = await api.get(
      `admin/tata-cara-pmi/isi/?bagian=${bagianId}`
    )

    daftarIsi.value = response.data

  } catch (error) {
    console.error('Gagal mengambil isi tata cara:', error)
    errorMessage.value = 'Gagal mengambil isi Tata Cara PMI.'
  }
}

const mulaiEditIsi = (isi) => {
  isiSedangDiedit.value = isi.id

  formIsi.value = {
    bagian: bagianTerpilih.value.id,
    judul: isi.judul,
    deskripsi: isi.deskripsi || '',
    urutan: isi.urutan,
    status_aktif: isi.status_aktif
  }

  errorMessage.value = ''
  successMessage.value = ''
}

const simpanIsi = async () => {
  if (!formIsi.value.judul.trim()) {
    errorMessage.value = 'Judul isi tata cara wajib diisi.'
    return
  }

  sedangMenyimpanIsi.value = true
  errorMessage.value = ''
  successMessage.value = ''

  try {
    if (isiSedangDiedit.value) {
      // Memperbarui isi tata cara
      await api.patch(
        `admin/tata-cara-pmi/isi/${isiSedangDiedit.value}/`,
        formIsi.value
      )

      successMessage.value = 'Isi tata cara berhasil diperbarui.'

    } else {
      // Menambahkan isi tata cara baru
      await api.post(
        'admin/tata-cara-pmi/isi/',
        formIsi.value
      )

      successMessage.value = 'Isi tata cara berhasil ditambahkan.'
    }

    // Memuat ulang data
    await ambilDataIsi(bagianTerpilih.value.id)
    await ambilDataTataCara()

    // Kembali ke mode tambah
    isiSedangDiedit.value = null

    formIsi.value = {
      bagian: bagianTerpilih.value.id,
      judul: '',
      deskripsi: '',
      urutan: daftarIsi.value.length + 1,
      status_aktif: true
    }

  } catch (error) {
    console.error('Gagal menyimpan isi tata cara:', error)

    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login tidak valid. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki izin mengubah atau menambahkan isi tata cara.'
    } else if (error.response?.data) {
      errorMessage.value = JSON.stringify(error.response.data)
    } else {
      errorMessage.value = 'Gagal menyimpan isi tata cara.'
    }

  } finally {
    sedangMenyimpanIsi.value = false
  }
}

const hapusIsi = async (isi) => {
  const konfirmasi = window.confirm(
    `Apakah Anda yakin ingin menghapus "${isi.judul}"?`
  )

  if (!konfirmasi) return

  errorMessage.value = ''
  successMessage.value = ''

  try {
    await api.delete(
      `admin/tata-cara-pmi/isi/${isi.id}/`
    )

    successMessage.value = 'Isi tata cara berhasil dihapus.'

    await ambilDataIsi(bagianTerpilih.value.id)
    await ambilDataTataCara()

        if (isiSedangDiedit.value === isi.id) {
      isiSedangDiedit.value = null

      formIsi.value = {
        bagian: bagianTerpilih.value.id,
        judul: '',
        deskripsi: '',
        urutan: daftarIsi.value.length + 1,
        status_aktif: true
      }
    }

  } catch (error) {
    console.error('Gagal menghapus isi tata cara:', error)

    errorMessage.value =
      error.response?.data
        ? JSON.stringify(error.response.data)
        : 'Gagal menghapus isi tata cara.'
  }
}

const batalEditIsi = () => {
  isiSedangDiedit.value = null

  formIsi.value = {
    bagian: bagianTerpilih.value.id,
    judul: '',
    deskripsi: '',
    urutan: daftarIsi.value.length + 1,
    status_aktif: true
  }

  errorMessage.value = ''
}


const tampilFormBagian = ref(false)
const sedangMenyimpan = ref(false)



const formBagian = ref({
  judul: '',
  deskripsi: '',
  urutan: 1,
  status_aktif: true
})
const bagianSedangDiedit = ref(null)

const mulaiEditBagian = (bagian) => {
  bagianSedangDiedit.value = bagian.id

  formBagian.value = {
    judul: bagian.judul,
    deskripsi: bagian.deskripsi,
    urutan: bagian.urutan,
    status_aktif: bagian.status_aktif
  }

  tampilFormBagian.value = true
}


const resetFormBagian = () => {
  const urutanTerakhir = daftarBagian.value.length
    ? Math.max(...daftarBagian.value.map(bagian => Number(bagian.urutan)))
    : 0

  formBagian.value = {
    judul: '',
    deskripsi: '',
    urutan: urutanTerakhir + 1,
    status_aktif: true
  }
}

const bukaFormBagian = () => {
  bagianSedangDiedit.value = null
  resetFormBagian()
  tampilFormBagian.value = true
}

// Mengambil data Tata Cara PMI
const ambilDataTataCara = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get(
      'admin/tata-cara-pmi/bagian/'
    )

    daftarBagian.value = response.data

  } catch (error) {
    console.error('Gagal mengambil data tata cara:', error)

    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login tidak valid. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk mengelola Tata Cara PMI.'
    } else {
      errorMessage.value = 'Gagal mengambil data Tata Cara PMI.'
    }

  } finally {
    loading.value = false
  }
}


// Menyimpan dan memperbarui bagian Tata Cara PMI
const simpanBagian = async () => {
  if (!formBagian.value.judul.trim()) {
    errorMessage.value = 'Judul bagian wajib diisi.'
    return
  }

  sedangMenyimpan.value = true
  errorMessage.value = ''
  successMessage.value = ''

  try {
    if (bagianSedangDiedit.value) {
      // Memperbarui bagian
      await api.patch(
        `admin/tata-cara-pmi/bagian/${bagianSedangDiedit.value}/`,
        formBagian.value
      )

      successMessage.value = 'Bagian tata cara berhasil diperbarui.'

    } else {
      // Menambahkan bagian baru
      await api.post(
        'admin/tata-cara-pmi/bagian/',
        formBagian.value
      )

      successMessage.value = 'Bagian tata cara berhasil ditambahkan.'
    }

    tampilFormBagian.value = false
    bagianSedangDiedit.value = null

    await ambilDataTataCara()
    resetFormBagian()

  } catch (error) {
    console.error('Gagal menyimpan bagian:', error)

    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login tidak valid. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki izin mengubah atau menambahkan bagian Tata Cara PMI.'
    } else if (error.response?.data) {
      errorMessage.value = JSON.stringify(error.response.data)
    } else {
      errorMessage.value = 'Gagal menyimpan bagian. Periksa koneksi ke server.'
    }

  } finally {
    sedangMenyimpan.value = false
  }
}

const hapusBagian = async (bagian) => {
  const konfirmasi = window.confirm(
    `Apakah Anda yakin ingin menghapus bagian "${bagian.judul}" beserta seluruh isinya?`
  )

  if (!konfirmasi) return

  errorMessage.value = ''
  successMessage.value = ''

  try {
    await api.delete(
      `admin/tata-cara-pmi/bagian/${bagian.id}/`
    )

    successMessage.value = 'Bagian tata cara berhasil dihapus.'

    if (bagianSedangDiedit.value === bagian.id) {
      bagianSedangDiedit.value = null
      tampilFormBagian.value = false
      resetFormBagian()
    }

    if (bagianTerpilih.value?.id === bagian.id) {
      tampilFormIsi.value = false
      bagianTerpilih.value = null
      daftarIsi.value = []
    }

    await ambilDataTataCara()

  } catch (error) {
    console.error('Gagal menghapus bagian:', error)

    errorMessage.value =
      error.response?.data
        ? JSON.stringify(error.response.data)
        : 'Gagal menghapus bagian tata cara.'
  }
}

const batalEditBagian = () => {
  bagianSedangDiedit.value = null
  tampilFormBagian.value = false
  resetFormBagian()
  errorMessage.value = ''
}


onMounted(() => {
  ambilDataTataCara()
})
</script>

<template>
  <main class="tata-cara-container">

    <!-- Header Halaman -->
    <header class="page-header">
      <div class="header-content">
        <h1>Manajemen Tata Cara Menjadi PMI</h1>
        <p>
          Kelola informasi dan tahapan menjadi Pekerja Migran Indonesia.
        </p>
      </div>

      <button
        type="button"
        class="btn-back"
        @click="$router.push('/dashboard')"
      >
        <span>←</span>
        Kembali
      </button>
    </header>

    <!-- Notifikasi -->
    <div v-if="successMessage" class="success-message">
      {{ successMessage }}
    </div>

    <div v-if="errorMessage" class="error-message">
      {{ errorMessage }}
    </div>

    <!-- Konten -->
    <section class="content-section">

      <div class="section-heading">
  <div>
    <h2>Daftar Bagian Tata Cara</h2>
    <p>
      Kelola bagian dan langkah-langkah tata cara menjadi PMI.
    </p>
  </div>

  <button
    type="button"
    class="btn-add"
   @click="bukaFormBagian"
  >
    + Tambah Bagian
  </button>
</div>

<!-- Form Tambah Bagian -->
<div v-if="tampilFormBagian" class="form-container">

  <h3>
  {{ bagianSedangDiedit ? 'Edit Bagian Tata Cara' : 'Tambah Bagian Tata Cara' }}
</h3>

  <form @submit.prevent="simpanBagian">

    <div class="form-group">
      <label>Judul Bagian</label>
      <input
        v-model="formBagian.judul"
        type="text"
        placeholder="Contoh: Persiapan Sebelum Bekerja ke Luar Negeri"
        required
      />
    </div>

    <div class="form-group">
      <label>Deskripsi</label>
      <textarea
        v-model="formBagian.deskripsi"
        rows="3"
        placeholder="Masukkan penjelasan singkat bagian ini..."
      ></textarea>
    </div>

    <div class="form-row">

      <div class="form-group">
        <label>Urutan</label>
        <input
          v-model.number="formBagian.urutan"
          type="number"
          min="1"
          required
        />
      </div>

      <div class="form-group">
        <label>Status</label>
        <select v-model="formBagian.status_aktif">
          <option :value="true">Aktif</option>
          <option :value="false">Nonaktif</option>
        </select>
      </div>

    </div>

    <div class="form-actions">
      <button
        type="button"
        class="btn-cancel"
        @click="tampilFormBagian = false; resetFormBagian()"
      >
        Batal
      </button>

      <button
        type="submit"
        class="btn-save"
        :disabled="sedangMenyimpan"
      >
        {{
  sedangMenyimpan
    ? 'Menyimpan...'
    : bagianSedangDiedit
      ? 'Simpan Perubahan'
      : 'Simpan Bagian'
}}
      </button>
    </div>

  </form>
</div>

      <!-- Loading -->
      <div v-if="loading" class="loading">
        <div class="loader"></div>
        <p>Memuat data Tata Cara PMI...</p>
      </div>

      <!-- Panel Kelola Isi -->
<section
  v-if="tampilFormIsi && bagianTerpilih"
  class="isi-section"
>
  <div class="isi-header">
    <div>
      <h2>Kelola Isi Tata Cara</h2>
      <p>{{ bagianTerpilih.judul }}</p>
    </div>

    <button
      type="button"
      class="btn-cancel"
      @click="tampilFormIsi = false; bagianTerpilih = null; daftarIsi = []"
    >
      Tutup
    </button>
  </div>

  <form class="form-container" @submit.prevent="simpanIsi">
    <h3>
  {{ isiSedangDiedit ? 'Edit Isi Tata Cara' : 'Tambah Isi Tata Cara' }}
</h3>

    <div class="form-group">
      <label>Judul Isi</label>
      <input
        v-model="formIsi.judul"
        type="text"
        placeholder="Masukkan judul langkah atau panduan"
        required
      />
    </div>

    <div class="form-group">
      <label>Penjelasan</label>
      <textarea
        v-model="formIsi.deskripsi"
        rows="4"
        placeholder="Masukkan penjelasan lengkap..."
      ></textarea>
    </div>

    <div class="form-row">
      <div class="form-group">
        <label>Urutan</label>
        <input
          v-model.number="formIsi.urutan"
          type="number"
          min="1"
          required
        />
      </div>

      <div class="form-group">
        <label>Status</label>
        <select v-model="formIsi.status_aktif">
          <option :value="true">Aktif</option>
          <option :value="false">Nonaktif</option>
        </select>
      </div>
    </div>

    <div class="form-actions">
  <button
    v-if="isiSedangDiedit"
    type="button"
    class="btn-cancel"
    @click="batalEditIsi"
  >
    Batal Edit
  </button>

  <button
    type="submit"
    class="btn-save"
    :disabled="sedangMenyimpanIsi"
  >
    {{
      sedangMenyimpanIsi
        ? 'Menyimpan...'
        : isiSedangDiedit
          ? 'Simpan Perubahan'
          : 'Simpan Isi'
    }}
  </button>
</div>
  </form>

  <div class="daftar-isi">
    <h3>Daftar Isi Tata Cara</h3>

    <div v-if="daftarIsi.length === 0" class="empty-data">
      Belum ada isi tata cara pada bagian ini.
    </div>

    <article
      v-for="(isi) in daftarIsi"
      :key="isi.id"
      class="isi-card"
    >
      <div class="bagian-number">{{ isi.urutan }}</div>

      <div class="bagian-info">
        <h4>{{ isi.judul }}</h4>
        <p v-if="isi.deskripsi">{{ isi.deskripsi }}</p>
      </div>

      <span
        class="status-label"
        :class="isi.status_aktif ? 'status-aktif' : 'status-nonaktif'"
      >
        {{ isi.status_aktif ? 'Aktif' : 'Nonaktif' }}
      </span>
      <div class="isi-actions">
  <button
    type="button"
    class="btn-edit"
    @click="mulaiEditIsi(isi)"
  >
    Edit
  </button>

  <button
    type="button"
    class="btn-hapus-isi"
    @click="hapusIsi(isi)"
  >
    Hapus
  </button>
</div>
    </article>
  </div>
</section>

      <template v-else>

        <!-- Data Kosong -->
        <div
          v-if="!tampilFormBagian && daftarBagian.length === 0"
          class="empty-data"
        >
          <div class="empty-icon">≡</div>
          <h3>Belum Ada Bagian Tata Cara</h3>
          <p>
            Belum ada informasi tata cara yang ditambahkan.
            Silakan tambahkan bagian tata cara terlebih dahulu.
          </p>
        </div>

        <!-- Daftar Bagian -->
        <div v-else-if="daftarBagian.length > 0" class="bagian-list">

          <article
            v-for="(bagian, index) in daftarBagian"
            :key="bagian.id"
            class="bagian-card"
          >
            <div class="bagian-number">
              {{ index + 1 }}
            </div>

            <div class="bagian-info">
              <h3>{{ bagian.judul }}</h3>

              <p v-if="bagian.deskripsi">
                {{ bagian.deskripsi }}
              </p>

              <span class="jumlah-isi">
                {{ bagian.daftar_isi?.length || 0 }} isi tata cara
              </span>
            </div>

            <div class="bagian-actions">
  <span
    class="status-label"
    :class="bagian.status_aktif ? 'status-aktif' : 'status-nonaktif'"
  >
    {{ bagian.status_aktif ? 'Aktif' : 'Nonaktif' }}
  </span>
  <button
  type="button"
  class="btn-edit"
  @click="mulaiEditBagian(bagian)"
>
  Edit Bagian
</button>

<button
  type="button"
  class="btn-hapus-isi"
  @click="hapusBagian(bagian)"
>
  Hapus Bagian
</button>

  <button
    type="button"
    class="btn-kelola-isi"
    @click="bukaKelolaIsi(bagian)"
  >
    Kelola Isi
  </button>
</div>
          </article>

        </div>



      </template>

    </section>

  </main>
</template>

<style scoped>
* {
  box-sizing: border-box;
}

.tata-cara-container {
  min-height: 100vh;
  padding: 30px;
  background: #f4f6f9;
  color: #263445;
  font-family: Arial, sans-serif;
}

/* Header */
.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  padding: 25px 28px;
  margin-bottom: 24px;
  background: #17365d;
  border-radius: 9px;
  color: white;
}

.header-content h1 {
  margin: 0 0 8px;
  font-size: 23px;
  font-weight: 700;
}

.header-content p {
  margin: 0;
  color: #dbe4ef;
  font-size: 13px;
  line-height: 1.6;
}

/* Tombol Kembali */
.btn-back {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 15px;
  background: white;
  color: #263445;
  border: 1px solid #dbe2ea;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s ease;
  white-space: nowrap;
}

.btn-back:hover {
  background: #f1f5f9;
}

/* Konten */
.content-section {
  padding: 25px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 9px;
  box-shadow: 0 2px 6px rgba(38, 52, 69, 0.03);
}

.section-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 22px;
}

.section-heading h2 {
  margin: 0 0 7px;
  font-size: 17px;
  color: #263445;
}

.section-heading p {
  margin: 0;
  color: #64748b;
  font-size: 13px;
  line-height: 1.6;
}

/* Data Kosong */
.empty-data {
  padding: 45px 25px;
  background: #f8fafc;
  border: 1px dashed #cbd5e1;
  border-radius: 8px;
  text-align: center;
}

.empty-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  margin: 0 auto 15px;
  background: #eaf0f6;
  color: #17365d;
  border-radius: 50%;
  font-size: 25px;
}

.empty-data h3 {
  margin: 0 0 8px;
  color: #334155;
  font-size: 15px;
}

.empty-data p {
  max-width: 420px;
  margin: 0 auto;
  color: #64748b;
  font-size: 13px;
  line-height: 1.7;
}

/* Daftar Bagian */
.bagian-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.bagian-card {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 18px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  transition: 0.2s ease;
}

.bagian-card:hover {
  border-color: #b8c6d6;
  background: #fbfcfe;
}

.bagian-number {
  display: flex;
  align-items: center;
  justify-content: center;
  flex: 0 0 38px;
  width: 38px;
  height: 38px;
  background: #eaf0f6;
  color: #17365d;
  border-radius: 7px;
  font-size: 14px;
  font-weight: 700;
}

.bagian-info {
  flex: 1;
  min-width: 0;
}

.bagian-info h3 {
  margin: 0 0 6px;
  color: #263445;
  font-size: 14px;
}

.bagian-info p {
  margin: 0 0 7px;
  color: #64748b;
  font-size: 13px;
  line-height: 1.6;
}

.jumlah-isi {
  color: #64748b;
  font-size: 12px;
}

/* Status */
.status-label {
  padding: 5px 10px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 600;
  white-space: nowrap;
}

.status-aktif {
  background: #e8f5e9;
  color: #28743b;
}

.status-nonaktif {
  background: #f1f5f9;
  color: #64748b;
}

/* Loading */
.loading {
  padding: 35px;
  text-align: center;
  color: #64748b;
  font-size: 13px;
}

.loader {
  width: 25px;
  height: 25px;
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

/* Notifikasi */
.success-message,
.error-message {
  padding: 12px 15px;
  border-radius: 6px;
  margin-bottom: 18px;
  font-size: 13px;
  white-space: pre-line;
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

/* Tombol Tambah */
.btn-add {
  padding: 10px 16px;
  background: #17365d;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  white-space: nowrap;
  transition: 0.2s ease;
}

.btn-add:hover {
  background: #244b78;
}

/* Form */
.form-container {
  padding: 22px;
  margin-bottom: 22px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}

.form-container h3 {
  margin: 0 0 20px;
  color: #263445;
  font-size: 16px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 17px;
  flex: 1;
}

.form-group label {
  color: #334155;
  font-size: 13px;
  font-weight: 600;
}

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 11px 12px;
  background: white;
  color: #263445;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  font-family: Arial, sans-serif;
  font-size: 13px;
  outline: none;
}

.form-group input:focus,
.form-group textarea:focus,
.form-group select:focus {
  border-color: #17365d;
  box-shadow: 0 0 0 2px rgba(23, 54, 93, 0.08);
}

.form-group textarea {
  resize: vertical;
}

.form-row {
  display: flex;
  gap: 18px;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 8px;
}

.btn-cancel,
.btn-save {
  padding: 10px 17px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
}

.btn-cancel {
  background: white;
  color: #475569;
  border: 1px solid #cbd5e1;
}

.btn-save {
  background: #17365d;
  color: white;
  border: 1px solid #17365d;
}

.btn-save:hover {
  background: #244b78;
}

.btn-save:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* Responsif */
@media (max-width: 600px) {
  .tata-cara-container {
    padding: 18px;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start;
    padding: 20px;
  }

  .header-content h1 {
    font-size: 20px;
  }

  .btn-back {
    width: 100%;
    justify-content: center;
  }

  .content-section {
    padding: 18px;
  }

  .bagian-card {
    align-items: flex-start;
    flex-wrap: wrap;
    padding: 15px;
  }

  .status-label {
    margin-left: 54px;
  }
  .section-heading {
  align-items: flex-start;
  flex-direction: column;
}

.btn-add {
  width: 100%;
}

.form-row {
  flex-direction: column;
  gap: 0;
}

.form-actions {
  flex-direction: column-reverse;
}

.btn-cancel,
.btn-save {
  width: 100%;
}

}

/* Tombol Kelola Isi */
.bagian-actions {
  display: flex;
  align-items: center;
  gap: 10px;
}

.btn-kelola-isi {
  padding: 8px 12px;
  background: #17365d;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
}

.btn-kelola-isi:hover {
  background: #244b78;
}

/* Panel Kelola Isi */
.isi-section {
  margin-top: 25px;
  padding: 22px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 9px;
}

.isi-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  margin-bottom: 20px;
}

.isi-header h2 {
  margin: 0 0 6px;
  font-size: 17px;
}

.isi-header p {
  margin: 0;
  color: #64748b;
  font-size: 13px;
}

.daftar-isi {
  margin-top: 25px;
}

.daftar-isi h3 {
  font-size: 15px;
  margin-bottom: 15px;
}

.isi-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 15px;
  margin-bottom: 10px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 7px;
}

.isi-card h4 {
  margin: 0 0 6px;
  font-size: 13px;
}

.isi-card p {
  margin: 0;
  color: #64748b;
  font-size: 12px;
  line-height: 1.6;
}

@media (max-width: 600px) {
  .bagian-actions {
    width: 100%;
    margin-left: 54px;
    flex-wrap: wrap;
  }

  .isi-header {
    align-items: flex-start;
  }

  .isi-card {
    flex-wrap: wrap;
  }
}

.isi-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn-hapus-isi {
  padding: 7px 10px;
  border: none;
  border-radius: 6px;
  background: #fee2e2;
  color: #b91c1c;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s;
  font-size: 11px;
}

.btn-hapus-isi:hover {
  background: #fecaca;
}

/* Tombol Edit */
.btn-edit {
  padding: 7px 10px;
  background: #dce8f5;
  color: #17365d;
  border: 1px solid #c4d5e8;
  border-radius: 6px;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s ease;
}

.btn-edit:hover {
  background: #17365d;
  color: white;
  border-color: #17365d;
}

/* Tombol Kelola Isi */
.btn-kelola-isi {
  padding: 7px 10px;
  background: #f2e8d5;
  color: #17365d;
  border: 1px solid #e7dbc3;
  border-radius: 6px;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
  transition: 0.2s ease;
}

.btn-kelola-isi:hover {
  background: #17365d;
  color: white;
  border-color: #17365d;
}

</style>
