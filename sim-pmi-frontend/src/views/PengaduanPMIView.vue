<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../services/api'


const dataPMI = ref([])
const dataPenempatan = ref([])
const dataPengaduan = ref([])

const loading = ref(false)
const errorMessage = ref('')
const pesanSukses = ref('')

const tampilForm = ref(false)
const tampilDetail = ref(false)
const pengaduanTerpilih = ref(null)

const dokumenPengaduan = ref([])

// Melihat detail pengaduan beserta dokumen pendukung
const lihatDetailPengaduan = async (pengaduan) => {
  pengaduanTerpilih.value = pengaduan
  tampilDetail.value = true
  dokumenPengaduan.value = []

  try {
    const response = await api.get(
      `admin/pengaduan-pmi/${pengaduan.id}/dokumen/`
    )

    dokumenPengaduan.value = response.data

  } catch (error) {
    console.error('Gagal mengambil dokumen pengaduan:', error)
  }
}

// Mengunduh dokumen pendukung pengaduan
// Mengunduh dokumen pendukung pengaduan
const unduhDokumen = async (dokumen) => {
  try {
    const response = await api.get(
      `admin/dokumen-pengaduan-pmi/${dokumen.id}/unduh/`,
      {
        responseType: 'blob',
      }
    )

    const blob = new Blob([response.data], {
      type: response.headers['content-type']
    })

    const url = window.URL.createObjectURL(blob)

    const link = document.createElement('a')
    link.href = url
    link.download = dokumen.nama_file || `dokumen-${dokumen.id}`

    document.body.appendChild(link)
    link.click()
    link.remove()

    window.URL.revokeObjectURL(url)

  } catch (error) {
    console.error('Gagal mengunduh dokumen:', error)
    errorMessage.value = 'Dokumen gagal diunduh.'
  }
}

const sedangMenyimpan = ref(false)


// FORM TAMBAH PMI DARI HALAMAN PENGADUAN
const tampilFormPMI = ref(false)
const sedangMenyimpanPMI = ref(false)

const formPMI = ref({
  nama_lengkap: '',
  nik: '',
  nomor_paspor: '',
  jenis_kelamin: '',
  tanggal_lahir: '',
  nomor_hp: '',
  kabupaten_kota: '',
})

const modeEdit = ref(false)
const idPengaduanDiedit = ref(null)

const kataKunciPMI = ref('')
const tampilkanHasilPMI = ref(false)

const formPengaduan = ref({
  pmi: '',
  penempatan: '',
  tahun_pengaduan: '',
  jenis_pengaduan: '',
  uraian_pengaduan: '',
  status_penanganan: 'Dalam Proses',
})

// Pencarian PMI berdasarkan nama
const hasilPencarianPMI = computed(() => {
  const kataKunci = kataKunciPMI.value.toLowerCase().trim()

  if (!kataKunci) return dataPMI.value

  return dataPMI.value.filter(pmi =>
    pmi.nama_lengkap.toLowerCase().includes(kataKunci)
  )
})

// Riwayat penempatan hanya milik PMI terpilih
const riwayatPenempatanPMI = computed(() => {
  return dataPenempatan.value.filter(
    item => item.pmi === Number(formPengaduan.value.pmi)
  )
})

// Informasi PMI terpilih
const pmiTerpilih = computed(() => {
  return dataPMI.value.find(
    item => item.id === Number(formPengaduan.value.pmi)
  ) || null
})

// Pilih PMI dari hasil pencarian
const pilihPMI = (pmi) => {
  formPengaduan.value.pmi = pmi.id

  kataKunciPMI.value = pmi.nama_lengkap
  tampilkanHasilPMI.value = false

  const riwayat = dataPenempatan.value.filter(
    item => item.pmi === pmi.id
  )

  // Otomatis memilih jika hanya ada satu riwayat penempatan
  if (riwayat.length === 1) {
    formPengaduan.value.penempatan = riwayat[0].id
  } else {
    formPengaduan.value.penempatan = ''
  }
}


const bukaFormTambahPMI = () => {
  formPMI.value = {
    nama_lengkap: '',
    nik: '',
    nomor_paspor: '',
    jenis_kelamin: '',
    tanggal_lahir: '',
    nomor_hp: '',
    kabupaten_kota: '',
  }

  tampilkanHasilPMI.value = false
  tampilForm.value = false
  tampilFormPMI.value = true
}

const batalTambahPMIDariPengaduan = () => {
  tampilFormPMI.value = false
  tampilForm.value = true
}



