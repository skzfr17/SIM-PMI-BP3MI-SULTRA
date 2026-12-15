
<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const daftarKlasifikasi = ref([])
const loading = ref(false)
const menyimpan = ref(false)
const errorMessage = ref('')
const suksesMessage = ref('')

const formTerbuka = ref(false)
const modeEdit = ref(false)
const idEdit = ref(null)

const form = ref({
  kode_klasifikasi: '',
  jenis_arsip: '',
  klasifikasi_induk: null,
  klasifikasi_keamanan: 'Biasa/Terbuka',
})

const pilihanKeamanan = [
  'Biasa/Terbuka',
  'Terbatas',
  'Rahasia',
  'Sangat Rahasia',
]

const ambilDataKlasifikasi = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('admin/arsip/klasifikasi/')
    daftarKlasifikasi.value = response.data
  } catch (error) {
    console.error('Gagal mengambil klasifikasi:', error)
    errorMessage.value =
      error.response?.data?.detail ||
      'Data klasifikasi gagal dimuat.'
  } finally {
    loading.value = false
  }
}

const resetForm = () => {
  form.value = {
    kode_klasifikasi: '',
    jenis_arsip: '',
    klasifikasi_induk: null,
    klasifikasi_keamanan: 'Biasa/Terbuka',
  }

  modeEdit.value = false
  idEdit.value = null
}

const bukaFormTambah = () => {
  resetForm()
  suksesMessage.value = ''
  errorMessage.value = ''
  formTerbuka.value = true
}

const bukaFormEdit = (data) => {
  resetForm()

  modeEdit.value = true
  idEdit.value = data.id

  form.value = {
    kode_klasifikasi: data.kode_klasifikasi,
    jenis_arsip: data.jenis_arsip,
    klasifikasi_induk: data.klasifikasi_induk || null,
    klasifikasi_keamanan: data.klasifikasi_keamanan,
  }

  suksesMessage.value = ''
  errorMessage.value = ''
  formTerbuka.value = true
}

const simpanKlasifikasi = async () => {
  errorMessage.value = ''
  suksesMessage.value = ''

  if (!form.value.kode_klasifikasi.trim()) {
    errorMessage.value = 'Kode klasifikasi wajib diisi.'
    return
  }

  if (!form.value.jenis_arsip.trim()) {
    errorMessage.value = 'Jenis arsip wajib diisi.'
    return
  }

  menyimpan.value = true

  const payload = {
    ...form.value,
    kode_klasifikasi: form.value.kode_klasifikasi.trim(),
    jenis_arsip: form.value.jenis_arsip.trim(),
    klasifikasi_induk: form.value.klasifikasi_induk || null,
  }

  try {
    if (modeEdit.value) {
      await api.put(
        `admin/arsip/klasifikasi/${idEdit.value}/`,
        payload
      )

      suksesMessage.value = 'Klasifikasi berhasil diperbarui.'
    } else {
      await api.post('admin/arsip/klasifikasi/', payload)

      suksesMessage.value = 'Klasifikasi berhasil ditambahkan.'
    }

    formTerbuka.value = false
    resetForm()
    await ambilDataKlasifikasi()
  } catch (error) {
    console.error('Gagal menyimpan klasifikasi:', error)

    const dataError = error.response?.data

    if (dataError && typeof dataError === 'object') {
      errorMessage.value = Object.entries(dataError)
        .map(([field, messages]) =>
          `${field}: ${Array.isArray(messages) ? messages.join(', ') : messages}`
        )
        .join(' | ')
    } else {
      errorMessage.value = 'Klasifikasi gagal disimpan.'
    }
  } finally {
    menyimpan.value = false
  }
}

