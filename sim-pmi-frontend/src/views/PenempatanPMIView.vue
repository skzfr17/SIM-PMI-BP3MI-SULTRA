<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const dataPenempatan = ref([])
const dataPMI = ref([])

const loading = ref(false)
const errorMessage = ref('')
const pesanSukses = ref('')

const tampilForm = ref(false)
const sedangMenyimpan = ref(false)

const modeEdit = ref(false)
const idPenempatanDiedit = ref(null)

const formPenempatan = ref({
  pmi: '',
  negara_penempatan: '',
  jabatan: '',
  tahun_penempatan: '',
})

const ambilDataPenempatan = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const [responsePenempatan, responsePMI] = await Promise.all([
      api.get('admin/penempatan-pmi/'),
      api.get('admin/data-pmi/'),
    ])

    dataPenempatan.value = responsePenempatan.data
    dataPMI.value = responsePMI.data
  } catch (error) {
    console.error('Gagal mengambil data penempatan PMI:', error)

    errorMessage.value =
      'Data penempatan PMI gagal dimuat. Silakan coba kembali.'
  } finally {
    loading.value = false
  }
}

const bukaFormTambah = () => {
  modeEdit.value = false
  idPenempatanDiedit.value = null

  formPenempatan.value = {
    pmi: '',
    negara_penempatan: '',
    jabatan: '',
    tahun_penempatan: '',
  }

  tampilForm.value = true
}

const bukaFormEdit = (penempatan) => {
  modeEdit.value = true
  idPenempatanDiedit.value = penempatan.id

  formPenempatan.value = {
    pmi: penempatan.pmi,
    negara_penempatan: penempatan.negara_penempatan,
    jabatan: penempatan.jabatan,
    tahun_penempatan: penempatan.tahun_penempatan,
  }

  tampilForm.value = true
}

const simpanDataPenempatan = async () => {
  sedangMenyimpan.value = true

  try {
    if (modeEdit.value) {
      await api.put(
        `admin/penempatan-pmi/${idPenempatanDiedit.value}/`,
        formPenempatan.value
      )

      pesanSukses.value = 'Riwayat penempatan PMI berhasil diperbarui.'
    } else {
      await api.post(
        'admin/penempatan-pmi/',
        formPenempatan.value
      )

      pesanSukses.value = 'Riwayat penempatan PMI berhasil ditambahkan.'
    }

    tampilForm.value = false
    modeEdit.value = false
    idPenempatanDiedit.value = null

    await ambilDataPenempatan()
  } catch (error) {
    console.error('Gagal menyimpan penempatan PMI:', error)

    alert(
      'Riwayat penempatan PMI gagal disimpan. Periksa kembali data dan koneksi backend.'
    )
  } finally {
    sedangMenyimpan.value = false
  }
}

const hapusDataPenempatan = async (penempatan) => {
  const konfirmasi = confirm(
    `Apakah Anda yakin ingin menghapus riwayat penempatan ${penempatan.nama_pmi || 'PMI ini'} di ${penempatan.negara_penempatan}?`
  )

  if (!konfirmasi) return

  try {
    await api.delete(
      `admin/penempatan-pmi/${penempatan.id}/`
    )

    pesanSukses.value = 'Riwayat penempatan PMI berhasil dihapus.'

    await ambilDataPenempatan()
  } catch (error) {
    console.error('Gagal menghapus penempatan PMI:', error)

    alert(
      'Riwayat penempatan PMI gagal dihapus. Silakan coba kembali.'
    )
  }
}

onMounted(() => {
  ambilDataPenempatan()
})

</script>