const simpanPMIDariPengaduan = async () => {
  sedangMenyimpanPMI.value = true

  try {
    // Simpan identitas PMI baru
    const response = await api.post(
      'admin/data-pmi/',
      formPMI.value
    )

    const pmiBaru = response.data

    // Muat ulang data PMI, penempatan, dan pengaduan
    await ambilDataPengaduan()

    // Cari PMI yang baru disimpan
    const pmiTersimpan = dataPMI.value.find(
      item => item.id === pmiBaru.id
    )

    if (!pmiTersimpan) {
      throw new Error('Data PMI baru tidak ditemukan setelah disimpan.')
    }

    // Pilih PMI baru secara otomatis
    pilihPMI(pmiTersimpan)

    // Kembali ke formulir pengaduan
    tampilFormPMI.value = false
    tampilForm.value = true

    pesanSukses.value = 'Data PMI berhasil ditambahkan.'
  } catch (error) {
    console.error('Gagal menambahkan Data PMI:', error)

    alert(
      error.response?.data
        ? JSON.stringify(error.response.data)
        : 'Data PMI gagal disimpan. Silakan periksa kembali.'
    )
  } finally {
    sedangMenyimpanPMI.value = false
  }
}


// Mengambil seluruh data
const ambilDataPengaduan = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const [
      responsePMI,
      responsePenempatan,
      responsePengaduan,
    ] = await Promise.all([
      api.get('admin/data-pmi/'),
      api.get('admin/penempatan-pmi/'),
      api.get('admin/pengaduan-pmi/'),
    ])

    dataPMI.value = responsePMI.data
    dataPenempatan.value = responsePenempatan.data
    dataPengaduan.value = responsePengaduan.data

  } catch (error) {
    console.error('Gagal mengambil data Pengaduan PMI:', error)
    errorMessage.value =
      'Data pengaduan PMI gagal dimuat. Silakan coba kembali.'
  } finally {
    loading.value = false
  }
}

// Membuka form untuk menambah pengaduan
const bukaFormTambah = () => {
  modeEdit.value = false
  idPengaduanDiedit.value = null

  formPengaduan.value = {
    pmi: '',
    penempatan: '',
    tahun_pengaduan: '',
    jenis_pengaduan: '',
    uraian_pengaduan: '',
    status_penanganan: 'Dalam Proses',
  }

  kataKunciPMI.value = ''
  tampilkanHasilPMI.value = false
  errorMessage.value = ''
  pesanSukses.value = ''
  tampilForm.value = true
}

// Membuka form untuk mengedit pengaduan
const bukaFormEdit = (pengaduan) => {
  modeEdit.value = true
  idPengaduanDiedit.value = pengaduan.id

  formPengaduan.value = {
    pmi: pengaduan.pmi,
    penempatan: pengaduan.penempatan || '',
    tahun_pengaduan: pengaduan.tahun_pengaduan,
    jenis_pengaduan: pengaduan.jenis_pengaduan,
    uraian_pengaduan: pengaduan.uraian_pengaduan,
    status_penanganan: pengaduan.status_penanganan,
  }

  kataKunciPMI.value = pengaduan.nama_pmi || ''
  tampilkanHasilPMI.value = false
  errorMessage.value = ''
  pesanSukses.value = ''
  tampilForm.value = true
}

// Menyimpan data pengaduan
const simpanDataPengaduan = async () => {
  sedangMenyimpan.value = true
  errorMessage.value = ''
  pesanSukses.value = ''

  const payload = {
    pmi: formPengaduan.value.pmi,
    penempatan: formPengaduan.value.penempatan || null,
    tahun_pengaduan: formPengaduan.value.tahun_pengaduan,
    jenis_pengaduan: formPengaduan.value.jenis_pengaduan,
    uraian_pengaduan: formPengaduan.value.uraian_pengaduan,
    status_penanganan: formPengaduan.value.status_penanganan,
  }

  try {
    if (modeEdit.value) {
      await api.put(
        `admin/pengaduan-pmi/${idPengaduanDiedit.value}/`,
        payload
      )
      pesanSukses.value = 'Data pengaduan berhasil diperbarui.'
    } else {
      await api.post('admin/pengaduan-pmi/', payload)
      pesanSukses.value = 'Data pengaduan berhasil ditambahkan.'
    }

    tampilForm.value = false
    await ambilDataPengaduan()

  } catch (error) {
    console.error('Gagal menyimpan data pengaduan:', error)

    if (error.response?.data) {
      errorMessage.value = JSON.stringify(error.response.data)
    } else {
      errorMessage.value = 'Data pengaduan gagal disimpan.'
    }
  } finally {
    sedangMenyimpan.value = false
  }
}

