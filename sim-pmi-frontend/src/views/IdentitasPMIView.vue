<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const dataPMI = ref([])
const loading = ref(false)
const errorMessage = ref('')
const pesanSukses = ref('')


const tampilForm = ref(false)
const sedangMenyimpan = ref(false)

const modeEdit = ref(false)
const idPMIDiedit = ref(null)

const formPMI = ref({
  nama_lengkap: '',
  nik: '',
  nomor_paspor: '',
  jenis_kelamin: '',
  tanggal_lahir: '',
  nomor_hp: '',
  kabupaten_kota: '',
})


const ambilDataPMI = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('admin/data-pmi/')

    dataPMI.value = response.data
  } catch (error) {
    console.error('Gagal mengambil Data PMI:', error)
    errorMessage.value = 'Data PMI gagal dimuat. Silakan coba kembali.'
  } finally {
    loading.value = false
  }
}

const bukaFormTambah = () => {
  modeEdit.value = false
  idPMIDiedit.value = null

  formPMI.value = {
  nama_lengkap: '',
  nik: '',
  nomor_paspor: '',
  jenis_kelamin: '',
  tanggal_lahir: '',
  nomor_hp: '',
  kabupaten_kota: '',
}


  tampilForm.value = true
}



const bukaFormEdit = (pmi) => {
  modeEdit.value = true
  idPMIDiedit.value = pmi.id

  formPMI.value = {
  nama_lengkap: pmi.nama_lengkap,
  nik: pmi.nik || '',
  nomor_paspor: pmi.nomor_paspor || '',
  jenis_kelamin: pmi.jenis_kelamin,
  tanggal_lahir: pmi.tanggal_lahir || '',
  nomor_hp: pmi.nomor_hp || '',
  kabupaten_kota: pmi.kabupaten_kota,
}


  tampilForm.value = true
}

const simpanDataPMI = async () => {
  sedangMenyimpan.value = true

  try {
    if (modeEdit.value) {
      await api.put(
        `admin/data-pmi/${idPMIDiedit.value}/`,
        formPMI.value
      )

      pesanSukses.value = 'Data identitas PMI berhasil diperbarui.'
    } else {
      await api.post(
        'admin/data-pmi/',
        formPMI.value
      )

      pesanSukses.value = 'Data identitas PMI berhasil ditambahkan.'
    }

    tampilForm.value = false
    modeEdit.value = false
    idPMIDiedit.value = null

    await ambilDataPMI()
  } catch (error) {
    console.error('Gagal menyimpan Data PMI:', error)

    alert(
      'Data identitas PMI gagal disimpan. Periksa kembali data dan koneksi backend.'
    )
  } finally {
    sedangMenyimpan.value = false
  }
}

const hapusDataPMI = async (pmi) => {
  const konfirmasi = confirm(
    `Apakah Anda yakin ingin menghapus data identitas PMI atas nama ${pmi.nama_lengkap}?`
  )

  if (!konfirmasi) return

  try {
    await api.delete(`admin/data-pmi/${pmi.id}/`)

    pesanSukses.value = 'Data identitas PMI berhasil dihapus.'

    await ambilDataPMI()
  } catch (error) {
    console.error('Gagal menghapus Data PMI:', error)

    if (error.response?.status === 400 || error.response?.status === 500) {
      alert(
        'Data PMI tidak dapat dihapus karena masih memiliki riwayat penempatan, pemulangan, atau pengaduan.'
      )
    } else {
      alert('Data PMI gagal dihapus. Silakan coba kembali.')
    }
  }
}

onMounted(() => {
  ambilDataPMI()
})
</script>


