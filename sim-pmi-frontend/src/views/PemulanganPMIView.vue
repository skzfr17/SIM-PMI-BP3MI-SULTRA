<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../services/api'

const dataPemulangan = ref([])


const dataPenempatan = ref([])

const kataKunciPenempatan = ref('')
const tampilkanHasilPenempatan = ref(false)

// Menyaring riwayat berdasarkan nama, negara, jabatan, atau tahun
const hasilPencarianPenempatan = computed(() => {
  const kataKunci = kataKunciPenempatan.value
    .toLowerCase()
    .trim()

  if (!kataKunci) {
    return dataPenempatan.value
  }

  return dataPenempatan.value.filter((item) => {
    const informasi = [
      item.nama_pmi,
      item.negara_penempatan,
      item.jabatan,
      item.tahun_penempatan,
    ]

    return informasi.some((nilai) =>
      String(nilai || '').toLowerCase().includes(kataKunci)
    )
  })
})

// Mengambil informasi riwayat yang sedang dipilih
const penempatanTerpilih = computed(() => {
  return dataPenempatan.value.find(
    item => item.id === Number(formPemulangan.value.penempatan)
  ) || null
})

// Menyimpan ID riwayat penempatan yang dipilih
const pilihPenempatan = (penempatan) => {
  formPemulangan.value.penempatan = penempatan.id

  kataKunciPenempatan.value = [
    penempatan.nama_pmi,
    penempatan.negara_penempatan,
    penempatan.jabatan,
    `(${penempatan.tahun_penempatan})`,
  ].join(' — ')

  tampilkanHasilPenempatan.value = false
}

const loading = ref(false)
const errorMessage = ref('')
const pesanSukses = ref('')

const tampilForm = ref(false)
const sedangMenyimpan = ref(false)

const modeEdit = ref(false)
const idPemulanganDiedit = ref(null)

const formPemulangan = ref({
  penempatan: '',
  tahun_pemulangan: '',
  keterangan: '',
})

const ambilDataPemulangan = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const [responsePemulangan, responsePenempatan] = await Promise.all([
      api.get('admin/pemulangan-pmi/'),
      api.get('admin/penempatan-pmi/'),
    ])

    dataPemulangan.value = responsePemulangan.data
    dataPenempatan.value = responsePenempatan.data
  } catch (error) {
    console.error('Gagal mengambil data pemulangan PMI:', error)
    errorMessage.value =
      'Data pemulangan PMI gagal dimuat. Silakan coba kembali.'
  } finally {
    loading.value = false
  }
}

const bukaFormTambah = () => {
  modeEdit.value = false
  idPemulanganDiedit.value = null

  formPemulangan.value = {
    penempatan: '',
    tahun_pemulangan: '',
    keterangan: '',
  }

  tampilForm.value = true
}

const bukaFormEdit = (pemulangan) => {
  modeEdit.value = true
  idPemulanganDiedit.value = pemulangan.id

  formPemulangan.value = {
    penempatan: pemulangan.penempatan,
    tahun_pemulangan: pemulangan.tahun_pemulangan,
    keterangan: pemulangan.keterangan || '',
  }

  tampilForm.value = true
}

const simpanDataPemulangan = async () => {
  sedangMenyimpan.value = true

  try {
    const payload = {
      penempatan: formPemulangan.value.penempatan,
      tahun_pemulangan: formPemulangan.value.tahun_pemulangan,
      keterangan: formPemulangan.value.keterangan,
    }

    if (modeEdit.value) {
      await api.put(
        `admin/pemulangan-pmi/${idPemulanganDiedit.value}/`,
        payload
      )

      pesanSukses.value = 'Riwayat pemulangan PMI berhasil diperbarui.'
    } else {
      await api.post('admin/pemulangan-pmi/', payload)

      pesanSukses.value = 'Riwayat pemulangan PMI berhasil ditambahkan.'
    }

    tampilForm.value = false
    modeEdit.value = false
    idPemulanganDiedit.value = null

    await ambilDataPemulangan()
  } catch (error) {
    console.error('Gagal menyimpan pemulangan PMI:', error)
    alert(
      'Riwayat pemulangan PMI gagal disimpan. Periksa kembali data dan koneksi backend.'
    )
  } finally {
    sedangMenyimpan.value = false
  }
}

const hapusDataPemulangan = async (pemulangan) => {
  const konfirmasi = confirm(
    `Apakah Anda yakin ingin menghapus riwayat pemulangan ${pemulangan.nama_pmi || 'PMI ini'}?`
  )

  if (!konfirmasi) return

  try {
    await api.delete(`admin/pemulangan-pmi/${pemulangan.id}/`)

    pesanSukses.value = 'Riwayat pemulangan PMI berhasil dihapus.'
    await ambilDataPemulangan()
  } catch (error) {
    console.error('Gagal menghapus pemulangan PMI:', error)
    alert('Riwayat pemulangan PMI gagal dihapus. Silakan coba kembali.')
  }
}