// Menghapus data pengaduan
const hapusDataPengaduan = async (id) => {
  const konfirmasi = window.confirm(
    'Apakah Anda yakin ingin menghapus data pengaduan ini?'
  )

  if (!konfirmasi) return

  errorMessage.value = ''
  pesanSukses.value = ''

  try {
    await api.delete(`admin/pengaduan-pmi/${id}/`)
    pesanSukses.value = 'Data pengaduan berhasil dihapus.'
    await ambilDataPengaduan()

  } catch (error) {
    console.error('Gagal menghapus data pengaduan:', error)
    errorMessage.value = 'Data pengaduan gagal dihapus.'
  }
}

onMounted(() => {
  ambilDataPengaduan()
})
</script>


<template>
  <div class="pengaduan-page">

    <!-- BREADCRUMB -->
    <nav class="breadcrumb">
      <RouterLink to="/dashboard">Dashboard</RouterLink>
      <span>›</span>
      <RouterLink to="/dashboard/data-pmi">Kelola Data PMI</RouterLink>
      <span>›</span>
      <span class="breadcrumb-current">Kelola Pengaduan PMI</span>
    </nav>

    <!-- HEADER HALAMAN -->
    <div class="page-header">
      <h1>Kelola Pengaduan PMI</h1>
      <p>Pengelolaan data pengaduan Pekerja Migran Indonesia.</p>
    </div>

    <!-- PANEL DAFTAR PENGADUAN -->
    <div class="pengaduan-content">

      <!-- JUDUL PANEL DAN TOMBOL -->
      <div class="section-header">
        <div>
          <h2>Daftar Pengaduan PMI</h2>
          <p>Kelola informasi pengaduan berdasarkan riwayat penempatan PMI.</p>
        </div>

        <button
          type="button"
          class="btn-primary"
          @click="bukaFormTambah"
        >
          + Tambah Pengaduan
        </button>
      </div>


<!-- FORM TAMBAH / EDIT PENGADUAN -->
<div v-if="tampilForm" class="form-container">

  <div class="form-header">
    <div>
      <h2>
        {{ modeEdit ? 'Edit Pengaduan PMI' : 'Tambah Pengaduan PMI' }}
      </h2>
      <p>Lengkapi informasi pengaduan PMI berikut.</p>
    </div>

    <button
      type="button"
      class="btn-close"
      @click="tampilForm = false"
    >
      ✕
    </button>
  </div>

  <form @submit.prevent="simpanDataPengaduan">

    <!-- PILIH PMI -->
    <div class="form-group">
      <label>Nama PMI <span>*</span></label>

      <div class="search-wrapper">
        <input
          v-model="kataKunciPMI"
          type="text"
          placeholder="Cari nama PMI..."
          autocomplete="off"
          @focus="tampilkanHasilPMI = true"
          @input="
            formPengaduan.pmi = '';
            formPengaduan.penempatan = '';
            tampilkanHasilPMI = true
          "
        />

        <!-- HASIL PENCARIAN -->
        <div
          v-if="tampilkanHasilPMI && hasilPencarianPMI.length > 0"
          class="search-results"
        >
          <button
            v-for="pmi in hasilPencarianPMI"
            :key="pmi.id"
            type="button"
            class="search-result-item"
            @click="pilihPMI(pmi)"
          >
            {{ pmi.nama_lengkap }}
          </button>
        </div>

        <!-- PMI TIDAK DITEMUKAN -->
        <div
          v-if="tampilkanHasilPMI && hasilPencarianPMI.length === 0"
          class="search-results"
        >
          <div class="no-result">
            PMI tidak ditemukan.
          </div>

          <button
            v-if="!modeEdit"
            type="button"
            class="btn-tambah-pmi"
            @click="bukaFormTambahPMI"
          >
            + Tambah Data PMI
          </button>
        </div>
      </div>

      <small v-if="pmiTerpilih" class="selected-info">
        PMI terpilih: {{ pmiTerpilih.nama_lengkap }}
      </small>
    </div>

    <!-- RIWAYAT PENEMPATAN -->
    <div class="form-group">
      <label>Riwayat Penempatan</label>

      <select
        v-model="formPengaduan.penempatan"
        :disabled="!formPengaduan.pmi"
      >
        <option
          v-if="!formPengaduan.pmi"
          value=""
          disabled
        >
          Pilih PMI terlebih dahulu
        </option>

        <option
          v-else-if="riwayatPenempatanPMI.length <= 1"
          value=""
        >
          Tidak terkait penempatan tertentu
        </option>

        <option
          v-else
          value=""
          disabled
        >
          Pilih riwayat penempatan
        </option>

        <option
          v-for="item in riwayatPenempatanPMI"
          :key="item.id"
          :value="item.id"
        >
          {{ item.negara_penempatan }} - {{ item.jabatan }}
          ({{ item.tahun_penempatan }})
        </option>

        <option
          v-if="riwayatPenempatanPMI.length > 1"
          :value="null"
        >
          Tidak terkait penempatan tertentu
        </option>
      </select>

      <small v-if="formPengaduan.pmi && riwayatPenempatanPMI.length === 0">
        PMI ini belum memiliki riwayat penempatan.
      </small>

      <small v-else-if="riwayatPenempatanPMI.length > 1">
        PMI memiliki beberapa riwayat penempatan. Silakan pilih salah satu.
      </small>
    </div>

    <!-- TAHUN PENGADUAN -->
    <div class="form-group">
      <label>Tahun Pengaduan <span>*</span></label>
      <input
        v-model="formPengaduan.tahun_pengaduan"
        type="number"
        placeholder="Contoh: 2026"
        min="1900"
        required
      />
    </div>

    <!-- JENIS PENGADUAN -->
    <div class="form-group">
      <label>Jenis Pengaduan <span>*</span></label>
      <input
        v-model="formPengaduan.jenis_pengaduan"
        type="text"
        placeholder="Masukkan jenis pengaduan"
        required
      />
    </div>

    <!-- URAIAN PENGADUAN -->
    <div class="form-group">
      <label>Uraian Pengaduan <span>*</span></label>
      <textarea
        v-model="formPengaduan.uraian_pengaduan"
        rows="4"
        placeholder="Jelaskan uraian pengaduan..."
        required
      ></textarea>
    </div>

    <!-- STATUS PENANGANAN -->
    <div class="form-group">
      <label>Status Penanganan</label>
      <select v-model="formPengaduan.status_penanganan">
        <option value="Dalam Proses">Dalam Proses</option>
        <option value="Selesai">Selesai</option>
      </select>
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
        class="btn-primary"
        :disabled="sedangMenyimpan"
      >
        {{ sedangMenyimpan ? 'Menyimpan...' : 'Simpan Data' }}
      </button>
    </div>

  </form>
