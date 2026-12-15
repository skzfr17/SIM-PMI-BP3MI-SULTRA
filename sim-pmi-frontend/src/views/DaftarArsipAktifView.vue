
<script setup>
import { ref, onMounted } from 'vue'
import api from '../services/api'

const daftarBerkas = ref([])
const daftarItem = ref([])
const daftarKlasifikasi = ref([])

const loading = ref(false)
const menyimpan = ref(false)
const errorMessage = ref('')
const suksesMessage = ref('')

const formBerkasTerbuka = ref(false)
const formItemTerbuka = ref(false)

const modeEditBerkas = ref(false)
const modeEditItem = ref(false)

const idEditBerkas = ref(null)
const idEditItem = ref(null)

const fileInput = ref(null)
const fileTerpilih = ref(null)

const formBerkas = ref({
  judul_berkas: '',
  klasifikasi: '',
})

const formItem = ref({
  berkas: '',
  uraian_informasi: '',
  tanggal_dokumen: '',
  jumlah: 1,
  satuan: 'Lembar',
  sifat_arsip: 'Biasa/Terbuka',
  tingkat_perkembangan: 'Asli',
  keterangan: '',
})

const pilihanSatuan = [
  'Lembar',
  'Berkas',
  'Buku',
  'Eksemplar',
  'File',
  'Unit',
]

const pilihanSifat = [
  'Biasa/Terbuka',
  'Terbatas',
  'Rahasia',
  'Sangat Rahasia',
]

const pilihanPerkembangan = [
  'Asli',
  'Copy',
  'Asli dan Copy',
]

const formatTanggal = (tanggal) => {
  if (!tanggal) return '-'

  return new Date(`${tanggal}T00:00:00`).toLocaleDateString('id-ID', {
    day: '2-digit',
    month: 'long',
    year: 'numeric',
  })
}

const ambilDataArsip = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const [
      responseBerkas,
      responseItem,
      responseKlasifikasi,
    ] = await Promise.all([
      api.get('admin/arsip/berkas/'),
      api.get('admin/arsip/item/'),
      api.get('admin/arsip/klasifikasi/'),
    ])

    daftarBerkas.value = responseBerkas.data
    daftarItem.value = responseItem.data
    daftarKlasifikasi.value = responseKlasifikasi.data
  } catch (error) {
    console.error('Gagal mengambil data arsip:', error)

    errorMessage.value =
      error.response?.data?.detail ||
      error.response?.data?.message ||
      'Data arsip gagal dimuat. Silakan coba kembali.'
  } finally {
    loading.value = false
  }
}

// =====================================
// FORM BERKAS
// =====================================

const resetFormBerkas = () => {
  formBerkas.value = {
    judul_berkas: '',
    klasifikasi: '',
  }

  modeEditBerkas.value = false
  idEditBerkas.value = null
}

const bukaTambahBerkas = () => {
  resetFormBerkas()
  formItemTerbuka.value = false
  errorMessage.value = ''
  suksesMessage.value = ''
  formBerkasTerbuka.value = true
}

const bukaEditBerkas = (berkas) => {
  resetFormBerkas()

  modeEditBerkas.value = true
  idEditBerkas.value = berkas.id

  formBerkas.value = {
    judul_berkas: berkas.judul_berkas,
    klasifikasi: berkas.klasifikasi,
  }

  formItemTerbuka.value = false
  errorMessage.value = ''
  suksesMessage.value = ''
  formBerkasTerbuka.value = true
}