onMounted(() => {
  ambilDataPemulangan()
})
</script>


<template>
  <div class="pmi-container">

    <nav class="breadcrumb">
      <RouterLink to="/dashboard">Dashboard</RouterLink>
      <span>›</span>
      <RouterLink to="/dashboard/data-pmi">Kelola Data PMI</RouterLink>
      <span>›</span>
      <span class="breadcrumb-current">Pemulangan PMI</span>
    </nav>

    <div class="page-header">
      <div>
        <h1>Kelola Pemulangan PMI</h1>
        <p>Pengelolaan riwayat pemulangan Pekerja Migran Indonesia.</p>
      </div>
    </div>

    <div class="pmi-content">
      <div class="section-header">
        <div>
          <h2>Daftar Riwayat Pemulangan PMI</h2>
          <p>Kelola informasi pemulangan berdasarkan riwayat penempatan PMI.</p>
        </div>

        <button class="btn-add" @click="bukaFormTambah">
          + Tambah Pemulangan
        </button>
      </div>

      <div v-if="pesanSukses" class="success-message">
        {{ pesanSukses }}
      </div>

      <div v-if="errorMessage" class="error-message">
        {{ errorMessage }}
      </div>

      <!-- FORM TAMBAH DAN EDIT -->
      <div v-if="tampilForm" class="form-card">
        <h3>
          {{ modeEdit ? 'Edit Riwayat Pemulangan' : 'Tambah Riwayat Pemulangan' }}
        </h3>

        <form @submit.prevent="simpanDataPemulangan">
          <div class="form-grid">
<div class="form-group full-width">
  <label>Riwayat Penempatan PMI</label>

  <div class="search-container">
    <div class="search-input-wrapper">
      <input
        v-model="kataKunciPenempatan"
        type="text"
        placeholder="Cari nama PMI, negara, jabatan, atau tahun..."
        autocomplete="off"
        required
        @focus="tampilkanHasilPenempatan = true"
        @input="
          formPemulangan.penempatan = '';
          tampilkanHasilPenempatan = true
        "
      />

      <button
        v-if="kataKunciPenempatan"
        type="button"
        class="btn-clear-search"
        @click="
          kataKunciPenempatan = '';
          formPemulangan.penempatan = '';
          tampilkanHasilPenempatan = true
        "
      >
        &times;
      </button>
    </div>

    <div
      v-if="tampilkanHasilPenempatan && !formPemulangan.penempatan"
      class="search-results"
    >
      <button
        v-for="penempatan in hasilPencarianPenempatan"
        :key="penempatan.id"
        type="button"
        class="search-result-item"
        @click="pilihPenempatan(penempatan)"
      >
        <strong>{{ penempatan.nama_pmi }}</strong>
        <span>
          {{ penempatan.negara_penempatan }}
          — {{ penempatan.jabatan }}
          ({{ penempatan.tahun_penempatan }})
        </span>
      </button>

      <div
        v-if="hasilPencarianPenempatan.length === 0"
        class="search-empty"
      >
        Riwayat penempatan tidak ditemukan.
      </div>
    </div>
  </div>
</div>

<div
  v-if="penempatanTerpilih"
  class="form-group full-width"
>
  <label>Informasi Penempatan Terpilih</label>

  <div class="selected-info">
    <p>
      <strong>Nama PMI:</strong>
      {{ penempatanTerpilih.nama_pmi }}
    </p>

    <p>
      <strong>Negara Penempatan:</strong>
      {{ penempatanTerpilih.negara_penempatan }}
    </p>

    <p>
      <strong>Jabatan:</strong>
      {{ penempatanTerpilih.jabatan }}
    </p>

    <p>
      <strong>Tahun Penempatan:</strong>
      {{ penempatanTerpilih.tahun_penempatan }}
    </p>
  </div>
</div>

            <div class="form-group">
              <label>Tahun Pemulangan</label>
              <input
                v-model.number="formPemulangan.tahun_pemulangan"
                type="number"
                min="1900"
                placeholder="Contoh: 2026"
                required
              />
            </div>

            <div class="form-group full-width">
              <label>Keterangan</label>
              <textarea
                v-model="formPemulangan.keterangan"
                rows="3"
                placeholder="Masukkan keterangan pemulangan (opsional)"
              ></textarea>
            </div>
          </div>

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

      <!-- TABEL DATA PEMULANGAN -->
      <div class="table-container">
        <div v-if="loading" class="loading-state">
          Memuat data pemulangan PMI...
        </div>

        <div v-else-if="dataPemulangan.length === 0" class="empty-state">
          Belum ada data riwayat pemulangan PMI.
        </div>

        <table v-else>
          <thead>
            <tr>
              <th>No.</th>
              <th>Nama PMI</th>
              <th>Negara Penempatan</th>
              <th>Jabatan</th>
              <th>Tahun Penempatan</th>
              <th>Tahun Pemulangan</th>
              <th>Keterangan</th>
              <th>Aksi</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="(pemulangan, index) in dataPemulangan"
              :key="pemulangan.id"
            >
              <td>{{ index + 1 }}</td>
              <td>{{ pemulangan.nama_pmi }}</td>
              <td>{{ pemulangan.negara_penempatan }}</td>
              <td>{{ pemulangan.jabatan }}</td>
              <td>{{ pemulangan.tahun_penempatan }}</td>
              <td>{{ pemulangan.tahun_pemulangan }}</td>
              <td>{{ pemulangan.keterangan || '-' }}</td>

              <td>
                <div class="action-buttons">
                  <button
                    class="btn-edit"
                    @click="bukaFormEdit(pemulangan)"
                  >
                    Edit
                  </button>

                  <button
                    class="btn-delete"
                    @click="hapusDataPemulangan(pemulangan)"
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
.pmi-container {
  padding: 28px;
  color: #263445;
}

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

