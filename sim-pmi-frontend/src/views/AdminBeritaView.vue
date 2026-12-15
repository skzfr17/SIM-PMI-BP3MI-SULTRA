
<script setup>
import { ref, onMounted, watch } from 'vue'
import api from '../services/api'

const daftarBerita = ref([])
const loading = ref(false)
const menyimpan = ref(false)

const errorMessage = ref('')
const successMessage = ref('')
const formError = ref('')

const tampilkanForm = ref(false)

const modeForm = ref('tambah')
const idBeritaDiedit = ref(null)

const form = ref({
  judul: '',
  slug: '',
  kategori: 'Berita',
  ringkasan: '',
  isi: '',
  sumber: '',
  tanggal_publikasi: '',
  status: 'Draft',
  gambar: null,
})
watch(
  () => form.value.judul,
  (judul) => {
        form.value.slug = judul
        .toLowerCase()
        .normalize('NFD')
        .replace(/[\u0300-\u036f]/g, '')
        .replace(/[^a-z0-9]+/g, '-')
        .replace(/^-+|-+$/g, '')
    }
    )

const ambilBerita = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('admin/berita/')
    daftarBerita.value = response.data
  } catch (error) {
    console.error('Gagal mengambil berita:', error)

    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login tidak valid. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses.'
    } else {
      errorMessage.value = 'Gagal mengambil data berita.'
    }
  } finally {
    loading.value = false
  }
}

const pilihGambar = (event) => {
  form.value.gambar = event.target.files[0] || null
}

const editBerita = (berita) => {
  modeForm.value = 'edit'
  idBeritaDiedit.value = berita.id

  form.value = {
    judul: berita.judul,
    slug: berita.slug,
    kategori: berita.kategori,
    ringkasan: berita.ringkasan,
    isi: berita.isi,
    sumber: berita.sumber || '',
    tanggal_publikasi: berita.tanggal_publikasi
      ? new Date(berita.tanggal_publikasi).toISOString().slice(0, 16)
      : '',
    status: berita.status,
    gambar: null,
  }

  tampilkanForm.value = true
  successMessage.value = ''
  formError.value = ''
}

const hapusBerita = async (berita) => {
  const konfirmasi = window.confirm(
    `Apakah Anda yakin ingin menghapus berita "${berita.judul}"?`
  )

  if (!konfirmasi) return

  try {
    await api.delete(`admin/berita/${berita.id}/`)

    successMessage.value = 'Berita berhasil dihapus.'

    await ambilBerita()
  } catch (error) {
    console.error('Gagal menghapus berita:', error)

    if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk menghapus berita.'
    } else {
      errorMessage.value = 'Berita gagal dihapus. Silakan coba kembali.'
    }
  }
}

const resetForm = () => {
  form.value = {
    judul: '',
    slug: '',
    kategori: 'Berita',
    ringkasan: '',
    isi: '',
    sumber: '',
    tanggal_publikasi: '',
    status: 'Draft',
    gambar: null,
  }
}


const toggleFormBerita = () => {
  if (tampilkanForm.value) {
    tampilkanForm.value = false
    return
  }

  modeForm.value = 'tambah'
  idBeritaDiedit.value = null
  resetForm()

  formError.value = ''
  errorMessage.value = ''
  successMessage.value = ''

  tampilkanForm.value = true
}


const tambahBerita = async () => {
    formError.value = ''
  if (
    !form.value.judul.trim() ||
    !form.value.slug.trim() ||
    !form.value.kategori ||
    !form.value.ringkasan.trim() ||
    !form.value.isi.trim() ||
    !form.value.sumber.trim() ||
    !form.value.status
  ) {
    formError.value = 'Semua kolom wajib diisi, kecuali gambar dan tanggal publikasi untuk Draft.'
    return
  }

  if (
    form.value.status === 'Published' &&
    !form.value.tanggal_publikasi
  ) {
    formError.value = 'Tanggal publikasi wajib diisi untuk berita Published.'
    return
  }
  menyimpan.value = true
  formError.value = ''
  successMessage.value = ''

  try {
    const data = new FormData()

    data.append('judul', form.value.judul)
    data.append('slug', form.value.slug)
    data.append('kategori', form.value.kategori)
    data.append('ringkasan', form.value.ringkasan)
    data.append('isi', form.value.isi)
    data.append('sumber', form.value.sumber)
    data.append('status', form.value.status)

    if (form.value.tanggal_publikasi) {
      data.append(
        'tanggal_publikasi',
        form.value.tanggal_publikasi
      )
    }

    if (form.value.gambar) {
      data.append('gambar', form.value.gambar)
    }

    if (modeForm.value === 'edit') {
        await api.patch(`admin/berita/${idBeritaDiedit.value}/`, data, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
        })
    } else {
        await api.post('admin/berita/', data, {
            headers: {
                'Content-Type': 'multipart/form-data',
            },
        })
    }

    successMessage.value = modeForm.value === 'edit'
        ? 'Berita berhasil diperbarui.'
        : 'Berita berhasil ditambahkan.'

    tampilkanForm.value = false
    modeForm.value = 'tambah'
    idBeritaDiedit.value = null
    resetForm()

    await ambilBerita()

  } catch (error) {
    console.error('Gagal menambahkan berita:', error)

    const detail = error.response?.data

    if (detail && typeof detail === 'object') {
      formError.value = JSON.stringify(detail)
    } else {
      formError.value = 'Berita gagal disimpan. Silakan coba kembali.'
    }
  } finally {
    menyimpan.value = false
  }
}