<template>
  <div class="pmi-container">

    <nav class="breadcrumb">
      <RouterLink to="/dashboard">Dashboard</RouterLink>
      <span>›</span>
      <RouterLink to="/dashboard/data-pmi">Kelola Data PMI</RouterLink>
      <span>›</span>
      <span class="breadcrumb-current">Penempatan PMI</span>

    </nav>

    <!-- HEADER HALAMAN -->
    <div class="page-header">
      <div>
        <h1>Kelola Penempatan PMI</h1>
        <p>Pengelolaan riwayat penempatan Pekerja Migran Indonesia.</p>
      </div>
    </div>

    <!-- PESAN SUKSES -->
    <div v-if="pesanSukses" class="success-message">
      <span>{{ pesanSukses }}</span>

      <button
        type="button"
        @click="pesanSukses = ''"
        class="btn-close"
      >
        ×
      </button>
    </div>

    <!-- PANEL DATA -->
    <div class="pmi-content">
      <div class="section-header">
        <div>
          <h2>Daftar Riwayat Penempatan PMI</h2>
          <p>Kelola informasi negara, jabatan, dan tahun penempatan PMI.</p>
        </div>

        <button
          type="button"
          @click="bukaFormTambah"
          class="btn-primary"
        >
          + Tambah Penempatan
        </button>
      </div>

      <!-- FORM TAMBAH / EDIT -->
      <div v-if="tampilForm" class="form-container">
        <div class="form-header">
          <h3>{{ modeEdit ? 'Edit Penempatan PMI' : 'Tambah Penempatan PMI' }}</h3>
          <p>Lengkapi informasi riwayat penempatan PMI.</p>
        </div>

        <form @submit.prevent="simpanDataPenempatan">

          <div class="form-grid">

            <div class="form-group">
              <label>Nama PMI</label>
              <select v-model="formPenempatan.pmi" required>
                <option value="">Pilih Nama PMI</option>

                <option
                  v-for="pmi in dataPMI"
                  :key="pmi.id"
                  :value="pmi.id"
                >
                  {{ pmi.nama_lengkap }}
                </option>
              </select>
            </div>

            <div class="form-group">
              <label>Negara Penempatan</label>
              <input
                v-model="formPenempatan.negara_penempatan"
                type="text"
                placeholder="Masukkan negara penempatan"
                required
              />
            </div>

            <div class="form-group">
              <label>Jabatan</label>
              <input
                v-model="formPenempatan.jabatan"
                type="text"
                placeholder="Masukkan jabatan atau pekerjaan"
                required
              />
            </div>

            <div class="form-group">
              <label>Tahun Penempatan</label>
              <input
                v-model.number="formPenempatan.tahun_penempatan"
                type="number"
                min="1900"
                :max="new Date().getFullYear() + 10"
                placeholder="Contoh: 2026"
                required
              />
            </div>

          </div>

          <!-- TOMBOL FORM -->
          <div class="form-actions">
            <button
              type="button"
              class="btn-cancel"
              @click="tampilForm = false"
            >
              Batal
            </button>

            <button
              type="submit"
              class="btn-save"
              :disabled="sedangMenyimpan"
            >
              {{ sedangMenyimpan ? 'Menyimpan...' : 'Simpan Data' }}
            </button>
          </div>

        </form>
      </div>

      <!-- STATUS DATA -->
      <div v-if="loading" class="loading">
        Memuat data penempatan PMI...
      </div>

      <div v-else-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </div>

      <div v-else-if="dataPenempatan.length === 0" class="empty-data">
        Belum ada riwayat penempatan PMI.
      </div>

      <!-- TABEL DATA -->
      <div v-else class="program-list">
        <table class="data-table">

          <thead>
            <tr>
              <th>No.</th>
              <th>Nama PMI</th>
              <th>Negara Penempatan</th>
              <th>Jabatan</th>
              <th>Tahun Penempatan</th>
              <th>Aksi</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="(penempatan, index) in dataPenempatan"
              :key="penempatan.id"
            >
              <td>{{ index + 1 }}</td>
              <td class="nama-pmi">{{ penempatan.nama_pmi }}</td>
              <td>{{ penempatan.negara_penempatan }}</td>
              <td>{{ penempatan.jabatan }}</td>
              <td>{{ penempatan.tahun_penempatan }}</td>

              <td>
                <div class="action-buttons">
                  <button
                    type="button"
                    class="btn-edit"
                    @click="bukaFormEdit(penempatan)"
                  >
                    Edit
                  </button>

                  <button
                    type="button"
                    class="btn-delete"
                    @click="hapusDataPenempatan(penempatan)"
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
* {
  box-sizing: border-box;
}

.pmi-container {
  min-height: 100vh;
  padding: 30px;
  background: #f4f6f9;
  color: #263445;
  font-family: Arial, sans-serif;
}

/* HEADER */
.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  margin-bottom: 25px;
  padding: 22px 25px;
  background: #17365d;
  color: white;
  border-left: 5px solid #d6a638;
  border-radius: 8px;
}

.page-header h1 {
  margin: 0 0 7px;
  font-size: 24px;
}