const hapusKlasifikasi = async (data) => {
  const yakin = window.confirm(
    `Apakah Anda yakin ingin menghapus klasifikasi "${data.jenis_arsip}"?`
  )

  if (!yakin) return

  errorMessage.value = ''
  suksesMessage.value = ''

  try {
    await api.delete(`admin/arsip/klasifikasi/${data.id}/`)

    suksesMessage.value = 'Klasifikasi berhasil dihapus.'
    await ambilDataKlasifikasi()
  } catch (error) {
    console.error('Gagal menghapus klasifikasi:', error)

    errorMessage.value =
      error.response?.data?.detail ||
      'Klasifikasi tidak dapat dihapus. Pastikan klasifikasi tidak sedang digunakan oleh berkas atau klasifikasi turunan.'
  }
}

onMounted(() => {
  ambilDataKlasifikasi()
})
</script>

<template>
  <div class="arsip-container">

    <div class="page-header">
      <div>
        <h2>Klasifikasi Arsip</h2>
        <p>
          Pengelolaan kode dan klasifikasi keamanan arsip BP3MI
          Sulawesi Tenggara.
        </p>
      </div>

      <button class="btn-primary" @click="bukaFormTambah">
        + Tambah Klasifikasi
      </button>
    </div>

    <div v-if="suksesMessage" class="alert-success">
      {{ suksesMessage }}
    </div>

    <div v-if="errorMessage" class="alert-error">
      {{ errorMessage }}
    </div>

    <!-- Form Tambah dan Edit -->
    <div v-if="formTerbuka" class="content-area form-area">
      <div class="form-heading">
        <h3>
          {{ modeEdit ? 'Edit Klasifikasi Arsip' : 'Tambah Klasifikasi Arsip' }}
        </h3>

        <button
          class="btn-close"
          @click="formTerbuka = false"
        >
          ×
        </button>
      </div>

      <form @submit.prevent="simpanKlasifikasi">
        <div class="form-grid">

          <div class="form-group">
            <label>Kode Klasifikasi *</label>
            <input
              v-model="form.kode_klasifikasi"
              type="text"
              placeholder="Contoh: 000.1"
              required
            />
          </div>

          <div class="form-group">
            <label>Jenis Arsip *</label>
            <input
              v-model="form.jenis_arsip"
              type="text"
              placeholder="Masukkan jenis arsip"
              required
            />
          </div>

          <div class="form-group">
            <label>Klasifikasi Induk</label>
            <select v-model="form.klasifikasi_induk">
              <option :value="null">Tidak ada (Klasifikasi Utama)</option>

              <option
                v-for="item in daftarKlasifikasi.filter(
                  item => item.id !== idEdit
                )"
                :key="item.id"
                :value="item.id"
              >
                {{ item.kode_klasifikasi }} - {{ item.jenis_arsip }}
              </option>
            </select>
          </div>

          <div class="form-group">
            <label>Klasifikasi Keamanan *</label>
            <select v-model="form.klasifikasi_keamanan" required>
              <option
                v-for="pilihan in pilihanKeamanan"
                :key="pilihan"
                :value="pilihan"
              >
                {{ pilihan }}
              </option>
            </select>
          </div>

        </div>

        <div class="form-actions">
          <button
            type="button"
            class="btn-secondary"
            @click="formTerbuka = false"
          >
            Batal
          </button>

          <button
            type="submit"
            class="btn-primary"
            :disabled="menyimpan"
          >
            {{ menyimpan ? 'Menyimpan...' : 'Simpan' }}
          </button>
        </div>
      </form>
    </div>

    <!-- Daftar Klasifikasi -->
    <div class="content-area">
      <div class="section-header">
        <div>
          <h3>Data Klasifikasi Arsip</h3>
          <p>Daftar kode dan jenis klasifikasi arsip yang tersimpan.</p>
        </div>

        <button class="btn-reload" @click="ambilDataKlasifikasi">
          Muat Ulang
        </button>
      </div>

      <div v-if="loading" class="empty-state">
        Memuat data klasifikasi...
      </div>

      <div
        v-else-if="daftarKlasifikasi.length === 0"
        class="empty-state"
      >
        Belum ada data klasifikasi arsip.
      </div>

      <div v-else class="table-wrapper">
        <table>
          <thead>
            <tr>
              <th>No.</th>
              <th>Kode Klasifikasi</th>
              <th>Jenis Arsip</th>
              <th>Klasifikasi Induk</th>
              <th>Keamanan</th>
              <th>Aksi</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="(item, index) in daftarKlasifikasi"
              :key="item.id"
            >
              <td>{{ index + 1 }}</td>

              <td>
                <strong>{{ item.kode_klasifikasi }}</strong>
              </td>

              <td>{{ item.jenis_arsip }}</td>

              <td>
                {{ item.nama_klasifikasi_induk || '-' }}
              </td>

              <td>
                <span class="badge-keamanan">
                  {{ item.klasifikasi_keamanan }}
                </span>
              </td>

              <td>
                <div class="action-buttons">
                  <button
                    class="btn-edit"
                    @click="bukaFormEdit(item)"
                  >
                    Edit
                  </button>

                  <button
                    class="btn-delete"
                    @click="hapusKlasifikasi(item)"
                  >
                    Hapus
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

  </div>