</div>

<!-- FORM TAMBAH DATA PMI -->
<div v-if="tampilFormPMI" class="form-container">

  <div class="form-header">
    <div>
      <h2>Tambah Data PMI</h2>
      <p>Lengkapi identitas PMI sebelum melanjutkan pengisian pengaduan.</p>
    </div>

    <button
      type="button"
      class="btn-close"
      @click="batalTambahPMIDariPengaduan"
    >
      ✕
    </button>
  </div>

  <form @submit.prevent="simpanPMIDariPengaduan">

    <!-- NAMA LENGKAP -->
    <div class="form-group">
      <label>Nama Lengkap <span>*</span></label>
      <input
        v-model="formPMI.nama_lengkap"
        type="text"
        placeholder="Masukkan nama lengkap"
        required
      />
    </div>

    <!-- JENIS KELAMIN -->
    <div class="form-group">
      <label>Jenis Kelamin <span>*</span></label>
      <select v-model="formPMI.jenis_kelamin" required>
        <option value="">Pilih jenis kelamin</option>
        <option value="L">Laki-laki</option>
        <option value="P">Perempuan</option>
      </select>
    </div>

    <!-- NIK -->
    <div class="form-group">
      <label>NIK</label>
      <input
        v-model="formPMI.nik"
        type="text"
        placeholder="Masukkan NIK"
      />
    </div>

    <!-- NOMOR PASPOR -->
    <div class="form-group">
      <label>Nomor Paspor</label>
      <input
        v-model="formPMI.nomor_paspor"
        type="text"
        placeholder="Masukkan nomor paspor"
      />
    </div>

    <!-- NOMOR HP -->
    <div class="form-group">
      <label>Nomor HP</label>
      <input
        v-model="formPMI.nomor_hp"
        type="text"
        placeholder="Masukkan nomor HP"
      />
    </div>

    <!-- TANGGAL LAHIR -->
    <div class="form-group">
      <label>Tanggal Lahir <span>*</span></label>
      <input
        v-model="formPMI.tanggal_lahir"
        type="date"
        required
      />
    </div>

    <!-- KABUPATEN/KOTA -->
    <div class="form-group">
      <label>Kabupaten/Kota <span>*</span></label>
      <input
        v-model="formPMI.kabupaten_kota"
        type="text"
        placeholder="Masukkan kabupaten/kota"
        required
      />
    </div>

    <!-- TOMBOL FORM -->
    <div class="form-actions">
      <button
        type="button"
        class="btn-cancel"
        @click="batalTambahPMIDariPengaduan"
      >
        Batal
      </button>

      <button
        type="submit"
        class="btn-primary"
        :disabled="sedangMenyimpanPMI"
      >
        {{ sedangMenyimpanPMI ? 'Menyimpan...' : 'Simpan Data PMI' }}
      </button>
    </div>

  </form>