.pmi-content {
  padding: 25px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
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

.btn-add {
  padding: 11px 17px;
  border: none;
  border-radius: 7px;
  background: #17365d;
  color: white;
  cursor: pointer;
  font-weight: 600;
}

.btn-add:hover {
  background: #244b78;
}

.form-card {
  margin-bottom: 25px;
  padding: 22px;
  border: 1px solid #e2e8f0;
  border-radius: 9px;
  background: #f9fafc;
}

.form-card h3 {
  margin: 0 0 20px;
  color: #17365d;
  font-size: 17px;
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
  color: #344256;
  font-size: 13px;
  font-weight: 600;
}

.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;
  box-sizing: border-box;
  padding: 11px 12px;
  border: 1px solid #dce2e9;
  border-radius: 6px;
  background: white;
  color: #263445;
  font-size: 13px;
  outline: none;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  border-color: #17365d;
}

.full-width {
  grid-column: 1 / -1;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 22px;
}

.btn-cancel,
.btn-save {
  padding: 10px 18px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 600;
}

.btn-cancel {
  background: #e8edf2;
  color: #344256;
}

.btn-save {
  background: #17365d;
  color: white;
}

.btn-save:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.table-container {
  width: 100%;
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  min-width: 850px;
}

thead {
  background: #17365d;
  color: white;

}

th,
td {
  padding: 13px 14px;
  border-bottom: 1px solid #e8edf2;
  text-align: left;
  font-size: 13px;
}

td {
  color: #526174;
}

tbody :hover {
  background: #f6f8fb;
}

.action-buttons {
  display: flex;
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

.btn-edit:hover{
  background: #d5e1f1;
}

.btn-delete {
  background: #fbe9e7;
  color: #b83227;
}

.btn-delete:hover {
  background: #f5d4d0;
}

.loading-state,
.empty-state {
  padding: 35px;
  color: #718096;
  text-align: center;
  font-size: 14px;
}

.success-message,
.error-message {
  margin-bottom: 18px;
  padding: 12px 15px;
  border-radius: 6px;
  font-size: 13px;
}

.success-message {
  background: #e8f7ed;
  color: #267344;
}

.error-message {
  background: #fdecec;
  color: #b42318;
}

@media (max-width: 700px) {
  .pmi-container {
    padding: 16px;
  }

  .page-header,
  .section-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .form-grid {
    grid-template-columns: 1fr;
  }

  .full-width {
    grid-column: auto;
  }
}

.selected-info {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-left: 4px solid #c9a227;
  border-radius: 8px;
  padding: 14px 18px;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px 20px;
}

.selected-info p {
  margin: 0;
  color: #334155;
  font-size: 14px;
  line-height: 1.6;
}

.selected-info strong {
  color: #172554;
}

@media (max-width: 640px) {
  .selected-info {
    grid-template-columns: 1fr;
  }
}

/* Pencarian riwayat penempatan */
.search-container {
  position: relative;
  width: 100%;
}

.search-input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
}

.search-input-wrapper input {
  width: 100%;
  padding-right: 42px;
}

.btn-clear-search {
  position: absolute;
  right: 12px;
  border: none;
  background: transparent;
  color: #64748b;
  font-size: 22px;
  cursor: pointer;
  padding: 2px 6px;
}

.btn-clear-search:hover {
  color: #dc2626;
}

.search-results {
  position: absolute;
  top: calc(100% + 5px);
  left: 0;
  right: 0;
  max-height: 230px;
  overflow-y: auto;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  box-shadow: 0 8px 20px rgba(15, 23, 42, 0.12);
  z-index: 20;
}

.search-result-item {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 4px;
  width: 100%;
  padding: 12px 14px;
  border: none;
  border-bottom: 1px solid #f1f5f9;
  background: white;
  text-align: left;
  cursor: pointer;
}

.search-result-item:hover {
  background: #f8fafc;
}

.search-result-item strong {
  color: #172554;
  font-size: 14px;
}

.search-result-item span {
  color: #64748b;
  font-size: 12px;
}

.search-empty {
  padding: 16px;
  color: #64748b;
  font-size: 13px;
  text-align: center;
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