const simpanBerkas = async () => {
  errorMessage.value = ''
  suksesMessage.value = ''

  if (!formBerkas.value.judul_berkas.trim()) {
    errorMessage.value = 'Judul berkas wajib diisi.'
    return
  }

  if (!formBerkas.value.klasifikasi) {
    errorMessage.value = 'Silakan pilih klasifikasi arsip.'
    return
  }

  menyimpan.value = true

  const payload = {
    judul_berkas: formBerkas.value.judul_berkas.trim(),
    klasifikasi: formBerkas.value.klasifikasi,
  }

  try {
    if (modeEditBerkas.value) {
      await api.put(
        `admin/arsip/berkas/${idEditBerkas.value}/`,
        payload
      )

      suksesMessage.value = 'Berkas arsip berhasil diperbarui.'
    } else {
      await api.post('admin/arsip/berkas/', payload)

      suksesMessage.value = 'Berkas arsip berhasil ditambahkan.'
    }

    formBerkasTerbuka.value = false
    resetFormBerkas()

    await ambilDataArsip()
  } catch (error) {
    console.error('Gagal menyimpan berkas:', error)
    tampilkanErrorAPI(error)
  } finally {
    menyimpan.value = false
  }
}

const hapusBerkas = async (berkas) => {
  const yakin = window.confirm(
    `Hapus berkas "${berkas.judul_berkas}"?`
  )

  if (!yakin) return

  errorMessage.value = ''
  suksesMessage.value = ''

  try {
    await api.delete(`admin/arsip/berkas/${berkas.id}/`)

    suksesMessage.value = 'Berkas arsip berhasil dihapus.'

    await ambilDataArsip()
  } catch (error) {
    console.error('Gagal menghapus berkas:', error)

    errorMessage.value =
      error.response?.data?.message ||
      error.response?.data?.detail ||
      'Berkas tidak dapat dihapus. Periksa apakah berkas masih memiliki item arsip.'
  }
}

// =====================================
// FORM ITEM
// =====================================

const resetFormItem = () => {
  formItem.value = {
    berkas: '',
    uraian_informasi: '',
    tanggal_dokumen: '',
    jumlah: 1,
    satuan: 'Lembar',
    sifat_arsip: 'Biasa/Terbuka',
    tingkat_perkembangan: 'Asli',
    keterangan: '',
  }

  modeEditItem.value = false
  idEditItem.value = null
  fileTerpilih.value = null

  if (fileInput.value) {
    fileInput.value.value = ''
  }
}

const bukaTambahItem = (berkas = null) => {
  resetFormItem()

  formBerkasTerbuka.value = false
  errorMessage.value = ''
  suksesMessage.value = ''

  if (berkas) {
    formItem.value.berkas = berkas.id
  }

  formItemTerbuka.value = true
}

const bukaEditItem = (item) => {
  resetFormItem()

  modeEditItem.value = true
  idEditItem.value = item.id

  formItem.value = {
    berkas: item.berkas,
    uraian_informasi: item.uraian_informasi,
    tanggal_dokumen: item.tanggal_dokumen,
    jumlah: item.jumlah,
    satuan: item.satuan,
    sifat_arsip: item.sifat_arsip,
    tingkat_perkembangan: item.tingkat_perkembangan,
    keterangan: item.keterangan || '',
  }

  formBerkasTerbuka.value = false
  errorMessage.value = ''
  suksesMessage.value = ''
  formItemTerbuka.value = true
}

const pilihFile = (event) => {
  fileTerpilih.value = event.target.files[0] || null
}

const simpanItem = async () => {
  errorMessage.value = ''
  suksesMessage.value = ''

  if (!formItem.value.berkas) {
    errorMessage.value = 'Silakan pilih berkas arsip.'
    return
  }

  if (!formItem.value.uraian_informasi.trim()) {
    errorMessage.value = 'Uraian informasi wajib diisi.'
    return
  }

  if (!formItem.value.tanggal_dokumen) {
    errorMessage.value = 'Tanggal dokumen wajib diisi.'
    return
  }

  if (Number(formItem.value.jumlah) < 1) {
    errorMessage.value = 'Jumlah dokumen minimal 1.'
    return
  }

  menyimpan.value = true

  const payload = new FormData()

  payload.append('berkas', formItem.value.berkas)
  payload.append('uraian_informasi', formItem.value.uraian_informasi.trim())
  payload.append('tanggal_dokumen', formItem.value.tanggal_dokumen)
  payload.append('jumlah', formItem.value.jumlah)
  payload.append('satuan', formItem.value.satuan)
  payload.append('sifat_arsip', formItem.value.sifat_arsip)
  payload.append('tingkat_perkembangan', formItem.value.tingkat_perkembangan)
  payload.append('keterangan', formItem.value.keterangan || '')

  if (fileTerpilih.value) {
    payload.append('file_arsip', fileTerpilih.value)
  }

  try {
    if (modeEditItem.value) {
      await api.patch(
        `admin/arsip/item/${idEditItem.value}/`,
        payload
      )

      suksesMessage.value = 'Item arsip berhasil diperbarui.'
    } else {
      await api.post('admin/arsip/item/', payload)

      suksesMessage.value = 'Item arsip berhasil ditambahkan.'
    }

    formItemTerbuka.value = false
    resetFormItem()

    await ambilDataArsip()
  } catch (error) {
    console.error('Gagal menyimpan item:', error)
    tampilkanErrorAPI(error)
  } finally {
    menyimpan.value = false
  }
}