</div>


      <!-- PESAN SUKSES -->
      <div v-if="pesanSukses" class="alert-success">
        {{ pesanSukses }}
      </div>

      <!-- PESAN ERROR -->
      <div v-if="errorMessage" class="alert-error">
        {{ errorMessage }}
      </div>

      <!-- TABEL PENGADUAN -->
      <div class="table-container">

        <div v-if="loading" class="empty-state">
          Memuat data pengaduan...
        </div>

        <table v-else>
          <thead>
            <tr>
              <th>No.</th>
              <th>Nama PMI</th>
              <th>Negara Penempatan</th>
              <th>Tahun Pengaduan</th>
              <th>Jenis Pengaduan</th>
              <th>Status</th>
              <th>Aksi</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="(item, index) in dataPengaduan" :key="item.id">
              <td>{{ index + 1 }}</td>
              <td>{{ item.nama_pmi }}</td>
              <td>{{ item.negara_penempatan || '-' }}</td>
              <td>{{ item.tahun_pengaduan }}</td>
              <td>{{ item.jenis_pengaduan }}</td>

              <td>
                <span
                  :class="[
                    'status-badge',
                    item.status_penanganan === 'Selesai'
                      ? 'status-selesai'
                      : 'status-proses'
                  ]"
                >
                  {{ item.status_penanganan }}
                </span>
              </td>

              <td>
                <div class="action-buttons">
                  <button 
                  class="btn-detail"
                  @click="lihatDetailPengaduan(item)"
                  >
                    Detail
                  </button>
          
                  <button
                    class="btn-edit"
                    @click="bukaFormEdit(item)"
                  >
                    Edit
                  </button>

                  <button
                    class="btn-delete"
                    @click="hapusDataPengaduan(item.id)"
                  >
                    Hapus
                  </button>
                </div>
              </td>
            </tr>

            <tr v-if="dataPengaduan.length === 0">
              <td colspan="7" class="empty-state">
                Belum ada data pengaduan PMI.
              </td>
            </tr>
          </tbody>
        </table>


        <div
        v-if="tampilDetail && pengaduanTerpilih"
        class="modal-overlay"
        @click.self="tampilDetail = false">
        <div class="modal-detail">
          <div class="modal-detail-header">
            <div>
              <h2>Detail Pengaduan PMI</h2>
              <p>Informasi lengkap pengaduan PMI</p>
            </div>

            <button 
            type="button" 
            class="btn-close" 
            @click="tampilDetail = false"> 
             ×
          </button>
          </div>
          <div class="detail-konten">
          <!-- INFORMASI PENGADUAN -->

            <div class="detail-section">
              <h3>Informasi Pengaduan</h3>

              <div class="detail-grid">
                <div class="detail-item">
                  <label>Nomor Pengaduan</label>
                  <p>#{{ pengaduanTerpilih.id }}</p>
                </div>

                <div class="detail-item">
                  <label>Sumber Pengaduan</label>
                  <p>{{ pengaduanTerpilih.sumber_pengaduan || '-' }}</p>
                </div>

                <div class="detail-item">
                  <label>Tahun Pengaduan</label>
                  <p>{{ pengaduanTerpilih.tahun_pengaduan || '-'}}</p>
                </div>

                <div class="detail-item">
                  <label>Jenis Pengaduan</label>
                  <p>{{ pengaduanTerpilih.jenis_pengaduan || '-'}}</p>
                </div>

                <div class="detail-item">
                  <label>Tanggal Kejadian</label>
                  <p>{{ pengaduanTerpilih.tanggal_kejadian || '-'}}</p>
                </div>

                <div class="detail-item">
                  <label>Status Penanganan</label>
                  <p>
                    <span class="status-badge status-proses">
                    {{ pengaduanTerpilih.status_penanganan  }}
                    </span>
                  </p>
                </div>
              </div>
            </div>