.page-header p {
  margin: 0;
  color: #dce4ed;
  font-size: 14px;
}

/* PANEL KONTEN */
.pmi-content {
  padding: 25px;
  background: white;
  border: 1px solid #e0e5eb;
  border-radius: 8px;
}

.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 22px;
}

.section-header h2 {
  margin: 0 0 6px;
  color: #17365d;
  font-size: 20px;
}

.section-header p {
  margin: 0;
  color: #718096;
  font-size: 13px;
}

.btn-primary {
  padding: 10px 16px;
  border: none;
  border-radius: 5px;
  background: #17365d;
  color: white;
  cursor: pointer;
}

.btn-primary:hover {
  background: #244b78;
}

/* PESAN */
.success-message {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  padding: 12px 16px;
  border: 1px solid #b7dfc3;
  border-radius: 5px;
  background: #eaf7ee;
  color: #246b3c;
}

.btn-close {
  border: none;
  background: transparent;
  color: inherit;
  font-size: 20px;
  cursor: pointer;
}

/* FORM */
.form-container {
  margin-bottom: 25px;
  padding: 22px;
  border: 1px solid #dce3eb;
  border-radius: 7px;
  background: #fbfcfe;
}

.form-header {
  margin-bottom: 22px;
  padding-bottom: 15px;
  border-bottom: 1px solid #e1e6ed;
}

.form-header h3 {
  margin: 0 0 6px;
  color: #17365d;
  font-size: 18px;
}

.form-header p {
  margin: 0;
  color: #718096;
  font-size: 13px;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 18px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-group label {
  color: #263445;
  font-size: 13px;
  font-weight: 600;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 11px 12px;
  border: 1px solid #ccd5df;
  border-radius: 5px;
  background: white;
  color: #263445;
  font-size: 13px;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: #17365d;
  box-shadow: 0 0 0 2px rgba(23, 54, 93, 0.1);
}

/* TOMBOL FORM */
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 25px;
  padding-top: 18px;
  border-top: 1px solid #e1e6ed;
}

.btn-cancel,
.btn-save {
  padding: 10px 18px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}

.btn-cancel {
  background: #e8edf2;
  color: #263445;
}

.btn-save {
  background: #17365d;
  color: white;
}

.btn-save:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* TABEL */
.program-list {
  width: 100%;
  overflow-x: auto;
  margin-top: 20px;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
  white-space: nowrap;
}

.data-table th {
  padding: 13px 12px;
  background: #17365d;
  color: white;
  text-align: left;
  font-weight: 600;
}

.data-table td {
  padding: 12px;
  border-bottom: 1px solid #e5e9ef;
  vertical-align: top;
}

.data-table tbody tr:hover {
  background: #f6f8fb;
}

.nama-pmi {
  font-weight: 600;
  color: #17365d;
}

.action-buttons {
  display: flex;
  gap: 7px;
}

.btn-edit {
  padding: 7px 12px;
  border: none;
  border-radius: 5px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
  background: #e8eef7;
  color: #17365d;
}

.btn-edit:hover {
  background: #d5e1f1;
}

.btn-delete {
  padding: 7px 12px;
  border: none;
  border-radius: 5px;
  border-radius: 5px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
  background: #fbe9e7;
  color: #b83227;
}

.btn-delete:hover {
  background: #f5d4d0;
}

/* STATUS */
.loading,
.empty-data,
.error-message {
  padding: 25px;
  text-align: center;
  font-size: 14px;
}

.loading,
.empty-data {
  color: #718096;
}

.error-message {
  color: #c0392b;
}

/* RESPONSIVE */
@media (max-width: 768px) {
  .pmi-container {
    padding: 15px;
  }

  .page-header,
  .section-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .form-grid {
    grid-template-columns: 1fr;
  }

  .pmi-content {
    padding: 15px;
  }
}


/* BREADCRUMB */
.breadcrumb {
  display: flex;
  align-items: center;
  gap: 9px;
  margin: 0 0 16px 2px;
  font-size: 13px;
}

.breadcrumb a {
  color: #64748b;
  text-decoration: none;
  transition: color 0.2s ease;
}

.breadcrumb a:hover {
  color: #17365d;
}

.breadcrumb span {
  color: #94a3b8;
}

.breadcrumb .breadcrumb-current {
  color: #17365d;
  font-weight: 600;
}

</style>