const hapusItem = async (item) => {
  const yakin = window.confirm(
    `Hapus item "${item.uraian_informasi}"?`
  )

  if (!yakin) return

  errorMessage.value = ''
  suksesMessage.value = ''

  try {
    await api.delete(`admin/arsip/item/${item.id}/`)

    suksesMessage.value = 'Item arsip berhasil dihapus.'

    await ambilDataArsip()
  } catch (error) {
    console.error('Gagal menghapus item:', error)

    errorMessage.value =
      error.response?.data?.message ||
      error.response?.data?.detail ||
      'Item arsip gagal dihapus.'
  }
}

// =====================================
// UNDUH FILE
// =====================================

const unduhFile = async (item) => {
  errorMessage.value = ''

  try {
    const response = await api.get(
      `admin/arsip/item/${item.id}/download/`,
      {
        responseType: 'blob',
      }
    )

    const blob = new Blob([response.data])
    const url = window.URL.createObjectURL(blob)

    const link = document.createElement('a')
    link.href = url
    link.download = `arsip-${item.id}`
    document.body.appendChild(link)
    link.click()
    link.remove()

    window.URL.revokeObjectURL(url)
  } catch (error) {
    console.error('Gagal mengunduh file:', error)
    errorMessage.value = 'File arsip gagal diunduh atau tidak tersedia.'
  }
}

// =====================================
// PESAN ERROR API
// =====================================

const tampilkanErrorAPI = (error) => {
  const dataError = error.response?.data

  if (dataError && typeof dataError === 'object') {
    errorMessage.value = Object.entries(dataError)
      .map(([field, messages]) => {
        const pesan = Array.isArray(messages)
          ? messages.join(', ')
          : messages

        return `${field}: ${pesan}`
      })
      .join(' | ')
  } else {
    errorMessage.value = 'Terjadi kesalahan saat menyimpan data.'
  }
}

onMounted(() => {
  ambilDataArsip()
})
</script>