<!-- DATA PMI -->
<div class="detail-section">
  <h3>Data Pekerja Migran Indonesia</h3>

  <div class="detail-grid">
    <div class="detail-item">
      <label>Nama PMI</label>
      <p>{{ pengaduanTerpilih.data_pmi?.nama_lengkap || pengaduanTerpilih.nama_pmi || '-' }}</p>
    </div>

    <div class="detail-item">
      <label>NIK</label>
      <p>{{ pengaduanTerpilih.data_pmi?.nik || '-' }}</p>
    </div>

    <div class="detail-item">
      <label>Nomor Paspor</label>
      <p>{{ pengaduanTerpilih.data_pmi?.nomor_paspor || '-' }}</p>
    </div>

    <div class="detail-item">
      <label>Jenis Kelamin</label>
      <p>
        {{
          pengaduanTerpilih.data_pmi?.jenis_kelamin === 'L'
            ? 'Laki-laki'
            : pengaduanTerpilih.data_pmi?.jenis_kelamin === 'P'
              ? 'Perempuan'
              : '-'
        }}
      </p>
    </div>

    <div class="detail-item">
      <label>Tanggal Lahir</label>
      <p>{{ pengaduanTerpilih.data_pmi?.tanggal_lahir || '-' }}</p>
    </div>

    <div class="detail-item">
      <label>Nomor HP</label>
      <p>{{ pengaduanTerpilih.data_pmi?.nomor_hp || '-' }}</p>
    </div>

    <div class="detail-item">
      <label>Kabupaten/Kota Asal</label>
      <p>{{ pengaduanTerpilih.data_pmi?.kabupaten_kota || '-' }}</p>
    </div>
  </div>
</div>

<!-- INFORMASI PENEMPATAN -->
<div class="detail-section">
  <h3>Informasi Penempatan</h3>

  <div v-if="pengaduanTerpilih.informasi_penempatan" class="detail-grid">
    <div class="detail-item">
      <label>Negara Penempatan</label>
      <p>
        {{ pengaduanTerpilih.informasi_penempatan.negara_penempatan || '-' }}
      </p>
    </div>

    <div class="detail-item">
      <label>Jabatan</label>
      <p>
        {{ pengaduanTerpilih.informasi_penempatan.jabatan || '-' }}
      </p>
    </div>

    <div class="detail-item">
      <label>Tahun Penempatan</label>
      <p>
        {{ pengaduanTerpilih.informasi_penempatan.tahun_penempatan || '-' }}
      </p>
    </div>
  </div>

  <p v-else class="dokumen-kosong">
    Pengaduan ini tidak terkait dengan riwayat penempatan tertentu.
  </p>
</div>



            <!-- KRONOLOGI DAN HARAPAN -->
             <div class="detail-section">
              <label>Detail Permasalahan</label>

              <div class="detail-item detail-full detail detail-uraian">
                <label>Kronologi Pengaduan</label>
                <p>{{ pengaduanTerpilih.uraian_pengaduan || 'Belum ada uraian pengaduan' }}</p>
              </div>

              <div class="detail-item detail-full detail-uraian">
                <label>Harapan Penyelesaian</label>
                <p>{{ pengaduanTerpilih.harapan_penyelesaian || 'Belum ada harapan penyelesaian'}}</p>
              </div>
             </div>

            <!-- DOKUMEN PENDUKUNG -->
             <div class="detail-section">
              <h3>Dokumen Pendukung</h3>

              <div v-if="dokumenPengaduan.length > 0" class="daftar-dokumen">
                <div
                v-for="dokumen in dokumenPengaduan"
                :key="dokumen.id"
                class="item-dokumen">

                <div class="info-dokumen">
                  <span class="nama-dokumen">
                    {{ dokumen.jenis_dokumen }}
                  </span>

                  <small>
                    {{ new Date(dokumen.created_at).toLocaleDateString('id-ID') }}
                  </small>
                </div>

                <button
                type="button"
                class="btn-unduh-dokumen"
                @click="unduhDokumen(dokumen)">
                  Unduh
                </button>
              </div>
              </div>

              <p v-else class="dokumen-kosong">
                Belum ada dokumen pendukung
              </p>
             </div>
          </div>



          <div class="modal-detail-footer">
            <button
            type="button"
            class="btn-primary"
            @click="tampilDetail = false"
            >
          Tutup
        </button>
          </div>

        </div>
        </div>
      </div>
    </div>
  </div>
</template>


<style scoped>

.pengaduan-page {
  padding: 24px;
  color: #172B4D;
}

/* HEADER HALAMAN */
.page-header {
  padding: 20px 25px;
  margin-bottom: 24px;
  background: #17365d;
  color: white;
  border-left: 5px solid #d6a638;
  border-radius: 8px;
}

.page-header h1 {
  margin: 0 0 7px;
  font-size: 24px;
  font-weight: 700;
}

.page-header p {
  margin: 0;
  color: #e2eaf3;
  font-size: 14px;
}