onMounted(() => {
  ambilBerita()
})
</script>

<template>
  <main class="berita-container">
    <header class="page-header">
    <div>
        <h1>Manajemen Berita</h1>
        <p>Kelola berita dan informasi BP3MI Sulawesi Tenggara.</p>
    </div>

    <button
        type="button"
        class="btn-back"
        @click="$router.push('/dashboard')"
    >
        ← Kembali ke Dashboard
    </button>
</header>

    <section class="content-card">
        <div class="section-header">
            <div>
                <h2>Daftar Berita</h2>
                <p>Daftar berita dan informasi yang dikelola oleh BP3MI Sulawesi Tenggara.</p>
            </div>

            <button
                class="btn-primary"
                @click="toggleFormBerita"
            >
                {{ tampilkanForm ? 'Tutup Formulir' : '+ Tambah Berita' }}
            </button>
        </div>
    </section>

    <div v-if="successMessage" class="alert alert-success">
        {{ successMessage }}
    </div>

    <div v-if="errorMessage" class="alert alert-error">
        {{ errorMessage }}
    </div>

    <!-- Form Tambah Berita -->
     <section v-if="tampilkanForm" class="content-card form-card">
        <div class="section-header">
            <div>
                <h2>
                    {{ modeForm === 'edit' ? 'Formulir Edit Berita' : 'Formulir Tambah Berita' }}
                </h2>
                <p>Lengkapi informasi berita yang akan dikelola.</p>
            </div>
        </div>

    <form @submit.prevent="tambahBerita" novalidate class="berita-form">


<div class="form-grid">

  <div class="form-group">
    <label>Judul Berita</label>
    <input v-model="form.judul" type="text" required>
  </div>

  <div class="form-group">
    <label>Slug</label>
    <input
      v-model="form.slug"
      type="text"
      placeholder="contoh-judul-berita"
      required
    >
  </div>

  <div class="form-group">
    <label>Kategori</label>
    <select v-model="form.kategori" required>
      <option value="Berita">Berita</option>
      <option value="Pengumuman">Pengumuman</option>
      <option value="Kegiatan">Kegiatan</option>
      <option value="Informasi PMI">Informasi PMI</option>
    </select>
  </div>

  <div class="form-group">
    <label>Status Berita</label>
    <select v-model="form.status" required>
      <option value="Draft">Draft</option>
      <option value="Published">Published</option>
    </select>
  </div>

  <div class="form-group full-width">
    <label>Ringkasan Berita</label>
    <textarea v-model="form.ringkasan" rows="3" required></textarea>
  </div>

  <div class="form-group full-width">
    <label>Isi Berita</label>
    <textarea v-model="form.isi" rows="6" required></textarea>
  </div>

  <div class="form-group">
    <label>Sumber Berita</label>
    <input v-model="form.sumber" type="text" required>
  </div>

  <div class="form-group">
    <label>Tanggal Publikasi</label>
    <input
      v-model="form.tanggal_publikasi"
      type="datetime-local"
      :required="form.status === 'Published'"
    >
    <small v-if="form.status === 'Published'" class="field-hint">
      Tanggal publikasi wajib diisi untuk berita Published.
    </small>
  </div>

  <div class="form-group full-width">
    <label>Gambar Berita</label>
    <input
      type="file"
      accept="image/*"
      @change="pilihGambar"
    >
  </div>

</div>


  <p v-if="formError" class="form-error">
    {{ formError }}
  </p>

  <div class="form-actions">
    <button
      type="submit"
      class="btn-primary"
      :disabled="menyimpan"
    >
      {{ menyimpan ? 'Menyimpan...' : 'Simpan Berita' }}
    </button>

    <button
      type="button"
      class="btn-secondary"
      @click="tampilkanForm = false"
      :disabled="menyimpan"
    >
      Batal
    </button>
  </div>