<template>
  <div class="arsip-container">

    <!-- HEADER -->
    <div class="page-header">
      <div>
        <h2>Daftar Arsip Aktif</h2>
        <p>
          Pengelolaan daftar berkas dan item arsip aktif BP3MI
          Sulawesi Tenggara.
        </p>
      </div>

      <div class="header-actions">
        <button class="btn-secondary" @click="ambilDataArsip">
          Muat Ulang
        </button>

        <button class="btn-primary" @click="bukaTambahBerkas">
          + Tambah Berkas
        </button>
      </div>
    </div>

    <!-- PESAN -->
    <div v-if="suksesMessage" class="alert-success">
      {{ suksesMessage }}
    </div>

    <div v-if="errorMessage" class="alert-error">
      {{ errorMessage }}
    </div>

    <!-- STATISTIK -->
    <div class="statistik-arsip">
      <div class="stat-card">
        <span>Total Berkas</span>
        <strong>{{ daftarBerkas.length }}</strong>
      </div>

      <div class="stat-card">
        <span>Total Item Arsip</span>
        <strong>{{ daftarItem.length }}</strong>
      </div>
    </div>

    <!-- FORM BERKAS -->
    <div v-if="formBerkasTerbuka" class="content-area form-area">
      <div class="form-heading">
        <div>
          <h3>
            {{ modeEditBerkas ? 'Edit Berkas Arsip' : 'Tambah Berkas Arsip' }}
          </h3>
          <p>Isi informasi berkas dan klasifikasi arsip.</p>
        </div>

        <button
          class="btn-close"
          @click="formBerkasTerbuka = false"
        >
          ×
        </button>
      </div>

      <form @submit.prevent="simpanBerkas">
        <div class="form-grid">

          <div class="form-group">
            <label>Judul Berkas *</label>
            <input
              v-model="formBerkas.judul_berkas"
              type="text"
              placeholder="Contoh: Arsip Surat Masuk Tahun 2026"
              required
            />
          </div>

          <div class="form-group">
            <label>Klasifikasi Arsip *</label>
            <select v-model="formBerkas.klasifikasi" required>
              <option value="">Pilih klasifikasi</option>

              <option
                v-for="item in daftarKlasifikasi"
                :key="item.id"
                :value="item.id"
              >
                {{ item.kode_klasifikasi }} - {{ item.jenis_arsip }}
              </option>
            </select>
          </div>

        </div>

        <div class="form-actions">
          <button
            type="button"
            class="btn-secondary"
            @click="formBerkasTerbuka = false"
          >
            Batal
          </button>

          <button
            type="submit"
            class="btn-primary"
            :disabled="menyimpan"
          >
            {{ menyimpan ? 'Menyimpan...' : 'Simpan Berkas' }}
          </button>
        </div>
      </form>
    </div>

    <!-- FORM ITEM -->
    <div v-if="formItemTerbuka" class="content-area form-area">
      <div class="form-heading">
        <div>
          <h3>
            {{ modeEditItem ? 'Edit Item Arsip' : 'Tambah Item Arsip' }}
          </h3>
          <p>Lengkapi informasi dokumen yang akan dicatat.</p>
        </div>

        <button
          class="btn-close"
          @click="formItemTerbuka = false"
        >
          ×
        </button>
      </div>

      <form @submit.prevent="simpanItem">
        <div class="form-grid">

          <div class="form-group full-width">
            <label>Berkas Arsip *</label>
            <select v-model="formItem.berkas" required>
              <option value="">Pilih berkas arsip</option>

              <option
                v-for="berkas in daftarBerkas"
                :key="berkas.id"
                :value="berkas.id"
              >
                {{ berkas.judul_berkas }}
              </option>
            </select>
          </div>

          <div class="form-group full-width">
            <label>Uraian Informasi Arsip *</label>
            <textarea
              v-model="formItem.uraian_informasi"
              rows="3"
              placeholder="Masukkan uraian informasi dokumen"
              required
            ></textarea>
          </div>

          <div class="form-group">
            <label>Tanggal Dokumen *</label>
            <input
              v-model="formItem.tanggal_dokumen"
              type="date"
              required
            />
          </div>

          <div class="form-group">
            <label>Jumlah *</label>
            <input
              v-model.number="formItem.jumlah"
              type="number"
              min="1"
              required
            />
          </div>

          <div class="form-group">
            <label>Satuan</label>
            <select v-model="formItem.satuan">
              <option
                v-for="satuan in pilihanSatuan"
                :key="satuan"
                :value="satuan"
              >
                {{ satuan }}
              </option>
            </select>
          </div>

          <div class="form-group">
            <label>Sifat Arsip</label>
            <select v-model="formItem.sifat_arsip">
              <option
                v-for="sifat in pilihanSifat"
                :key="sifat"
                :value="sifat"
              >
                {{ sifat }}
              </option>
            </select>
          </div>

          <div class="form-group">
            <label>Tingkat Perkembangan</label>
            <select v-model="formItem.tingkat_perkembangan">
              <option
                v-for="tingkat in pilihanPerkembangan"
                :key="tingkat"
                :value="tingkat"
              >
                {{ tingkat }}
              </option>
            </select>
          </div>

          <div class="form-group">
            <label>Unggah File Arsip</label>
            <input
              ref="fileInput"
              type="file"
              @change="pilihFile"
            />
            <small>
              {{ modeEditItem
                ? 'Kosongkan jika tidak ingin mengganti file.'
                : 'File bersifat opsional.' }}
            </small>
          </div>

          <div class="form-group full-width">
            <label>Keterangan</label>
            <textarea
              v-model="formItem.keterangan"
              rows="2"
              placeholder="Keterangan tambahan (opsional)"
            ></textarea>
          </div>

        </div>

        <div class="form-actions">
          <button
            type="button"
            class="btn-secondary"
            @click="formItemTerbuka = false"
          >
            Batal
          </button>

          <button
            type="submit"
            class="btn-primary"
            :disabled="menyimpan"
          >
            {{ menyimpan ? 'Menyimpan...' : 'Simpan Item' }}
          </button>
        </div>
      </form>
    </div>

    <!-- TABEL BERKAS -->
    <div class="content-area">
      <div class="section-header">
        <div>
          <h3>Daftar Berkas Arsip</h3>
          <p>Daftar berkas beserta item arsip yang tersimpan.</p>
        </div>
      </div>

      <div v-if="loading" class="empty-state">
        Memuat data arsip...
      </div>

      <div v-else-if="daftarBerkas.length === 0" class="empty-state">
        <p>Belum ada data berkas arsip.</p>
        <button class="btn-primary" @click="bukaTambahBerkas">
          + Tambah Berkas Pertama
        </button>
      </div>

      <div v-else class="table-wrapper">
        <table>
          <thead>
            <tr>
              <th>No.</th>
              <th>Judul Berkas</th>
              <th>Kode Klasifikasi</th>
              <th>Jenis Arsip</th>
              <th>Jumlah Item</th>
              <th>Detail</th>
              <th>Aksi</th>
            </tr>
          </thead>

          <tbody
            v-for="(berkas, index) in daftarBerkas"
            :key="berkas.id"
          >
            <tr>
              <td>{{ index + 1 }}</td>

              <td class="judul-berkas">
                {{ berkas.judul_berkas }}
              </td>

              <td>{{ berkas.kode_klasifikasi }}</td>

              <td>{{ berkas.jenis_arsip }}</td>

              <td>
                <span class="badge-item">
                  {{ berkas.jumlah_item }} Item
                </span>
              </td>

              <td>
                <button
                  class="btn-detail"
                  @click="berkas.tampilItem = !berkas.tampilItem"
                >
                  {{ berkas.tampilItem ? 'Tutup' : 'Lihat Item' }}
                </button>
              </td>

              <td>
                <div class="action-buttons">
                  <button
                    class="btn-edit"
                    @click="bukaEditBerkas(berkas)"
                  >
                    Edit
                  </button>

                  <button
                    class="btn-delete"
                    @click="hapusBerkas(berkas)"
                  >
                    Hapus
                  </button>
                </div>
              </td>
            </tr>

            <!-- DETAIL ITEM -->
            <tr v-if="berkas.tampilItem">
              <td colspan="7" class="detail-cell">

                <div class="detail-heading">
                  <strong>Item: {{ berkas.judul_berkas }}</strong>

                  <button
                    class="btn-primary btn-small"
                    @click="bukaTambahItem(berkas)"
                  >
                    + Tambah Item
                  </button>
                </div>

                <div
                  v-if="daftarItem.filter(item => item.berkas === berkas.id).length === 0"
                  class="empty-detail"
                >
                  Belum ada item dalam berkas ini.
                </div>

                <div
                  v-else
                  class="table-wrapper"
                >
                  <table class="item-table">
                    <thead>
                      <tr>
                        <th>No. Item</th>
                        <th>Uraian Informasi</th>
                        <th>Tanggal</th>
                        <th>Jumlah</th>
                        <th>Sifat Arsip</th>
                        <th>Perkembangan</th>
                        <th>File</th>
                        <th>Aksi</th>
                      </tr>
                    </thead>

                    <tbody>
                      <tr
                        v-for="item in daftarItem.filter(item => item.berkas === berkas.id)"
                        :key="item.id"
                      >
                        <td>{{ item.nomor_item }}</td>

                        <td>{{ item.uraian_informasi }}</td>

                        <td>{{ formatTanggal(item.tanggal_dokumen) }}</td>

                        <td>{{ item.jumlah }} {{ item.satuan }}</td>

                        <td>{{ item.sifat_arsip }}</td>

                        <td>{{ item.tingkat_perkembangan }}</td>

                        <td>
                          <button
                            v-if="item.file_arsip"
                            class="btn-download"
                            @click="unduhFile(item)"
                          >
                            Unduh
                          </button>
                          <span v-else>-</span>
                        </td>

                        <td>
                          <div class="action-buttons">
                            <button
                              class="btn-edit"
                              @click="bukaEditItem(item)"
                            >
                              Edit
                            </button>

                            <button
                              class="btn-delete"
                              @click="hapusItem(item)"
                            >
                              Hapus
                            </button>
                          </div>
                        </td>
                      </tr>
                    </tbody>
                  </table>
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
.section-header,
.form-heading {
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
.section-header p,
.form-heading p {
  margin: 0;
  color: #718096;
  font-size: 14px;
}

.header-actions,
.action-buttons {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.statistik-arsip {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
  margin-bottom: 24px;
}

.stat-card {
  padding: 20px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}

.stat-card span {
  display: block;
  margin-bottom: 10px;
  color: #718096;
  font-size: 14px;
}

.stat-card strong {
  color: #17365d;
  font-size: 26px;
}

.content-area {
  padding: 20px;
  margin-bottom: 24px;
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}

.form-area {
  border-top: 3px solid #c49a42;
}

.form-heading {
  margin-bottom: 22px;
}

.section-header {
  margin-bottom: 20px;
}

.section-header h3,
.form-heading h3 {
  margin: 0 0 6px;
  font-size: 18px;
}

.btn-primary,
.btn-secondary,
.btn-close,
.btn-edit,
.btn-delete,
.btn-detail,
.btn-download {
  padding: 9px 13px;
  border: none;
  border-radius: 6px;
  font-size: 12px;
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

.btn-secondary {
  background: #e2e8f0;
  color: #334155;
}

.btn-close {
  background: transparent;
  color: #64748b;
  font-size: 24px;
}

.btn-edit {
  background: #fff5df;
  color: #8b6825;
}

.btn-delete {
  background: #fef2f2;
  color: #b91c1c;
}

.btn-detail {
  background: white;
  border: 1px solid #17365d;
  color: #17365d;
}

.btn-download {
  background: #edf2f7;
  color: #17365d;
}

.btn-small {
  padding: 7px 11px;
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

.full-width {
  grid-column: 1 / -1;
}

.form-group label {
  color: #334155;
  font-size: 13px;
  font-weight: 600;
}

.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;
  padding: 11px 12px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  color: #334155;
  background: white;
  font-family: inherit;
  font-size: 13px;
}

.form-group textarea {
  resize: vertical;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  outline: none;
  border-color: #17365d;
}

.form-group small {
  color: #718096;
  font-size: 11px;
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
  padding: 13px 12px;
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

.judul-berkas {
  font-weight: 600;
}

.badge-item {
  display: inline-block;
  padding: 5px 10px;
  background: #edf2f7;
  color: #334e68;
  border-radius: 20px;
  white-space: nowrap;
}

.detail-cell {
  padding: 18px;
  background: #f8fafc;
}

.detail-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  margin-bottom: 15px;
}

.item-table {
  background: white;
}

.empty-state,
.empty-detail {
  padding: 30px;
  color: #718096;
  text-align: center;
}

.empty-state p {
  margin-bottom: 15px;
}

.alert-success,
.alert-error {
  margin-bottom: 18px;
  padding: 12px 16px;
  border-radius: 6px;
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
  overflow-wrap: anywhere;
}

@media (max-width: 768px) {
  .statistik-arsip {
    grid-template-columns: 1fr;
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
</style>