/* PANEL DAFTAR PENGADUAN */
.pengaduan-content {
  padding: 25px;
  background: #fff;
  border: 1px solid #e0e5eb;
  border-radius: 8px;
}

/* JUDUL PANEL */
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
  font-weight: 700;
}

.section-header p {
  margin: 0;
  color: #718096;
  font-size: 13px;
}

/* TOMBOL UTAMA */
.btn-primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 10px 16px;
  border: none;
  border-radius: 5px;
  background: #17365d;
  color: white;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s ease;
}

.btn-primary:hover {
  background: #244b78;
}

.btn-primary:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* FORM */
.form-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
}

.form-header h2 {
  margin: 0;
  font-weight: 700;
}

.form-header p {
  margin: 6px 0 0;
  color: #64748b;
  font-size: 14px;
}

.form-container {
  padding: 20px;
  margin-bottom: 24px;
  background: #fff;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}

.form-container form {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 18px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 0;
}

.form-group label {
  font-size: 14px;
  font-weight: 600;
}

.form-group label span {
  color: #dc2626;
}

.form-group input,
.form-group select,
.form-group textarea {
  width: 100%;
  box-sizing: border-box;
  padding: 11px 12px;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  font: inherit;
  font-size: 14px;
  outline: none;
  background: #fff;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  border-color: #2563eb;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
}

.form-group textarea {
  resize: vertical;
}

.form-group:nth-child(1),
.form-group:nth-child(5),
.form-actions {
  grid-column: 1 / -1;
}

.form-group small {
  color: #64748b;
  font-size: 12px;
}

/* PENCARIAN PMI */
.search-wrapper {
  position: relative;
}

.search-results {
  position: absolute;
  z-index: 20;
  top: calc(100% + 4px);
  left: 0;
  right: 0;
  max-height: 220px;
  overflow-y: auto;
  background: #fff;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  box-shadow: 0 5px 15px rgba(15, 23, 42, 0.12);
}

.search-result-item {
  display: block;
  width: 100%;
  padding: 11px 12px;
  border: none;
  background: #fff;
  text-align: left;
  font-size: 14px;
  cursor: pointer;
}

.search-result-item:hover {
  background: #f1f5f9;
}

.no-result {
  padding: 12px;
  color: #64748b;
  font-size: 13px;
}

.selected-info {
  color: #166534 !important;
}

/* TOMBOL FORM */
.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  padding-top: 8px;
  border-top: 1px solid #e2e8f0;
}

.btn-cancel,
.btn-edit,
.btn-delete,
.btn-close {
  border: none;
  border-radius: 5px;
  padding: 10px 16px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
}

.btn-cancel {
  background: #e2e8f0;
  color: #334155;
}

.btn-close {
  padding: 7px 11px;
  background: #f1f5f9;
  color: #475569;
}

/* TABEL */
.table-container {
  width: 100%;
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  min-width: 850px;
}

th,
td {
  padding: 13px 14px;
  border-bottom: 1px solid #e2e8f0;
  text-align: left;
  font-size: 13px;
}

th {
  background: #f8fafc;
  color: #334155;
  font-weight: 700;
  white-space: nowrap;
}

tbody tr:hover {
  background: #f8fafc;
}

.action-buttons {
  display: flex;
  gap: 8px;
}

.btn-edit {
  background: #dbeafe;
  color: #1d4ed8;
}

.btn-delete {
  background: #fee2e2;
  color: #b91c1c;
}

/* STATUS */
.status-badge {
  display: inline-block;
  padding: 5px 9px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 600;
  white-space: nowrap;
}

.status-proses {
  background: #fef3c7;
  color: #92400e;
}

.status-selesai {
  background: #dcfce7;
  color: #166534;
}

/* PESAN */
.empty-state {
  padding: 24px;
  text-align: center;
  color: #64748b;
}

.alert-success,
.alert-error {
  padding: 12px 16px;
  margin-bottom: 16px;
  border-radius: 8px;
  font-size: 13px;
}

.alert-success {
  background: #dcfce7;
  color: #166534;
}

.alert-error {
  background: #fee2e2;
  color: #b91c1c;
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

/* RESPONSIVE */
@media (max-width: 768px) {
  .pengaduan-page {
    padding: 16px;
  }

  .section-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .section-header .btn-primary {
    width: 100%;
  }

  .form-container form {
    grid-template-columns: 1fr;
  }

  .form-group:nth-child(1),
  .form-group:nth-child(5),
  .form-actions {
    grid-column: 1;
  }
}


/* TOMBOL DETAIL */
.btn-detail {
  padding: 10px 14px;
  border: none;
  border-radius: 5px;
  background: #e2e8f0;
  color: #334155;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
}

.btn-detail:hover {
  background: #cbd5e1;
}

/* MODAL DETAIL */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.55);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  z-index: 9999;
}