<template>
  <div class="pmi-container">

     <nav class="breadcrumb">
        <RouterLink to="/dashboard">Dashboard</RouterLink>
        <span>›</span>
        <RouterLink to="/dashboard/data-pmi">Kelola Data PMI</RouterLink>
        <span>›</span>
        <span class="breadcrumb-current">Data Identitas PMI</span>
      </nav>

    <!-- HEADER HALAMAN -->
    <div class="page-header">
      <div>
        <h1>Kelola Data Identitas PMI</h1>
        <p>Pengelolaan data Pekerja Migran Indonesia.</p>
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

    <!-- Panel Daftar Data PMI -->
    <div class="pmi-content">
      <div class="section-header">
        <div>
          <h2>Daftar Data Identitas PMI</h2>
          <p>Data identitas Pekerja Migran Indonesia</p>
        </div>

        <button
          type="button"
          @click="bukaFormTambah"
          class="btn-primary"
        >
          + Tambah Data PMI
        </button>
      </div>

      <!-- FORM TAMBAH / EDIT -->
      <div v-if="tampilForm" class="form-container">
        <div class="form-header">
          <h3>{{ modeEdit ? 'Edit Data PMI' : 'Tambah Data PMI' }}</h3>
          <p>Lengkapi informasi identitas Pekerja Migran Indonesia.</p>
        </div>

        <form @submit.prevent="simpanDataPMI">

                  <div class="form-grid">

          <div class="form-group">
            <label>Nama Lengkap</label>
            <input
              v-model="formPMI.nama_lengkap"
              type="text"
              placeholder="Masukkan nama lengkap"
              required
            />
          </div>

          <div class="form-group">
            <label>Jenis Kelamin</label>
            <select v-model="formPMI.jenis_kelamin" required>
              <option value="">Pilih Jenis Kelamin</option>
              <option value="L">Laki-laki</option>
              <option value="P">Perempuan</option>
            </select>
          </div>

          <div class="form-group">
            <label>NIK</label>
            <input
              v-model="formPMI.nik"
              type="text"
              placeholder="Masukkan NIK"
            />
          </div>

          <div class="form-group">
            <label>Nomor Paspor</label>
            <input
              v-model="formPMI.nomor_paspor"
              type="text"
              placeholder="Masukkan nomor paspor"
            />
          </div>

          <div class="form-group">
            <label>Nomor HP</label>
            <input
              v-model="formPMI.nomor_hp"
              type="text"
              placeholder="Masukkan nomor HP"
            />
          </div>


          <div class="form-group">
            <label>Tanggal Lahir</label>
            <input
              v-model="formPMI.tanggal_lahir"
              type="date"
              required
            />
          </div>

          <div class="form-group">
            <label>Kabupaten/Kota</label>
            <input
              v-model="formPMI.kabupaten_kota"
              type="text"
              placeholder="Masukkan kabupaten/kota"
              required
            />
          </div>

        </div>

          <!-- RIWAYAT PENEMPATAN -->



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
        Memuat data PMI...
      </div>

      <div v-else-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </div>

      <div v-else-if="dataPMI.length === 0" class="empty-data">
        Belum ada data PMI.
      </div>

      <!-- TABEL DATA -->
      <div v-else class="program-list">

        <table class="data-table">
          <thead>
  <tr>
    <th>No.</th>
    <th>Nama Lengkap</th>
    <th>Jenis Kelamin</th>
    <th>NIK</th>
    <th>Nomor Paspor</th>
    <th>Nomor HP</th>
    <th>Tanggal Lahir</th>
    <th>Kabupaten/Kota</th>
    <th>Aksi</th>
  </tr>
</thead>

          <tbody>
  <tr v-for="(pmi, index) in dataPMI" :key="pmi.id">
    <td>{{ index + 1 }}</td>

    <td class="nama-pmi">
      {{ pmi.nama_lengkap }}
    </td>

    <td>
      {{ pmi.jenis_kelamin === 'L' ? 'Laki-laki' : 'Perempuan' }}
    </td>

    <td>{{ pmi.nik || '-' }}</td>
    <td>{{ pmi.nomor_paspor || '-' }}</td>
    <td>{{ pmi.nomor_hp || '-' }}</td>

    <td>
      {{ pmi.tanggal_lahir || '-' }}
    </td>

    <td>
      {{ pmi.kabupaten_kota }}
    </td>

    <td>
      <div class="action-buttons">
        <button
          type="button"
          class="btn-edit"
          @click="bukaFormEdit(pmi)"
        >
          Edit
        </button>

        <button
          type="button"
          class="btn-delete"
          @click="hapusDataPMI(pmi)"
        >
          Hapus
        </button>
      </div>
    </td>
  </tr>

  <tr v-if="dataPMI.length === 0 && !loading">
    <td colspan="6" class="empty-state">
      Belum ada data identitas PMI.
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

.btn-primary,
.btn-add-placement {
  padding: 10px 16px;
  border: none;
  border-radius: 5px;
  background: #17365d;
  color: white;
  cursor: pointer;
}

.btn-primary:hover,
.btn-add-placement:hover {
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
  margin: 0;
  margin: 2px;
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

.action-buttons .btn-delete {
  margin: 2px;
  padding: 7px 12px;
  border: none;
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