</form>
    

    </section>

    <hr>

    <!-- Daftar Berita -->
    <p v-if="loading">Memuat data berita...</p>

    <p v-else-if="errorMessage">
      {{ errorMessage }}
    </p>

    <p v-else-if="daftarBerita.length === 0">
      Belum ada berita.
    </p>

    
<div v-else class="table-wrapper">
  <table class="berita-table">
    <thead>
      <tr>
        <th>No.</th>
        <th>Judul Berita</th>
        <th>Kategori</th>
        <th>Status</th>
        <th>Tanggal Publikasi</th>
        <th>Aksi</th>
      </tr>
    </thead>

    <tbody>
      <tr
        v-for="(berita, index) in daftarBerita"
        :key="berita.id"
      >
        <td>{{ index + 1 }}</td>
        <td class="judul-berita">{{ berita.judul }}</td>
        <td>{{ berita.kategori }}</td>
        <td>
          <span
            :class="[
              'status-badge',
              berita.status === 'Published' ? 'status-published' : 'status-draft'
            ]"
          >
            {{ berita.status }}
          </span>
        </td>
        <td>
          {{ berita.tanggal_publikasi
            ? new Date(berita.tanggal_publikasi).toLocaleDateString('id-ID')
            : '-' }}
        </td>
        <td>
          <div class="action-buttons">
            <button
              class="btn-edit"
              @click="editBerita(berita)"
            >
              Edit
            </button>

            <button
              class="btn-delete"
              @click="hapusBerita(berita)"
            >
              Hapus
            </button>
          </div>
        </td>
      </tr>
    </tbody>
  </table>
</div>

  </main>
</template>



<style scoped>
/* ==============================
   KERANGKA HALAMAN
============================== */

.berita-container {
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

.form-card {
  margin-top: 20px;
}

.berita-form {
  width: 100%;
  margin-top: 24px;
}

/* ==============================
   NOTIFIKASI
============================== */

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

/* ==============================
   FORMULIR BERITA
============================== */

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

.form-group input[type="file"] {
  padding: 9px;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  border-color: #17365d;
  box-shadow: 0 0 0 3px rgba(23, 54, 93, 0.1);
}

.field-hint {
  color: #c0392b;
  font-size: 12px;
}

/* ==============================
   TOMBOL FORMULIR
============================== */

.form-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 25px;
  padding-top: 20px;
  border-top: 1px solid #edf0f4;
}

.btn-primary,
.btn-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 40px;
  padding: 10px 19px;
  border: none;
  border-radius: 7px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s, transform 0.2s;
}

.btn-primary {
  background: #17365d;
  color: #fff;
}

.btn-primary:hover {
  background: #102744;
}

.btn-secondary {
  background: #e9edf2;
  color: #263445;
}

.btn-secondary:hover {
  background: #dce2e9;
}

.btn-primary:disabled,
.btn-secondary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* ==============================
   TABEL BERITA
============================== */

.table-wrapper {
  width: 100%;
  margin-top: 20px;
  overflow-x: auto;
  border: 1px solid #e1e6ed;
  border-radius: 9px;
}

.berita-table {
  width: 100%;
  min-width: 750px;
  border-collapse: collapse;
  background: #fff;
  font-size: 13px;
}

.berita-table thead {
  background: #17365d;
  color: #fff;
}

.berita-table th {
  padding: 15px 14px;
  text-align: left;
  font-weight: 600;
  white-space: nowrap;
}

.berita-table td {
  padding: 14px;
  border-bottom: 1px solid #edf0f4;
  color: #465365;
  vertical-align: middle;
}

.berita-table tbody tr:hover {
  background: #f7f9fc;
}

.berita-table tbody tr:last-child td {
  border-bottom: none;
}

.judul-berita {
  min-width: 200px;
  max-width: 300px;
  color: #263445 !important;
  font-weight: 600;
}

/* ==============================
   STATUS BERITA
============================== */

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

/* ==============================
   TOMBOL AKSI TABEL
============================== */

.action-buttons {
  display: flex;
  align-items: center;
  gap: 7px;
}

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

/* ==============================
   RESPONSIVE
============================== */

@media (max-width: 700px) {
  .berita-container {
    padding: 16px;
  }

  .page-header {
    padding: 20px;
  }

  .page-header h1 {
    font-size: 21px;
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

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  column-gap: 24px;
  row-gap: 24px;
  align-items: start;
}

  .form-group.full-width {
    grid-column: 1;
  }

  .form-actions {
    flex-direction: column;
  }

  .form-actions button {
    width: 100%;
  }
}
</style>