.modal-detail {
  background: #fff;
  width: 100%;
  max-width: 750px;
  max-height: 85vh;
  overflow-y: auto;
  border-radius: 12px;
  padding: 25px;
  box-shadow: 0 15px 45px rgba(0, 0, 0, 0.18);
}

/* HEADER MODAL */
.modal-detail-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  border-bottom: 1px solid #e8e8e8;
  padding-bottom: 16px;
  margin-bottom: 20px;
}

.modal-detail-header h2 {
  color: #17365d;
  margin: 0 0 6px;
  font-size: 20px;
  font-weight: 700;
}

.modal-detail-header p {
  color: #718096;
  margin: 0;
  font-size: 13px;
}

/* KONTEN DETAIL */
.detail-konten {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  column-gap: 28px;
  row-gap: 20px;
}

.detail-item {
  min-width: 0;
}

.detail-item label {
  display: block;
  color: #718096;
  font-size: 12px;
  font-weight: 600;
  margin-bottom: 7px;
}

.detail-item p {
  margin: 0;
  color: #263445;
  font-size: 14px;
  line-height: 1.6;
  overflow-wrap: anywhere;
}

/* URAIAN PENGADUAN */
.detail-uraian {
  grid-column: 1 / -1;
  padding: 17px 18px;
  background: #f8f7f3;
  border-radius: 8px;
}

.detail-uraian label {
  color: #8b7653;
  margin-bottom: 8px;
}

.detail-uraian p {
  white-space: pre-wrap;
  line-height: 1.7;
}

/* FOOTER MODAL */
.modal-detail-footer {
  display: flex;
  justify-content: flex-end;
  border-top: 1px solid #e8e8e8;
  margin-top: 22px;
  padding-top: 17px;
}

/* RESPONSIVE */
@media (max-width: 600px) {
  .modal-detail {
    padding: 20px;
  }

  .detail-konten {
    grid-template-columns: 1fr;
    row-gap: 16px;
  }

  .detail-uraian {
    grid-column: 1;
  }
}


/* DETAIL PENGADUAN - PEMBAGIAN BAGIAN */
.detail-konten {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.detail-section {
  padding-bottom: 20px;
  border-bottom: 1px solid #e8edf2;
}

.detail-section:last-child {
  padding-bottom: 0;
  border-bottom: none;
}

.detail-section h3 {
  margin: 0 0 16px;
  color: #17365d;
  font-size: 15px;
  font-weight: 700;
}

.detail-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 18px 28px;
}

.detail-item {
  min-width: 0;
}

.detail-item label {
  display: block;
  margin-bottom: 6px;
  color: #718096;
  font-size: 12px;
  font-weight: 600;
}

.detail-item p {
  margin: 0;
  color: #263445;
  font-size: 13px;
  line-height: 1.6;
  overflow-wrap: anywhere;
}

.detail-full {
  grid-column: 1 / -1;
}

.detail-uraian {
  padding: 15px;
  margin-bottom: 12px;
  background: #f8f7f3;
  border-radius: 8px;
}

.detail-uraian:last-child {
  margin-bottom: 0;
}

.detail-uraian p {
  white-space: pre-wrap;
  line-height: 1.7;
}

@media (max-width: 600px) {
  .detail-grid {
    grid-template-columns: 1fr;
    gap: 15px;
  }

  .detail-full {
    grid-column: 1;
  }
}

/* DOKUMEN PENDUKUNG */
.daftar-dokumen {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.item-dokumen {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  padding: 12px 15px;
  background: #f8f7f3;
  border: 1px solid #e8e8e8;
  border-radius: 8px;
}

.info-dokumen {
  display: flex;
  flex-direction: column;
  gap: 5px;
  min-width: 0;
}

.nama-dokumen {
  color: #263445;
  font-size: 13px;
  font-weight: 600;
}

.info-dokumen small {
  color: #718096;
  font-size: 11px;
}

.btn-unduh-dokumen {
  flex-shrink: 0;
  padding: 7px 14px;
  background: #17365d;
  color: #fff;
  border: none;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s ease;
}

.btn-unduh-dokumen:hover {
  background: #244b78;
}

.dokumen-kosong {
  margin: 0;
  padding: 13px 15px;
  background: #f8f7f3;
  border-radius: 8px;
  color: #718096;
  font-size: 13px;
}


</style>