</template>

<style scoped>
.arsip-container {
  padding: 24px;
  color: #243247;
}

.page-header,
.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
}

.page-header {
  margin-bottom: 24px;
}

.page-header h2 {
  margin: 0 0 8px;
  font-size: 24px;
  font-weight: 700;
}

.page-header p,
.section-header p {
  margin: 0;
  color: #718096;
  font-size: 14px;
}

.content-area {
  padding: 20px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  margin-bottom: 24px;
}

.section-header {
  margin-bottom: 20px;
}

.section-header h3,
.form-heading h3 {
  margin: 0 0 6px;
  font-size: 18px;
}

.form-area {
  border-top: 3px solid #c49a42;
}

.form-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 22px;
}

.btn-primary,
.btn-reload,
.btn-secondary,
.btn-close,
.btn-edit,
.btn-delete {
  border: none;
  border-radius: 6px;
  padding: 10px 15px;
  font-weight: 600;
  cursor: pointer;
}

.btn-primary {
  background: #17365d;
  color: white;
}

.btn-primary:hover {
  background: #254b75;
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-reload {
  background: #edf2f7;
  color: #334e68;
}

.btn-secondary {
  background: #e2e8f0;
  color: #334155;
}

.btn-close {
  background: transparent;
  font-size: 24px;
  color: #64748b;
  padding: 2px 8px;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-group label {
  font-size: 13px;
  font-weight: 600;
  color: #334155;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 11px 12px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  font-size: 13px;
  color: #334155;
  background: white;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: #17365d;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 24px;
}

.table-wrapper {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}

th {
  padding: 14px 12px;
  background: #17365d;
  color: white;
  text-align: left;
  white-space: nowrap;
}

td {
  padding: 14px 12px;
  border-bottom: 1px solid #e2e8f0;
  vertical-align: middle;
}

.badge-keamanan {
  display: inline-block;
  padding: 5px 10px;
  border-radius: 20px;
  background: #edf2f7;
  color: #334e68;
  font-size: 11px;
  white-space: nowrap;
}

.action-buttons {
  display: flex;
  gap: 7px;
}

.btn-edit {
  background: #fff5df;
  color: #8b6825;
  padding: 7px 11px;
}

.btn-delete {
  background: #fef2f2;
  color: #b91c1c;
  padding: 7px 11px;
}

.empty-state {
  padding: 35px;
  text-align: center;
  color: #718096;
}

.alert-success,
.alert-error {
  padding: 12px 16px;
  border-radius: 6px;
  margin-bottom: 18px;
  font-size: 13px;
}

.alert-success {
  background: #f0fdf4;
  border: 1px solid #bbf7d0;
  color: #166534;
}

.alert-error {
  background: #fef2f2;
  border: 1px solid #fecaca;
  color: #b91c1c;
}

@media (max-width: 700px) {
  .page-header,
  .section-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .form-grid {
    grid-template-columns: 1fr;
  }
}
</style>
