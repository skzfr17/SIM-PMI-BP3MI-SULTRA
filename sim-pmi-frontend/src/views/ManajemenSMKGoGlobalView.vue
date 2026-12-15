<script setup>
import { ref, onMounted, watch, computed } from 'vue'
import {
  ArrowLeft,
  BookOpen,
  Users,
  GraduationCap,
  ClipboardList,
  TrendingUp,
} from '@lucide/vue'

import api from '../services/api'


const halamanAktif = ref('Program')

const daftarMenu = [
  'Program',
  'Pelatihan',
  'Peserta',
  'Progress Bulanan'
]

// Status halaman
const loading = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

// Hapus notifikasi ketika berpindah tab
watch(halamanAktif, () => {
  successMessage.value = ''
  errorMessage.value = ''
})

// Data Program
const daftarProgram = ref([])

const daftarPelatihan = ref([])

// Pelatihan yang sedang dibuka detail tahapannya
const pelatihanTahapanAktif = ref(null)


// Form Pelatihan
const tampilkanFormPelatihan = ref(false)
const menyimpanPelatihan = ref(false)
const errorFormPelatihan = ref('')

const formPelatihan = ref({
  program: '',
  nama_pelatihan: '',
  nama_lembaga_penyelenggara: '',
  negara_tujuan: '',
  deskripsi: '',
  status: true,
})

const daftarPeserta = ref([])

// Menampilkan atau menyembunyikan pop-up filter peserta
const tampilkanFilterPeserta = ref(false)

// Filter Data Peserta
const filterPeserta = ref({
  pencarian: '',
  program: '',
  pelatihan: '',
  provinsi: '',
  negara: '',
  status: '',
})

// Daftar provinsi berdasarkan data peserta
const pilihanProvinsi = computed(() => {
  return [...new Set(
    daftarPeserta.value
      .map(peserta => peserta.provinsi)
      .filter(Boolean)
  )].sort()
})

// Daftar negara penempatan berdasarkan data peserta
const pilihanNegaraPeserta = computed(() => {
  return [...new Set(
    daftarPeserta.value
      .map(peserta => peserta.negara_tujuan)
      .filter(Boolean)
  )].sort()
})

// Pelatihan menyesuaikan Program yang dipilih
const pilihanPelatihanPeserta = computed(() => {
  if (!filterPeserta.value.program) {
    return daftarPelatihan.value
  }

  return daftarPelatihan.value.filter(
    pelatihan =>
      pelatihan.program === Number(filterPeserta.value.program)
  )
})

// Menyaring data peserta berdasarkan filter
const pesertaTersaring = computed(() => {
  let hasil = [...daftarPeserta.value]

  const kataKunci = filterPeserta.value.pencarian
    .toLowerCase()
    .trim()

  // Filter pencarian nama peserta
  if (kataKunci) {
    hasil = hasil.filter(peserta =>
      peserta.nama_lengkap.toLowerCase().includes(kataKunci)
    )
  }

  // Filter Program
  if (filterPeserta.value.program) {
    const idPelatihan = pilihanPelatihanPeserta.value.map(
      pelatihan => pelatihan.id
    )

    hasil = hasil.filter(peserta =>
      idPelatihan.includes(peserta.pelatihan)
    )
  }

  // Filter Pelatihan
  if (filterPeserta.value.pelatihan) {
    hasil = hasil.filter(
      peserta =>
        peserta.pelatihan === Number(filterPeserta.value.pelatihan)
    )
  }

  // Filter Provinsi
  if (filterPeserta.value.provinsi) {
    hasil = hasil.filter(
      peserta => peserta.provinsi === filterPeserta.value.provinsi
    )
  }

  // Filter Negara Penempatan
  if (filterPeserta.value.negara) {
    hasil = hasil.filter(
      peserta => peserta.negara_tujuan === filterPeserta.value.negara
    )
  }

  // Filter Status Peserta
  if (filterPeserta.value.status) {
    hasil = hasil.filter(
      peserta => peserta.status_peserta === filterPeserta.value.status
    )
  }

  return hasil
})

// Reset seluruh filter peserta
const resetFilterPeserta = () => {
  filterPeserta.value = {
    pencarian: '',
    program: '',
    pelatihan: '',
    provinsi: '',
    negara: '',
    status: '',
  }
}

// Form Peserta
const tampilkanFormPeserta = ref(false)
const menyimpanPeserta = ref(false)
const errorFormPeserta = ref('')

const formPeserta = ref({
  pelatihan: '',
  nama_lengkap: '',
  asal_kota: '',
  provinsi: '',
  negara_tujuan: '',
  status_peserta: 'Selesai Pelatihan',
  skema_penempatan: '',
})

// Mengisi negara penempatan otomatis berdasarkan pelatihan
watch(
  () => formPeserta.value.pelatihan,
  (idPelatihan) => {
    const pelatihan = daftarPelatihan.value.find(
      item => item.id === Number(idPelatihan)
    )

    formPeserta.value.negara_tujuan = pelatihan
      ? pelatihan.negara_tujuan || ''
      : ''
  }
)

//Progress
const tampilkanFormProgress = ref(false)
const idProgressDiedit = ref(null)
const errorFormProgress = ref('')
const daftarProgress = ref([])
const daftarRekapProgress = ref([])

const formProgress = ref({
  pelatihan: '',
  bulan: '',
  tahun: new Date().getFullYear(),
  jumlah_peserta_awal: 0,
  jumlah_peserta_akhir: 0,
  saldo_awal_belum_ada_p3mi: 0,
  saldo_awal_siap_penempatan: 0,
  saldo_awal_proses_penempatan: 0,
  saldo_awal_penempatan: 0,
  pindah_ke_siap_penempatan: 0,
  pindah_ke_proses_penempatan: 0,
  pindah_ke_penempatan: 0,
  negara_penempatan: '',
  status_pelatihan: 'Sedang Pelatihan',
})


watch(
  () => formProgress.value.pelatihan,
  (idPelatihan) => {
    const pelatihanDipilih = daftarPelatihan.value.find(
      item => Number(item.id) === Number(idPelatihan)
    )

    formProgress.value.negara_penempatan =
      pelatihanDipilih?.negara_tujuan || ''
  }
)




// Data Tahapan
const daftarTahapan = ref([])

// Form Tahapan
const tampilkanFormTahapan = ref(false)
const menyimpanTahapan = ref(false)
const errorFormTahapan = ref('')

// Membuka atau menutup detail tahapan berdasarkan pelatihan
const bukaDetailTahapan = (pelatihan) => {
  if (pelatihanTahapanAktif.value === pelatihan.id) {
    pelatihanTahapanAktif.value = null
  } else {
    pelatihanTahapanAktif.value = pelatihan.id
  }
}


const formTahapan = ref({
  pelatihan: '',
  nama_tahapan: '',
  deskripsi: '',
  urutan: 1,
  status: true,
})

// Data Riwayat Perkembangan
const daftarRiwayat = ref([])

// Detail riwayat peserta yang sedang dibuka
const pesertaRiwayatAktif = ref(null)

// Mengambil seluruh riwayat milik peserta yang dipilih
const riwayatPesertaAktif = computed(() => {
  if (!pesertaRiwayatAktif.value) return []

  return daftarRiwayat.value
    .filter(
      riwayat =>
        riwayat.peserta === pesertaRiwayatAktif.value.peserta
    )
    .sort((a, b) => {
      const tanggalA = a.tanggal_mulai || a.created_at
      const tanggalB = b.tanggal_mulai || b.created_at

      return new Date(tanggalA) - new Date(tanggalB)
    })
})

// Menampilkan tahapan sesuai pelatihan peserta yang dipilih
const daftarTahapanRiwayat = computed(() => {
  if (!formRiwayat.value.peserta) return []

  const pesertaTerpilih = daftarPeserta.value.find(
    peserta => peserta.id === Number(formRiwayat.value.peserta)
  )

  if (!pesertaTerpilih) return []

  return daftarTahapan.value.filter(
    tahapan => tahapan.pelatihan === pesertaTerpilih.pelatihan
  )
})

// Mengambil satu riwayat terbaru untuk setiap peserta
const daftarRiwayatTerbaru = computed(() => {
  const kelompokPeserta = new Map()

  daftarRiwayat.value.forEach((riwayat) => {
    const idPeserta = riwayat.peserta
    const riwayatSebelumnya = kelompokPeserta.get(idPeserta)

    const waktuRiwayat = riwayat.tanggal_mulai
      ? new Date(riwayat.tanggal_mulai).getTime()
      : new Date(riwayat.created_at).getTime()

    const waktuSebelumnya = riwayatSebelumnya
      ? (riwayatSebelumnya.tanggal_mulai
          ? new Date(riwayatSebelumnya.tanggal_mulai).getTime()
          : new Date(riwayatSebelumnya.created_at).getTime())
      : 0

    if (!riwayatSebelumnya || waktuRiwayat > waktuSebelumnya) {
      kelompokPeserta.set(idPeserta, riwayat)
    }
  })

  return Array.from(kelompokPeserta.values()).sort((a, b) =>
    a.nama_peserta.localeCompare(b.nama_peserta)
  )
})

// Form Riwayat Perkembangan
const tampilkanFormRiwayat = ref(false)
const menyimpanRiwayat = ref(false)
const errorFormRiwayat = ref('')

// Menyimpan ID Riwayat yang sedang diedit
const idRiwayatDiedit = ref(null)

// Form data Riwayat Perkembangan
const formRiwayat = ref({
  peserta: '',
  tahapan: '',
  status: 'Dalam Proses',
  tanggal_mulai: '',
  tanggal_selesai: '',
  keterangan: '',
})


// Mengosongkan pilihan tahapan ketika peserta berubah
watch(
  () => formRiwayat.value.peserta,
  () => {
    formRiwayat.value.tahapan = ''
  }
)

// Menyimpan ID Tahapan yang sedang diedit
const idTahapanDiedit = ref(null)



// Menyimpan ID Peserta yang sedang diedit
const idPesertaDiedit = ref(null)

// Menyimpan ID Pelatihan yang sedang diedit
const idPelatihanDiedit = ref(null)

// Form Program
const tampilkanFormProgram = ref(false)
const menyimpanProgram = ref(false)
const errorFormProgram = ref('')

const formProgram = ref({
  nama_program: '',
  tahun: new Date().getFullYear(),
  deskripsi: '',
  status: true,
})

// Menyimpan ID Program yang sedang diedit
const idProgramDiedit = ref(null)

// Membuka formulir Edit Program
const editProgram = (program) => {
  errorFormProgram.value = ''
  successMessage.value = ''

  idProgramDiedit.value = program.id

  formProgram.value = {
    nama_program: program.nama_program,
    tahun: program.tahun,
    deskripsi: program.deskripsi || '',
    status: program.status,
  }

  tampilkanFormProgram.value = true
}

// Membuka formulir Program
const bukaFormProgram = () => {
  errorFormProgram.value = ''

  formProgram.value = {
    nama_program: '',
    tahun: new Date().getFullYear(),
    deskripsi: '',
    status: true,
  }

  tampilkanFormProgram.value = true
}

// Menyimpan data Program
// Menyimpan atau memperbarui data Program
const simpanProgram = async () => {
  menyimpanProgram.value = true
  errorFormProgram.value = ''
  successMessage.value = ''

  try {
    const payload = {
      nama_program: formProgram.value.nama_program,
      tahun: formProgram.value.tahun,
      deskripsi: formProgram.value.deskripsi,
      status: formProgram.value.status,
    }

    if (idProgramDiedit.value) {
      await api.patch(
        `admin/smk-go-global/program/${idProgramDiedit.value}/`,
        payload
      )

      successMessage.value = 'Program berhasil diperbarui.'
    } else {
      await api.post(
        'admin/smk-go-global/program/',
        payload
      )

      successMessage.value = 'Program berhasil ditambahkan.'
    }

    tampilkanFormProgram.value = false
    idProgramDiedit.value = null

    await ambilDataProgram()

  } catch (error) {
    console.error('Gagal menyimpan Program:', error)

    const dataError = error.response?.data

    if (dataError && typeof dataError === 'object') {
      errorFormProgram.value = Object.entries(dataError)
        .map(([field, pesan]) => {
          const detail = Array.isArray(pesan)
            ? pesan.join(', ')
            : pesan

          return `${field}: ${detail}`
        })
        .join('\n')
    } else {
      errorFormProgram.value = 'Gagal menyimpan data Program.'
    }

  } finally {
    menyimpanProgram.value = false
  }
}

// Menghapus data Program
const hapusProgram = async (program) => {
  const konfirmasi = window.confirm(
    `Apakah Anda yakin ingin menghapus Program "${program.nama_program}"?`
  )

  if (!konfirmasi) return

  errorMessage.value = ''
  successMessage.value = ''

  try {
    await api.delete(
      `admin/smk-go-global/program/${program.id}/`
    )

    successMessage.value = 'Program berhasil dihapus.'

    await ambilDataProgram()

  } catch (error) {
    console.error('Gagal menghapus Program:', error)

    if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk menghapus Program.'
    } else {
      errorMessage.value = 'Gagal menghapus Program.'
    }
  }
}

// Mengambil data Program dari API
const ambilDataProgram = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('admin/smk-go-global/program/')
    daftarProgram.value = response.data
  } catch (error) {
    console.error('Gagal mengambil data Program:', error)

    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login tidak valid. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk mengelola Program.'
    } else {
      errorMessage.value = 'Gagal mengambil data Program.'
    }
  } finally {
    loading.value = false
  }
}

// Mengambil data Pelatihan dari API
const ambilDataPelatihan = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get(
      'admin/smk-go-global/pelatihan/'
    )

    daftarPelatihan.value = response.data

  } catch (error) {
    console.error('Gagal mengambil data Pelatihan:', error)

    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login tidak valid. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk mengelola Pelatihan.'
    } else {
      errorMessage.value = 'Gagal mengambil data Pelatihan.'
    }

  } finally {
    loading.value = false
  }
}

// Mengambil data Peserta dari API
const ambilDataPeserta = async () => {
  loading.value = true
  errorMessage.value = ''
  try {
    const response = await api.get('admin/smk-go-global/peserta/')
    daftarPeserta.value = response.data
  } catch (error) {
    console.error('Gagal mengambil data Peserta:', error)
    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login tidak valid. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk mengelola Peserta.'
    } else {
      errorMessage.value = 'Gagal mengambil data Peserta.'
    }
  } finally {
    loading.value = false
  }
}

// Mengambil data Tahapan dari API
const ambilDataTahapan = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('admin/smk-go-global/tahapan/')
    daftarTahapan.value = response.data
  } catch (error) {
    console.error('Gagal mengambil data Tahapan:', error)

    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login tidak valid. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk mengelola Tahapan.'
    } else {
      errorMessage.value = 'Gagal mengambil data Tahapan.'
    }
  } finally {
    loading.value = false
  }
}


// Mengambil Data Riwayat Perkembangan
const ambilDataRiwayat = async () => {
  loading.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('admin/smk-go-global/riwayat/')
    daftarRiwayat.value = response.data
  } catch (error) {
    if (error.response?.status === 401) {
      errorMessage.value = 'Sesi login telah berakhir. Silakan login kembali.'
    } else if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki izin untuk melihat data riwayat perkembangan.'
    } else {
      errorMessage.value = 'Gagal mengambil data riwayat perkembangan.'
    }
  } finally {
    loading.value = false
  }
}

// Membuka detail riwayat peserta
const bukaDetailRiwayat = (riwayat) => {
  pesertaRiwayatAktif.value = riwayat
}

// Menutup detail riwayat peserta
const tutupDetailRiwayat = () => {
  pesertaRiwayatAktif.value = null
}

// Menutup Form Riwayat Perkembangan
const tutupFormRiwayat = () => {
  tampilkanFormRiwayat.value = false
  idRiwayatDiedit.value = null
  errorFormRiwayat.value = ''
}

// Menyimpan Riwayat Perkembangan
const simpanRiwayat = async () => {
  errorFormRiwayat.value = ''

  if (!formRiwayat.value.peserta || !formRiwayat.value.tahapan) {
    errorFormRiwayat.value = 'Peserta dan tahapan wajib dipilih.'
    return
  }

  menyimpanRiwayat.value = true

  try {
    const data = {
  ...formRiwayat.value,
  peserta: Number(formRiwayat.value.peserta),
  tahapan: Number(formRiwayat.value.tahapan),
  tanggal_mulai: formRiwayat.value.tanggal_mulai || null,
  tanggal_selesai: formRiwayat.value.tanggal_selesai || null,
}

    if (idRiwayatDiedit.value) {
      await api.put(
        `admin/smk-go-global/riwayat/${idRiwayatDiedit.value}/`,
        data
      )
      successMessage.value = 'Riwayat perkembangan berhasil diperbarui.'
    } else {
      await api.post('admin/smk-go-global/riwayat/', data)
      successMessage.value = 'Riwayat perkembangan berhasil ditambahkan.'
    }

    tutupFormRiwayat()
    await ambilDataRiwayat()
  } catch (error) {
    errorFormRiwayat.value =
      error.response?.data?.detail ||
      'Gagal menyimpan riwayat perkembangan.'
  } finally {
    menyimpanRiwayat.value = false
  }
}

// Mengedit Riwayat Perkembangan
const editRiwayat = (riwayat) => {
  idRiwayatDiedit.value = riwayat.id

  formRiwayat.value = {
    peserta: riwayat.peserta,
    tahapan: riwayat.tahapan,
    status: riwayat.status,
    tanggal_mulai: riwayat.tanggal_mulai || '',
    tanggal_selesai: riwayat.tanggal_selesai || '',
    keterangan: riwayat.keterangan || '',
  }

  errorFormRiwayat.value = ''
  tampilkanFormRiwayat.value = true
}

// Menghapus Riwayat Perkembangan
const hapusRiwayat = async (id) => {
  const konfirmasi = confirm(
    'Apakah Anda yakin ingin menghapus riwayat perkembangan ini?'
  )

  if (!konfirmasi) return

  try {
    await api.delete(`admin/smk-go-global/riwayat/${id}/`)
    successMessage.value = 'Riwayat perkembangan berhasil dihapus.'
    await ambilDataRiwayat()
  } catch (error) {
    errorMessage.value =
      error.response?.data?.detail ||
      'Gagal menghapus riwayat perkembangan.'
  }
}

// Membuka Form Riwayat Perkembangan
const bukaFormRiwayat = (pesertaId = '') => {
  idRiwayatDiedit.value = null

  formRiwayat.value = {
    peserta: pesertaId,
    tahapan: '',
    status: 'Dalam Proses',
    tanggal_mulai: '',
    tanggal_selesai: '',
    keterangan: '',
  }

  errorFormRiwayat.value = ''
  tampilkanFormRiwayat.value = true
}

// Membuka formulir tambah Tahapan
const bukaFormTahapan = (pelatihanId = '') => {
  errorFormTahapan.value = ''
  idTahapanDiedit.value = null

  formTahapan.value = {
    pelatihan: pelatihanId,
    nama_tahapan: '',
    deskripsi: '',
    urutan: 1,
    status: true,
  }

  tampilkanFormTahapan.value = true
}


// Membuka formulir edit Tahapan
// Membuka formulir edit Tahapan
const editTahapan = (tahapan) => {
  errorFormTahapan.value = ''
  idTahapanDiedit.value = tahapan.id

  formTahapan.value = {
    pelatihan: tahapan.pelatihan,
    nama_tahapan: tahapan.nama_tahapan,
    deskripsi: tahapan.deskripsi || '',
    urutan: tahapan.urutan,
    status: tahapan.status,
  }

  tampilkanFormTahapan.value = true
}


// Menyimpan atau memperbarui data Tahapan
const simpanTahapan = async () => {
  menyimpanTahapan.value = true
  errorFormTahapan.value = ''
  successMessage.value = ''

  try {
    const payload = {
  pelatihan: formTahapan.value.pelatihan,
  nama_tahapan: formTahapan.value.nama_tahapan,
  deskripsi: formTahapan.value.deskripsi,
  urutan: formTahapan.value.urutan,
  status: formTahapan.value.status,
}

    if (idTahapanDiedit.value) {
      await api.patch(
        `admin/smk-go-global/tahapan/${idTahapanDiedit.value}/`,
        payload
      )
      successMessage.value = 'Tahapan berhasil diperbarui.'
    } else {
      await api.post('admin/smk-go-global/tahapan/', payload)
      successMessage.value = 'Tahapan berhasil ditambahkan.'
    }

    tampilkanFormTahapan.value = false
    idTahapanDiedit.value = null
    await ambilDataTahapan()
  } catch (error) {
    console.error('Gagal menyimpan Tahapan:', error)

    const dataError = error.response?.data
    if (dataError && typeof dataError === 'object') {
      errorFormTahapan.value = Object.entries(dataError)
        .map(([field, pesan]) => {
          const detail = Array.isArray(pesan) ? pesan.join(', ') : pesan
          return `${field}: ${detail}`
        })
        .join('\n')
    } else {
      errorFormTahapan.value = 'Gagal menyimpan data Tahapan.'
    }
  } finally {
    menyimpanTahapan.value = false
  }
}

// Menghapus data Tahapan
const hapusTahapan = async (tahapan) => {
  const konfirmasi = window.confirm(
    `Apakah Anda yakin ingin menghapus tahapan "${tahapan.nama_tahapan}"?`
  )

  if (!konfirmasi) return

  errorMessage.value = ''
  successMessage.value = ''

  try {
    await api.delete(`admin/smk-go-global/tahapan/${tahapan.id}/`)
    successMessage.value = 'Tahapan berhasil dihapus.'
    await ambilDataTahapan()
  } catch (error) {
    console.error('Gagal menghapus Tahapan:', error)

    if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk menghapus Tahapan.'
    } else {
      errorMessage.value = 'Gagal menghapus Tahapan.'
    }
  }
}

// Membuka formulir tambah Peserta
const bukaFormPeserta = () => {
  errorFormPeserta.value = ''
  idPesertaDiedit.value = null

  formPeserta.value = {
    pelatihan: '',
    nama_lengkap: '',
    asal_kota: '',
    provinsi: '',
    negara_tujuan: '',
    status_peserta: 'Selesai Pelatihan',
    skema_penempatan: '',
  }

  tampilkanFormPeserta.value = true
}

// Membuka Form Progress Terkini
// Membuka Form Progress Terkini
const bukaFormProgress = async () => {
  errorFormProgress.value = ''
  idProgressDiedit.value = null

  formProgress.value = {
    pelatihan: '',
    bulan: new Date().getMonth() + 1,
    tahun: new Date().getFullYear(),

    jumlah_peserta_awal: 0,
    jumlah_peserta_akhir: 0,

    jumlah_belum_ada_p3mi: 0,
    jumlah_siap_penempatan: 0,
    jumlah_proses_penempatan: 0,
    jumlah_penempatan: 0,

    pindah_ke_siap_penempatan: 0,
    pindah_ke_proses_penempatan: 0,
    pindah_ke_penempatan: 0,

    negara_penempatan: '',
    status_pelatihan: 'Sedang Pelatihan',
  }

  await ambilDataProgress()
  tampilkanFormProgress.value = true
}

// Menyimpan Progress Terkini
const simpanProgress = async () => {
  errorFormProgress.value = ''
  successMessage.value = ''

  if (!formProgress.value.pelatihan) {
    errorFormProgress.value = 'Pelatihan wajib dipilih.'
    return
  }

  try {
    // Data kondisi Progress Terkini
    const payload = {
      pelatihan: Number(formProgress.value.pelatihan),
      jumlah_peserta_awal: Number(formProgress.value.jumlah_peserta_awal),
      jumlah_peserta_akhir: Number(formProgress.value.jumlah_peserta_akhir),

      jumlah_belum_ada_p3mi: Number(formProgress.value.jumlah_belum_ada_p3mi),
      jumlah_siap_penempatan: Number(formProgress.value.jumlah_siap_penempatan),
      jumlah_proses_penempatan: Number(formProgress.value.jumlah_proses_penempatan),
      jumlah_penempatan: Number(formProgress.value.jumlah_penempatan),

      negara_penempatan: formProgress.value.negara_penempatan,
      status_pelatihan: formProgress.value.status_pelatihan,
    }

    if (idProgressDiedit.value) {
      // Tambahkan data perpindahan untuk rekap bulanan
      payload.bulan = Number(formProgress.value.bulan)
      payload.tahun = Number(formProgress.value.tahun)

      payload.pindah_ke_siap_penempatan =
        Number(formProgress.value.pindah_ke_siap_penempatan)

      payload.pindah_ke_proses_penempatan =
        Number(formProgress.value.pindah_ke_proses_penempatan)

      payload.pindah_ke_penempatan =
        Number(formProgress.value.pindah_ke_penempatan)

      await api.patch(
        `admin/smk-go-global/progress/${idProgressDiedit.value}/`,
        payload
      )

      successMessage.value = 'Progress terkini berhasil diperbarui.'
    } else {
      // Membuat kondisi awal Progress Terkini
      await api.post(
        'admin/smk-go-global/progress/',
        payload
      )

      successMessage.value = 'Progress terkini berhasil ditambahkan.'
    }

    tampilkanFormProgress.value = false
    idProgressDiedit.value = null

    await ambilDataProgress()

    await ambilDataProgress()
    await ambilDataRekapProgress()

  } catch (error) {
    console.error('Gagal menyimpan progress:', error)

    const dataError = error.response?.data

    errorFormProgress.value = dataError
      ? JSON.stringify(dataError)
      : 'Terjadi kesalahan saat menyimpan data.'
  }
}

// Membuka Form Edit Progress Terkini

const editProgress = (item) => {
  errorFormProgress.value = ''
  idProgressDiedit.value = item.id

  const pelatihanDipilih = daftarPelatihan.value.find(
    pelatihan => Number(pelatihan.id) === Number(item.pelatihan)
  )

  formProgress.value = {
    pelatihan: item.pelatihan,

    bulan: new Date().getMonth() + 1,
    tahun: item.tahun_program || new Date().getFullYear(),

    jumlah_peserta_awal: item.jumlah_peserta_awal,
    jumlah_peserta_akhir: item.jumlah_peserta_akhir,

    jumlah_belum_ada_p3mi: item.jumlah_belum_ada_p3mi,
    jumlah_siap_penempatan: item.jumlah_siap_penempatan,
    jumlah_proses_penempatan: item.jumlah_proses_penempatan,
    jumlah_penempatan: item.jumlah_penempatan,

    pindah_ke_siap_penempatan: 0,
    pindah_ke_proses_penempatan: 0,
    pindah_ke_penempatan: 0,

    negara_penempatan: pelatihanDipilih?.negara_tujuan || '',
    status_pelatihan: item.status_pelatihan,
  }

  tampilkanFormProgress.value = true
}


// Menghapus data Progress Terkini
const hapusProgress = async (item) => {
  const konfirmasi = window.confirm(
    `Apakah Anda yakin ingin menghapus progress pelatihan "${item.nama_pelatihan}"?`
  )

  if (!konfirmasi) return

  errorMessage.value = ''
  successMessage.value = ''

  try {
    await api.delete(
      `admin/smk-go-global/progress/${item.id}/`
    )

    successMessage.value = 'Progress terkini berhasil dihapus.'

    await ambilDataProgress()

  } catch (error) {
    console.error('Gagal menghapus progress:', error)

    if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk menghapus progress.'
    } else {
      errorMessage.value =
        error.response?.data?.detail ||
        'Gagal menghapus progress terkini.'
    }
  }
}

const ambilDataProgress = async () => {
  try {
    const response = await api.get('admin/smk-go-global/progress/')

    daftarProgress.value = Array.isArray(response.data)
      ? response.data
      : response.data.results || []

  } catch (error) {
    console.error('Gagal mengambil data progress:', error)
  }
}

// Mengambil Rekap Progress Bulanan
const ambilDataRekapProgress = async () => {
  try {
    const response = await api.get(
      'admin/smk-go-global/rekap-progress/'
    )

    daftarRekapProgress.value = Array.isArray(response.data)
      ? response.data
      : response.data.results || []

  } catch (error) {
    console.error('Gagal mengambil rekap progress:', error)
  }
}

const ambilProgressSebelumnya = () => {
  const { pelatihan, bulan, tahun } = formProgress.value

  if (!pelatihan || !bulan || !tahun) return

  const bulanDipilih = Number(bulan)
  const tahunDipilih = Number(tahun)

  const dataSebelumnya = daftarProgress.value
    .filter(item => {
      if (Number(item.pelatihan) !== Number(pelatihan)) return false

      const tahunItem = Number(item.tahun)
      const bulanItem = Number(item.bulan)

      return (
        tahunItem < tahunDipilih ||
        (tahunItem === tahunDipilih && bulanItem < bulanDipilih)
      )
    })
    .sort((a, b) => {
      return (
        Number(b.tahun) - Number(a.tahun) ||
        Number(b.bulan) - Number(a.bulan)
      )
    })

  const progressTerakhir = dataSebelumnya[0]

  if (progressTerakhir) {
    formProgress.value.saldo_awal_belum_ada_p3mi =
      progressTerakhir.saldo_akhir_belum_ada_p3mi

    formProgress.value.saldo_awal_siap_penempatan =
      progressTerakhir.saldo_akhir_siap_penempatan

    formProgress.value.saldo_awal_proses_penempatan =
      progressTerakhir.saldo_akhir_proses_penempatan

    formProgress.value.saldo_awal_penempatan =
      progressTerakhir.saldo_akhir_penempatan
  }
}



// Membuka formulir edit Peserta
const editPeserta = (peserta) => {
  errorFormPeserta.value = ''
  idPesertaDiedit.value = peserta.id

  formPeserta.value = {
    pelatihan: peserta.pelatihan,
    nama_lengkap: peserta.nama_lengkap || '',
    asal_kota: peserta.asal_kota || '',
    provinsi: peserta.provinsi || '',
    negara_tujuan: peserta.negara_tujuan || '',
    status_peserta: peserta.status_peserta || 'Selesai Pelatihan',
    skema_penempatan: peserta.skema_penempatan || '',
  }

  tampilkanFormPeserta.value = true
}

// Menyimpan atau memperbarui data Peserta
const simpanPeserta = async () => {
  menyimpanPeserta.value = true
  errorFormPeserta.value = ''
  successMessage.value = ''

  try {
    const payload = {
      pelatihan: formPeserta.value.pelatihan,
      nama_lengkap: formPeserta.value.nama_lengkap,
      asal_kota: formPeserta.value.asal_kota,
      provinsi: formPeserta.value.provinsi,
      negara_tujuan: formPeserta.value.negara_tujuan,
      status_peserta: formPeserta.value.status_peserta,
      skema_penempatan: formPeserta.value.skema_penempatan,
    }

    if (idPesertaDiedit.value) {
      await api.patch(
        `admin/smk-go-global/peserta/${idPesertaDiedit.value}/`,
        payload
      )
      successMessage.value = 'Data Peserta berhasil diperbarui.'
    } else {
      await api.post('admin/smk-go-global/peserta/', payload)
      successMessage.value = 'Data Peserta berhasil ditambahkan.'
    }

    tampilkanFormPeserta.value = false
    idPesertaDiedit.value = null
    await ambilDataPeserta()

  } catch (error) {
    console.error('Gagal menyimpan data Peserta:', error)

    const dataError = error.response?.data

    if (dataError && typeof dataError === 'object') {
      errorFormPeserta.value = Object.entries(dataError)
        .map(([field, pesan]) => {
          const detail = Array.isArray(pesan) ? pesan.join(', ') : pesan
          return `${field}: ${detail}`
        })
        .join('\n')
    } else {
      errorFormPeserta.value = 'Gagal menyimpan data Peserta.'
    }

  } finally {
    menyimpanPeserta.value = false
  }
}

// Menghapus data Peserta
const hapusPeserta = async (peserta) => {
  const konfirmasi = window.confirm(
    `Apakah Anda yakin ingin menghapus peserta "${peserta.nama_lengkap}"?`
  )

  if (!konfirmasi) return

  errorMessage.value = ''
  successMessage.value = ''

  try {
    await api.delete(`admin/smk-go-global/peserta/${peserta.id}/`)
    successMessage.value = 'Data Peserta berhasil dihapus.'
    await ambilDataPeserta()
  } catch (error) {
    console.error('Gagal menghapus data Peserta:', error)

    if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk menghapus Peserta.'
    } else {
      errorMessage.value = 'Gagal menghapus data Peserta.'
    }
  }
}

// Membuka formulir tambah Pelatihan
const bukaFormPelatihan = () => {
  errorFormPelatihan.value = ''
  idPelatihanDiedit.value = null

  formPelatihan.value = {
    program: '',
    nama_pelatihan: '',
    nama_lembaga_penyelenggara: '',
    negara_tujuan: '',
    deskripsi: '',
    status: true,
  }

  tampilkanFormPelatihan.value = true
}

// Membuka formulir edit Pelatihan
const editPelatihan = (pelatihan) => {
  errorFormPelatihan.value = ''
  idPelatihanDiedit.value = pelatihan.id

  formPelatihan.value = {
    program: pelatihan.program,
    nama_pelatihan: pelatihan.nama_pelatihan,
    nama_lembaga_penyelenggara:
      pelatihan.nama_lembaga_penyelenggara || '',
    negara_tujuan: pelatihan.negara_tujuan || '',
    deskripsi: pelatihan.deskripsi || '',
    status: pelatihan.status,
  }

  tampilkanFormPelatihan.value = true
}

// Menyimpan atau memperbarui data Pelatihan
const simpanPelatihan = async () => {
  menyimpanPelatihan.value = true
  errorFormPelatihan.value = ''
  successMessage.value = ''

  try {
    const payload = {
      program: formPelatihan.value.program,
      nama_pelatihan: formPelatihan.value.nama_pelatihan,
      nama_lembaga_penyelenggara: formPelatihan.value.nama_lembaga_penyelenggara,
      negara_tujuan: formPelatihan.value.negara_tujuan,
      deskripsi: formPelatihan.value.deskripsi,
      status: formPelatihan.value.status,
    }

    if (idPelatihanDiedit.value) {
      await api.patch(
        `admin/smk-go-global/pelatihan/${idPelatihanDiedit.value}/`,
        payload
      )

      successMessage.value = 'Pelatihan berhasil diperbarui.'
    } else {
      await api.post(
        'admin/smk-go-global/pelatihan/',
        payload
      )

      successMessage.value = 'Pelatihan berhasil ditambahkan.'
    }

    tampilkanFormPelatihan.value = false
    idPelatihanDiedit.value = null

    await ambilDataPelatihan()

  } catch (error) {
    console.error('Gagal menyimpan Pelatihan:', error)

    const dataError = error.response?.data

    if (dataError && typeof dataError === 'object') {
      errorFormPelatihan.value = Object.entries(dataError)
        .map(([field, pesan]) => {
          const detail = Array.isArray(pesan)
            ? pesan.join(', ')
            : pesan

          return `${field}: ${detail}`
        })
        .join('\n')
    } else {
      errorFormPelatihan.value = 'Gagal menyimpan data Pelatihan.'
    }

  } finally {
    menyimpanPelatihan.value = false
  }
}

// Menghapus data Pelatihan
const hapusPelatihan = async (pelatihan) => {
  const konfirmasi = window.confirm(
    `Apakah Anda yakin ingin menghapus Pelatihan "${pelatihan.nama_pelatihan}"?`
  )

  if (!konfirmasi) return

  errorMessage.value = ''
  successMessage.value = ''

  try {
    await api.delete(
      `admin/smk-go-global/pelatihan/${pelatihan.id}/`
    )

    successMessage.value = 'Pelatihan berhasil dihapus.'

    await ambilDataPelatihan()

  } catch (error) {
    console.error('Gagal menghapus Pelatihan:', error)

    if (error.response?.status === 403) {
      errorMessage.value = 'Anda tidak memiliki hak akses untuk menghapus Pelatihan.'
    } else {
      errorMessage.value = 'Gagal menghapus Pelatihan.'
    }
  }
}

// Mengambil tahun Program berdasarkan pelatihan yang dipilih
const ambilTahunProgram = (idPelatihan) => {
  const pelatihan = daftarPelatihan.value.find(
    item => Number(item.id) === Number(idPelatihan)
  )

  return pelatihan?.tahun_program || new Date().getFullYear()
}

onMounted(() => {
  ambilDataProgram()
  ambilDataPelatihan()
  ambilDataPeserta()
  ambilDataProgress()
  ambilDataRekapProgress()
})
</script>

<template>
  <main class="smk-container">

    <nav class="breadcrumb">
      <RouterLink to="/dashboard"> Dashboard </RouterLink>
      <span>›</span>
      <span class="breadcrumb-current">SMK Go Global</span>
    </nav>

    <header class="page-header">
      <div class="page-title">
        <div class="page-heading-icon">
          <GraduationCap :size="25"/>
        </div>
      <div>
        <h1>Manajemen SMK Go Global</h1>
        <p>
          Kelola Program, Pelatihan dan Peserta
          SMK Go Global BP3MI Sulawesi Tenggara
        </p>
      </div>
      </div>
    </header>

    <!-- Ringkasan Data SMK Go Global -->
<section class="smk-summary">
  <div class="summary-card">
    <div class="summary-icon icon-pelatihan">
      <BookOpen :size="23" />
    </div>

    <div class="summary-info">
      <p>Jumlah Pelatihan</p>
      <h3>{{ daftarPelatihan.length }}</h3>
      <span>Total pelatihan terdaftar</span>
    </div>
  </div>

  <div class="summary-card">
    <div class="summary-icon icon-peserta">
      <Users :size="23" />
    </div>

    <div class="summary-info">
      <p>Jumlah Peserta</p>
      <h3>{{ daftarPeserta.length }}</h3>
      <span>Total peserta terdaftar</span>
    </div>
  </div>
</section>


    <nav class="smk-tabs">
      <button
        v-for="menu in daftarMenu"
        :key="menu"
        type="button"
        :class="{ active: halamanAktif === menu }"
        @click="halamanAktif = menu"
      >
        {{ menu }}
      </button>
    </nav>

    <section class="smk-content">

  <template v-if="halamanAktif === 'Program'">

    <div class="section-header">
      <div>
        <h2>Data Program</h2>
        <p>Kelola program SMK Go Global.</p>
      </div>

      <button
        type="button"
        @click="bukaFormProgram"
      >
        + Tambah Program
      </button>
    </div>

    <div v-if="successMessage" class="success-message">
      {{ successMessage }}
    </div>

    <div v-if="errorMessage" class="error-message">
      {{ errorMessage }}
    </div>

    <div v-if="loading" class="loading">
      Memuat data Program...
    </div>

    <div
      v-if="tampilkanFormProgram"
      class="form-container"
    >
      <h3>Tambah Program</h3>

      <div class="form-group">
        <label>Nama Program</label>
        <input
          type="text"
          v-model="formProgram.nama_program"
          placeholder="Masukkan nama program"
        />
      </div>

      <div class="form-group">
        <label>Tahun</label>
        <input
          type="number"
          v-model.number="formProgram.tahun"
          min="2000"
          placeholder="Masukkan tahun"
        />
      </div>

      <div class="form-group">
        <label>Deskripsi</label>
        <textarea
          v-model="formProgram.deskripsi"
          rows="4"
          placeholder="Masukkan deskripsi program"
        ></textarea>
      </div>

<div class="form-group status-form-group">
  <label>Status Program</label>

  <div class="status-toggle-wrapper">
    <label class="toggle-switch">
      <input
        type="checkbox"
        v-model="formProgram.status"
      />
      <span class="toggle-slider"></span>
    </label>

    <span class="toggle-label">
      {{ formProgram.status ? 'Aktif' : 'Tidak Aktif' }}
    </span>
  </div>
</div>

      <div v-if="errorFormProgram" class="error-message">
        {{ errorFormProgram }}
      </div>

      <div class="form-actions">
        <button
          type="button"
          @click="simpanProgram"
          :disabled="menyimpanProgram"
        >
          {{ menyimpanProgram ? 'Menyimpan...' : 'Simpan' }}
        </button>

        <button
          type="button"
          @click="tampilkanFormProgram = false"
          :disabled="menyimpanProgram"
        >
          Batal
        </button>
      </div>
    </div>
    <div v-if="!loading" class="program-list">

  <div v-if="daftarProgram.length === 0" class="empty-data">
    Belum ada data Program.
  </div>

  <table v-else class="data-table">
    <thead>
      <tr>
        <th>No.</th>
        <th>Nama Program</th>
        <th>Tahun</th>
        <th>Deskripsi</th>
        <th>Status</th>
        <th>Aksi</th>
      </tr>
    </thead>

    <tbody>
      <tr
        v-for="(program, index) in daftarProgram"
        :key="program.id"
      >
        <td>{{ index + 1 }}</td>
        <td>{{ program.nama_program }}</td>
        <td>{{ program.tahun }}</td>
        <td>{{ program.deskripsi || '-' }}</td>
        <td>
        <span
          class="status-badge"
          :class="program.status ? 'status-active' : 'status-inactive'"
        >
        {{ program.status ? 'Aktif' : 'Tidak Aktif' }}
        </span>
        </td>
        <td>
          <div class="action-buttons">
  <button
    type="button"
    class="btn-edit"
    @click="editProgram(program)"
  >
    Edit
  </button>

  <button
    type="button"
    class="btn-delete"
    @click="hapusProgram(program)"
  >
    Hapus
  </button>
</div>
        </td>
      </tr>
    </tbody>
  </table>

</div>

  </template>

  <!-- TAB PELATIHAN -->
<template v-else-if="halamanAktif === 'Pelatihan'">

  <div class="section-header">
    <div>
      <h2>Data Pelatihan</h2>
      <p>Kelola pelatihan SMK Go Global.</p>
    </div>

    <button
      type="button"
      @click="bukaFormPelatihan"
    >
      + Tambah Pelatihan
    </button>
  </div>

  <div v-if="successMessage" class="success-message">
    {{ successMessage }}
  </div>

  <div v-if="errorMessage" class="error-message">
    {{ errorMessage }}
  </div>

  <div v-if="loading" class="loading">
    Memuat data Pelatihan...
  </div>

  <!-- Form Pelatihan -->
  <div
    v-if="tampilkanFormPelatihan"
    class="form-container"
  >
    <h3>
      {{ idPelatihanDiedit ? 'Edit Pelatihan' : 'Tambah Pelatihan' }}
    </h3>

    <div class="form-group">
      <label>Program</label>
      <select v-model.number="formPelatihan.program">
        <option value="" disabled>
          Pilih Program
        </option>

        <option
          v-for="program in daftarProgram"
          :key="program.id"
          :value="program.id"
        >
          {{ program.nama_program }} - {{ program.tahun }}
        </option>
      </select>
    </div>

    <div class="form-group">
      <label>Nama Pelatihan</label>
      <input
        type="text"
        v-model="formPelatihan.nama_pelatihan"
        placeholder="Masukkan nama pelatihan"
      />
    </div>

    <div class="form-group">
      <label>Nama Lembaga Penyelenggara</label>
      <input 
      type="text"
      v-model="formPelatihan.nama_lembaga_penyelenggara"
      placeholder="Masukkan nama lembaga penyelenggara">
    </div>

    <div class="form-group">
      <label>Negara Tujuan</label>
      <input
        type="text"
        v-model="formPelatihan.negara_tujuan"
        placeholder="Masukkan negara tujuan"
      />
    </div>

    <div class="form-group">
      <label>Deskripsi</label>
      <textarea
        v-model="formPelatihan.deskripsi"
        rows="4"
        placeholder="Masukkan deskripsi pelatihan"
      ></textarea>
    </div>

    <div class="form-group">
      <label>
        <input
          type="checkbox"
          v-model="formPelatihan.status"
        />
        Pelatihan Aktif
      </label>
    </div>

    <div v-if="errorFormPelatihan" class="error-message">
      {{ errorFormPelatihan }}
    </div>

    <div class="form-actions">
      <button
        type="button"
        @click="simpanPelatihan"
        :disabled="menyimpanPelatihan"
      >
        {{ menyimpanPelatihan ? 'Menyimpan...' : 'Simpan' }}
      </button>

      <button
        type="button"
        @click="tampilkanFormPelatihan = false"
        :disabled="menyimpanPelatihan"
      >
        Batal
      </button>
    </div>
  </div>

  <!-- Daftar Pelatihan -->
  <div v-if="!loading" class="program-list">

    <div
      v-if="daftarPelatihan.length === 0"
      class="empty-data"
    >
      Belum ada data Pelatihan.
    </div>

    <table v-else class="data-table">
      <thead>
        <tr>
          <th>No.</th>
          <th>Nama Pelatihan</th>
          <th>Program</th>
          <th>Lembaga Penyelenggara</th>
          <th>Negara Tujuan</th>
          <th>Deskripsi</th>
          <th>Status</th>
          <th>Aksi</th>
        </tr>
      </thead>

      <tbody>
        <tr
          v-for="(pelatihan, index) in daftarPelatihan"
          :key="pelatihan.id"
        >
          <td>{{ index + 1 }}</td>
          <td>{{ pelatihan.nama_pelatihan }}</td>
          <td>{{ pelatihan.nama_program }}</td>
          <td>{{ pelatihan.nama_lembaga_penyelenggara || '-' }}</td>
          <td>{{ pelatihan.negara_tujuan || '-' }}</td>
          <td>{{ pelatihan.deskripsi || '-' }}</td>
          <td>
  <span
    class="status-badge"
    :class="pelatihan.status ? 'status-active' : 'status-inactive'"
  >
    {{ pelatihan.status ? 'Aktif' : 'Tidak Aktif' }}
  </span>
</td>
          <td>
<div class="action-buttons">
  <button
    type="button"
    class="btn-edit"
    @click="editPelatihan(pelatihan)"
  >
    Edit
  </button>

  <button
    type="button"
    class="btn-delete"
    @click="hapusPelatihan(pelatihan)"
  >
    Hapus
  </button>
</div>
          </td>
        </tr>
      </tbody>
    </table>

  </div>

</template>

<template v-else-if="halamanAktif === 'Peserta'">
  <div class="section-header">
    <div>
      <h2>Data Peserta</h2>
      <p>Kelola data peserta pelatihan SMK Go Global.</p>
      
    </div>
    <div class="header-actions">
  <button
    type="button"
    class="btn-filter"
    @click="tampilkanFilterPeserta = true"
    title="Filter Data Peserta"
  >
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width="18"
      height="18"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      stroke-width="2"
      stroke-linecap="round"
      stroke-linejoin="round"
    >
      <path d="M4 4h16l-6.5 7.5v6l-3 2v-8L4 4z" />
    </svg>
    Filter
  </button>

  <button type="button" @click="bukaFormPeserta">
    + Tambah Peserta
  </button>
</div>
  </div>

  <div v-if="successMessage" class="success-message">
    {{ successMessage }}
  </div>

  <div v-if="errorMessage" class="error-message">
    {{ errorMessage }}
  </div>

  <div v-if="loading" class="loading">
    Memuat data Peserta...
  </div>

<!-- Form Tambah dan Edit Peserta -->
<div v-if="tampilkanFormPeserta" class="form-container">
  <h3>{{ idPesertaDiedit ? 'Edit Peserta' : 'Tambah Peserta' }}</h3>

  <div class="form-group form-group-wide">
    <label>Program dan Pelatihan</label>

    <select v-model.number="formPeserta.pelatihan">
      <option value="" disabled>Pilih Pelatihan yang diikuti</option>

      <optgroup
        v-for="program in daftarProgram"
        :key="program.id"
        :label="`${program.nama_program} (${program.tahun})`"
      >
        <option 
          v-for="pelatihan in daftarPelatihan.filter(
            item => Number(item.program) === Number(program.id)
          )"
          :key="pelatihan.id"
          :value="pelatihan.id">
          {{ pelatihan.nama_pelatihan }} - {{ pelatihan.negara_tujuan  || 'Negara belum ditentukan'}}
      </option>
      </optgroup>
    </select>

    <small class="form-hint">
      Pilih Pelatihan berdasarkan program yang diikuti peserta
    </small>
  </div>

  <div class="form-group">
    <label>Nama Peserta</label>
    <input
      type="text"
      v-model="formPeserta.nama_lengkap"
      placeholder="Masukkan nama lengkap peserta"
    />
  </div>

  <div class="form-group">
    <label>Asal Kota</label>
    <input
      type="text"
      v-model="formPeserta.asal_kota"
      placeholder="Masukkan asal kota"
    />
  </div>

  <div class="form-group">
    <label>Provinsi</label>
    <input
      type="text"
      v-model="formPeserta.provinsi"
      placeholder="Masukkan provinsi"
    />
  </div>

  <div class="form-group">
    <label>Negara Penempatan</label>
    <input
      type="text"
      v-model="formPeserta.negara_tujuan"
      placeholder="Masukkan negara penempatan"
      readonly
    />
  </div>

  <div class="form-group">
    <label>Skema Penempatan</label>
    <input
      type="text"
      v-model="formPeserta.skema_penempatan"
      placeholder="Masukkan skema penempatan"
    />
  </div>

  <div class="form-group">
    <label>Status Peserta</label>
    <select v-model="formPeserta.status_peserta">
      <option value="Selesai Pelatihan">Selesai Pelatihan</option>
      <option value="Mengundurkan Diri">Mengundurkan Diri</option>
    </select>
  </div>

  <div v-if="errorFormPeserta" class="error-message">
    {{ errorFormPeserta }}
  </div>

  <div class="form-actions">
    <button
      type="button"
      @click="simpanPeserta"
      :disabled="menyimpanPeserta"
    >
      {{ menyimpanPeserta ? 'Menyimpan...' : 'Simpan' }}
    </button>

    <button
      type="button"
      @click="tampilkanFormPeserta = false"
      :disabled="menyimpanPeserta"
    >
      Batal
    </button>
  </div>
</div>

<!-- Pop-up Filter Data Peserta -->
<div
  v-if="tampilkanFilterPeserta"
  class="filter-overlay"
  @click.self="tampilkanFilterPeserta = false"
>
  <div class="filter-modal">
    <div class="filter-modal-header">
      <div>
        <h3>Filter Data Peserta</h3>
        <p>Pilih kriteria untuk menyaring data peserta.</p>
      </div>

      <button
        type="button"
        class="btn-close-filter"
        @click="tampilkanFilterPeserta = false"
      >
        &times;
      </button>
    </div>

    <div class="filter-container">
      <div class="form-group">
        <label>Cari Nama Peserta</label>
        <input
          type="text"
          v-model="filterPeserta.pencarian"
          placeholder="Masukkan nama peserta..."
        />
      </div>

      <div class="form-group">
        <label>Program</label>
        <select v-model="filterPeserta.program">
          <option value="">Semua Program</option>
          <option
            v-for="program in daftarProgram"
            :key="program.id"
            :value="String(program.id)"
          >
            {{ program.nama_program }}
          </option>
        </select>
      </div>

      <div class="form-group">
        <label>Pelatihan</label>
        <select v-model="filterPeserta.pelatihan">
          <option value="">Semua Pelatihan</option>
          <option
            v-for="pelatihan in pilihanPelatihanPeserta"
            :key="pelatihan.id"
            :value="String(pelatihan.id)"
          >
            {{ pelatihan.nama_pelatihan }}
          </option>
        </select>
      </div>

      <div class="form-group">
        <label>Provinsi</label>
        <select v-model="filterPeserta.provinsi">
          <option value="">Semua Provinsi</option>
          <option
            v-for="provinsi in pilihanProvinsi"
            :key="provinsi"
            :value="provinsi"
          >
            {{ provinsi }}
          </option>
        </select>
      </div>

      <div class="form-group">
        <label>Negara Penempatan</label>
        <select v-model="filterPeserta.negara">
          <option value="">Semua Negara</option>
          <option
            v-for="negara in pilihanNegaraPeserta"
            :key="negara"
            :value="negara"
          >
            {{ negara }}
          </option>
        </select>
      </div>

      <div class="form-group">
        <label>Status Peserta</label>
        <select v-model="filterPeserta.status">
          <option value="">Semua Status</option>
          <option value="Selesai Pelatihan">Selesai Pelatihan</option>
          <option value="Mengundurkan Diri">Mengundurkan Diri</option>
        </select>
      </div>
    </div>

    <div class="filter-modal-actions">
  <button
    type="button"
    class="btn-reset-filter"
    @click="resetFilterPeserta"
  >
    Reset Filter
  </button>

  <button
    type="button"
    @click="tampilkanFilterPeserta = false"
  >
    Terapkan
  </button>
</div>
  </div>
</div>

  <div v-if="!loading" class="program-list">
    <div v-if="daftarPeserta.length === 0" class="empty-data">
      Belum ada data Peserta.
    </div>

    <div
  v-else-if="pesertaTersaring.length === 0"
  class="empty-data"
>
  Tidak ada peserta yang sesuai dengan filter.
</div>

  <table v-else class="data-table peserta-table">
  <thead>
    <tr>
      <th>No.</th>
      <th>Nama Peserta</th>
      <th>Nama Program</th>
      <th>Pelatihan</th>
      <th>Asal Kota</th>
      <th>Provinsi</th>
      <th>Negara Penempatan</th>
      <th>Status</th>
      <th>Skema Penempatan</th>
      <th>Aksi</th>
    </tr>
  </thead>

  <tbody>
    <tr
      v-for="(peserta, index) in pesertaTersaring"
      :key="peserta.id"
    >
      <td>{{ index + 1 }}</td>
      <td>{{ peserta.nama_lengkap }}</td>
      <td>{{ 
        daftarProgram.find(program => Number(program.id) === Number (daftarPelatihan.find(pelatihan => pelatihan.nama_pelatihan === peserta.nama_pelatihan)?.program))?.nama_program || '-'}}
      </td>
      <td>{{ peserta.nama_pelatihan }}</td>
      <td>{{ peserta.asal_kota || '-' }}</td>
      <td>{{ peserta.provinsi || '-' }}</td>
      <td>{{ peserta.negara_tujuan || '-' }}</td>

      <td>
        <span
          class="status-badge"
          :class="{
            'status-completed': peserta.status_peserta === 'Selesai Pelatihan',
            'status-withdrawn': peserta.status_peserta === 'Mengundurkan Diri'
          }"
        >
          {{ peserta.status_peserta }}
        </span>
      </td>

      <td>{{ peserta.skema_penempatan || '-' }}</td>

      <td>
        <div class="action-buttons">
          <button
            type="button"
            class="btn-edit"
            @click="editPeserta(peserta)"
          >
            Edit
          </button>

          <button
            type="button"
            class="btn-delete"
            @click="hapusPeserta(peserta)"
          >
            Hapus
          </button>
        </div>
      </td>
    </tr>
  </tbody>
</table>
  </div>
</template>

<template v-else-if="halamanAktif === 'Tahapan'">
  <div class="section-header">
    <div>
      <h2>Data Tahapan</h2>
      <p>Kelola tahapan perkembangan peserta SMK Go Global.</p>
    </div>
    <button type="button" @click="bukaFormTahapan">
      + Tambah Tahapan
    </button>
  </div>

  <div v-if="successMessage" class="success-message">
    {{ successMessage }}
  </div>

  <div v-if="errorMessage" class="error-message">
    {{ errorMessage }}
  </div>

  <div v-if="loading" class="loading">
    Memuat data Tahapan...
  </div>

  <!-- Form Tambah dan Edit Tahapan -->
<div v-if="tampilkanFormTahapan" class="form-container">
  <h3>{{ idTahapanDiedit ? 'Edit Tahapan' : 'Tambah Tahapan' }}</h3>
  <div class="form-group">
  <label>Pelatihan</label>
  <select v-model="formTahapan.pelatihan">
    <option value="">Pilih Pelatihan</option>

    <option
      v-for="pelatihan in daftarPelatihan"
      :key="pelatihan.id"
      :value="pelatihan.id"
    >
      {{ pelatihan.nama_pelatihan }}
    </option>
  </select>
</div>

  <div class="form-group">
    <label>Nama Tahapan</label>
    <input
      type="text"
      v-model="formTahapan.nama_tahapan"
      placeholder="Contoh: Pemeriksaan MCU"
    />
  </div>

  <div class="form-group">
    <label>Deskripsi</label>
    <textarea
      v-model="formTahapan.deskripsi"
      rows="4"
      placeholder="Masukkan deskripsi tahapan"
    ></textarea>
  </div>

  <div class="form-group">
    <label>Urutan Tahapan</label>
    <input
      type="number"
      min="1"
      v-model.number="formTahapan.urutan"
    />
  </div>

  <div class="form-group">
    <label>
      <input type="checkbox" v-model="formTahapan.status" />
      Tahapan Aktif
    </label>
  </div>

  <div v-if="errorFormTahapan" class="error-message">
    {{ errorFormTahapan }}
  </div>

  <div class="form-actions">
    <button
      type="button"
      @click="simpanTahapan"
      :disabled="menyimpanTahapan"
    >
      {{ menyimpanTahapan ? 'Menyimpan...' : 'Simpan' }}
    </button>

    <button
      type="button"
      @click="tampilkanFormTahapan = false"
      :disabled="menyimpanTahapan"
    >
      Batal
    </button>
  </div>
</div>

<div v-if="!loading" class="program-list">
  <div v-if="daftarPelatihan.length === 0" class="empty-data">
    Belum ada data Pelatihan.
  </div>

  <div
    v-for="pelatihan in daftarPelatihan"
    :key="pelatihan.id"
    class="pelatihan-tahapan-card"
  >
    <div
      class="pelatihan-tahapan-header"
      @click="bukaDetailTahapan(pelatihan)"
    >
      <div>
        <h3>{{ pelatihan.nama_pelatihan }}</h3>
        <p>
          {{
            daftarTahapan.filter(
              tahapan => tahapan.pelatihan === pelatihan.id
            ).length
          }}
          Tahapan
        </p>
      </div>

      <span>
        {{
          pelatihanTahapanAktif === pelatihan.id
            ? 'Tutup Detail ▲'
            : 'Detail Tahapan ▼'
        }}
      </span>
    </div>
    <div
  v-if="pelatihanTahapanAktif === pelatihan.id"
  class="detail-tahapan-content"
>
  <div class="detail-tahapan-header">
    <h4>Daftar Tahapan</h4>
    <button
  type="button"
  @click.stop="bukaFormTahapan(pelatihan.id)"
>
  + Tambah Tahapan
</button>
  </div>

  <div
    v-if="daftarTahapan.filter(
      tahapan => tahapan.pelatihan === pelatihan.id
    ).length === 0"
    class="empty-data"
  >
    Belum ada tahapan untuk pelatihan ini.
  </div>

  <table
    v-else
    class="data-table"
  >
    <thead>
      <tr>
        <th>No.</th>
        <th>Nama Tahapan</th>
        <th>Deskripsi</th>
        <th>Urutan</th>
        <th>Status</th>
        <th>Aksi</th>
      </tr>
    </thead>

    <tbody>
      <tr
        v-for="(tahapan, index) in daftarTahapan.filter(
          item => item.pelatihan === pelatihan.id
        )"
        :key="tahapan.id"
      >
        <td>{{ index + 1 }}</td>
        <td>{{ tahapan.nama_tahapan }}</td>
        <td>{{ tahapan.deskripsi || '-' }}</td>
        <td>{{ tahapan.urutan }}</td>
        <td>
          <span
            class="status-badge"
            :class="tahapan.status ? 'status-active' : 'status-inactive'"
          >
            {{ tahapan.status ? 'Aktif' : 'Tidak Aktif' }}
          </span>
        </td>
        <td>
          <div class="action-buttons">
            <button
              type="button"
              class="btn-edit"
              @click="editTahapan(tahapan)"
            >
              Edit
            </button>

            <button
              type="button"
              class="btn-delete"
              @click="hapusTahapan(tahapan)"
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

<!-- Halaman Riwayat Perkembangan -->
<template v-else-if="halamanAktif === 'Riwayat Perkembangan'">
  <div class="section-header">
  <div>
    <h2>Data Riwayat Perkembangan</h2>
    <p>Kelola perkembangan setiap peserta SMK Go Global.</p>
  </div>

  <button
    type="button"
    @click="bukaFormRiwayat"
  >
    + Tambah Riwayat Perkembangan
  </button>
</div>

  <div v-if="successMessage" class="success-message">
  {{ successMessage }}
</div>

<div v-if="errorMessage" class="error-message">
  {{ errorMessage }}
</div>

<div v-if="loading" class="loading">
  Memuat data riwayat perkembangan...
</div>

<div v-else-if="daftarRiwayatTerbaru.length === 0" class="empty-data">
  Belum ada data riwayat perkembangan.
</div>

<div v-else class="program-list">
  <table class="data-table">
    <thead>
      <tr>
        <th>Nama Peserta</th>
        <th>Pelatihan</th>
        <th>Tahapan Terakhir</th>
        <th>Status Terakhir</th>
        <th>Aksi</th>
      </tr>
    </thead>

<tbody>
  <tr
    v-for="(riwayat, index) in daftarRiwayatTerbaru"
    :key="riwayat.peserta"
  >
    <td>{{ index + 1 }}</td>

    <td>{{ riwayat.nama_peserta }}</td>

    <td>{{ riwayat.nama_pelatihan }}</td>

    <td>{{ riwayat.nama_tahapan }}</td>

    <td>
      <span
        class="status-badge"
        :class="{
          'status-process': riwayat.status === 'Dalam Proses',
          'status-completed': riwayat.status === 'Selesai',
          'status-withdrawn': riwayat.status === 'Tidak Dilanjutkan'
        }"
      >
        {{ riwayat.status }}
      </span>
    </td>
<td>
  <button
    type="button"
    class="btn-edit"
    @click="bukaDetailRiwayat(riwayat)"
  >
    Detail Riwayat
  </button>
</td>
  </tr>
</tbody>
  </table>
</div>

<!-- Detail Riwayat Peserta -->
<div
  v-if="pesertaRiwayatAktif"
  class="detail-tahapan-content"
>
  <div class="detail-tahapan-header">
    <div>
      <h4>Detail Riwayat Perkembangan</h4>
      <p>
        {{ pesertaRiwayatAktif.nama_peserta }}
      </p>
      <p>
        Pelatihan: {{ pesertaRiwayatAktif.nama_pelatihan }}
      </p>
    </div>

    <button
  type="button"
  @click="bukaFormRiwayat(pesertaRiwayatAktif.peserta)"
>
  + Tambah Perkembangan
</button>

    <button
      type="button"
      @click="tutupDetailRiwayat"
    >
      Tutup Detail
    </button>
  </div>

  <div v-if="riwayatPesertaAktif.length === 0" class="empty-data">
    Belum ada riwayat perkembangan.
  </div>

  <div v-else class="program-list">
    <table class="data-table">
      <thead>
        <tr>
          <th>No.</th>
          <th>Tahapan</th>
          <th>Status</th>
          <th>Tanggal Mulai</th>
          <th>Tanggal Selesai</th>
          <th>Keterangan</th>
        </tr>
      </thead>

      <tbody>
        <tr
          v-for="(riwayat, index) in riwayatPesertaAktif"
          :key="riwayat.id"
        >
          <td>{{ index + 1 }}</td>
          <td>{{ riwayat.nama_tahapan }}</td>
          <td>
            <span
              class="status-badge"
              :class="{
                'status-process': riwayat.status === 'Dalam Proses',
                'status-completed': riwayat.status === 'Selesai',
                'status-withdrawn': riwayat.status === 'Tidak Dilanjutkan'
              }"
            >
              {{ riwayat.status }}
            </span>
          </td>
          <td>{{ riwayat.tanggal_mulai || '-' }}</td>
          <td>{{ riwayat.tanggal_selesai || '-' }}</td>
          <td>{{ riwayat.keterangan || '-' }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</div>

<!-- Form Riwayat Perkembangan -->
<div v-if="tampilkanFormRiwayat" class="form-container">
  <h3>
    {{ idRiwayatDiedit ? 'Edit Riwayat Perkembangan' : 'Tambah Riwayat Perkembangan' }}
  </h3>

  <form @submit.prevent="simpanRiwayat">

    <div class="form-group">
      <label>Nama Peserta</label>
      <select v-model="formRiwayat.peserta" required>
        <option value="">Pilih Peserta</option>
        <option
          v-for="peserta in daftarPeserta"
          :key="peserta.id"
          :value="peserta.id"
        >
          {{ peserta.nama_lengkap }}
        </option>
      </select>
    </div>
    <div class="form-group">
  <label>Tahapan</label>
  <select
    v-model="formRiwayat.tahapan"
    required
    :disabled="!formRiwayat.peserta"
  >
    <option value="">Pilih Tahapan</option>

    <option
      v-for="tahapan in daftarTahapanRiwayat"
      :key="tahapan.id"
      :value="tahapan.id"
    >
      {{ tahapan.nama_tahapan }}
    </option>
  </select>

  <small v-if="!formRiwayat.peserta">
    Pilih peserta terlebih dahulu.
  </small>

  <small
    v-else-if="daftarTahapanRiwayat.length === 0"
  >
    Belum ada tahapan untuk pelatihan peserta ini.
  </small>
</div>

    <div class="form-group">
      <label>Status</label>
      <select v-model="formRiwayat.status" required>
        <option value="Dalam Proses">Dalam Proses</option>
        <option value="Selesai">Selesai</option>
        <option value="Tidak Dilanjutkan">Tidak Dilanjutkan</option>
      </select>
    </div>

    <div class="form-group">
      <label>Tanggal Mulai</label>
      <input
        type="date"
        v-model="formRiwayat.tanggal_mulai"
      />
    </div>

    <div class="form-group">
      <label>Tanggal Selesai</label>
      <input
        type="date"
        v-model="formRiwayat.tanggal_selesai"
      />
    </div>

    <div class="form-group">
      <label>Keterangan</label>
      <textarea
        v-model="formRiwayat.keterangan"
        rows="3"
      ></textarea>
    </div>

    <p v-if="errorFormRiwayat" class="error-message">
        {{ errorFormRiwayat }}
    </p>

    <div class="form-actions">
  <button
    type="submit"
    :disabled="menyimpanRiwayat"
  >
    {{ menyimpanRiwayat ? 'Menyimpan...' : 'Simpan' }}
  </button>

  <button
    type="button"
    @click="tutupFormRiwayat"
    :disabled="menyimpanRiwayat"
  >
    Batal
  </button>
</div>

  </form>
</div>
</template>



<template v-else-if="halamanAktif === 'Progress Bulanan'">
  <!-- Header -->
  <div class="section-header">
    <div>
      <h2>Progress Bulanan SMK Go Global</h2>
      <p>Kelola perkembangan jumlah peserta dan penempatan setiap pelatihan.</p>
    </div>

    <button type="button" @click="bukaFormProgress">
      + Tambah Progress
    </button>
  </div>

  <!-- Form Progress -->
  <div v-if="tampilkanFormProgress" class="form-container">
    <h3>
      {{ idProgressDiedit ? 'Edit Progress Bulanan' : 'Tambah Progress Bulanan' }}
    </h3>

    <!-- Program dan Pelatihan -->
    <div class="form-group form-group-wide">
      <label>Program dan Pelatihan</label>

      <select
        v-model.number="formProgress.pelatihan"
        :disabled="!!idProgressDiedit"
      >
        <option value="" disabled>Pilih Pelatihan</option>

        <optgroup
          v-for="program in daftarProgram"
          :key="program.id"
          :label="`${program.nama_program} (${program.tahun})`"
        >
          <option
            v-for="pelatihan in daftarPelatihan.filter(
              item => Number(item.program) === Number(program.id)
            )"
            :key="pelatihan.id"
            :value="pelatihan.id"
          >
            {{ pelatihan.nama_pelatihan }}
          </option>
        </optgroup>
      </select>

      <p v-if="formProgress.pelatihan" class="form-hint">
          Tahun Program:
      <strong>{{ ambilTahunProgram(formProgress.pelatihan) }}</strong>
      </p>

    </div>

    <!-- Periode Perpindahan -->
  <!-- Periode Perpindahan -->
<template v-if="idProgressDiedit">
  <h4 class="form-section-title">Periode Perpindahan Peserta</h4>

  <div class="form-group">
    <label>Bulan</label>
    <select v-model.number="formProgress.bulan">
      <option v-for="bulan in 12" :key="bulan" :value="bulan">
        {{ new Date(2000, bulan - 1).toLocaleString('id-ID', { month: 'long' }) }}
      </option>
    </select>
  </div>

  <div class="form-group">
    <label>Tahun</label>
    <input
      type="number"
      min="2000"
      v-model.number="formProgress.tahun"
    />
  </div>
</template>

    <!-- Kondisi Peserta Saat Ini -->
    <h4 class="form-section-title">Kondisi Peserta Saat Ini</h4>

    <div class="form-group">
      <label>Jumlah Peserta Awal</label>
      <input
        type="number"
        min="0"
        v-model.number="formProgress.jumlah_peserta_awal"
      />
    </div>

    <div class="form-group">
      <label>Jumlah Peserta Akhir</label>
      <input
        type="number"
        min="0"
        v-model.number="formProgress.jumlah_peserta_akhir"
      />
    </div>

    <div class="form-group">
      <label>Belum Ada P3MI</label>
      <input
        type="number"
        min="0"
        v-model.number="formProgress.jumlah_belum_ada_p3mi"
        :disabled="!!idProgressDiedit"
      />
    </div>

    <div class="form-group">
      <label>Siap Penempatan</label>
      <input
        type="number"
        min="0"
        v-model.number="formProgress.jumlah_siap_penempatan"
        :disabled="!!idProgressDiedit"
      />
    </div>

    <div class="form-group">
      <label>Proses Penempatan</label>
      <input
        type="number"
        min="0"
        v-model.number="formProgress.jumlah_proses_penempatan"
        :disabled="!!idProgressDiedit"
      />
    </div>

    <div class="form-group">
      <label>Sudah Ditempatkan</label>
      <input
        type="number"
        min="0"
        v-model.number="formProgress.jumlah_penempatan"
        :disabled="!!idProgressDiedit"
      />
    </div>

    <!-- Perpindahan Peserta -->
    <h4 class="form-section-title">Perpindahan Peserta pada Periode Ini</h4>

    <div class="form-group">
      <label>Masuk ke Siap Penempatan</label>
      <input
        type="number"
        min="0"
        v-model.number="formProgress.pindah_ke_siap_penempatan"
        :disabled="!idProgressDiedit"
      />
    </div>

    <div class="form-group">
      <label>Masuk ke Proses Penempatan</label>
      <input
        type="number"
        min="0"
        v-model.number="formProgress.pindah_ke_proses_penempatan"
        :disabled="!idProgressDiedit"
      />
    </div>

    <div class="form-group">
      <label>Sudah Ditempatkan</label>
      <input
        type="number"
        min="0"
        v-model.number="formProgress.pindah_ke_penempatan"
        :disabled="!idProgressDiedit"
      />
    </div>

    <!-- Informasi Penempatan -->
    <div class="form-group">
      <label>Negara Penempatan</label>
      <input
        type="text"
        v-model="formProgress.negara_penempatan"
        placeholder="Masukkan negara penempatan"
        readonly
      />
    </div>

    <div class="form-group">
      <label>Status Pelatihan</label>
      <select v-model="formProgress.status_pelatihan">
        <option value="Sedang Pelatihan">Sedang Pelatihan</option>
        <option value="Selesai Pelatihan">Selesai Pelatihan</option>
      </select>
    </div>

    <p class="form-hint">
      Jumlah tahapan menunjukkan kondisi peserta terkini.
      Perpindahan peserta hanya dicatat saat memperbarui progress,
      dan akan masuk ke rekap sesuai bulan dan tahun yang dipilih.
    </p>

    <!-- Pesan Error Form -->
    <div v-if="errorFormProgress" class="error-message">
      {{ errorFormProgress }}
    </div>

    <!-- Tombol Form -->
    <div class="form-actions">
      <button
        type="button"
        @click="tampilkanFormProgress = false"
      >
        Batal
      </button>

      <button
        type="button"
        @click="simpanProgress"
      >
        Simpan
      </button>
    </div>
  </div>

  <!-- Pesan Berhasil -->
  <div v-if="successMessage" class="success-message">
    {{ successMessage }}
  </div>

  <!-- Pesan Error -->
  <div v-if="errorMessage" class="error-message">
    {{ errorMessage }}
  </div>

  <!-- Tabel Progress Terkini -->
  <div v-if="daftarProgress.length > 0" class="table-container progress-table-container">
    <table>
      <thead>
        <tr>
          <th>No.</th>
          <th>Nama Pelatihan</th>
          <th>Tahun Program</th>
          <th>Lembaga Penyelenggara</th>
          <th>Negara Tujuan</th>
          <th>Peserta Awal</th>
          <th>Peserta Akhir</th>
          <th>Belum Ada P3MI</th>
          <th>Siap Penempatan</th>
          <th>Proses Penempatan</th>
          <th>Sudah Ditempatkan</th>
          <th>Status Pelatihan</th>
          <th>Aksi</th>
        </tr>
      </thead>

      <tbody>
        <tr
          v-for="(item, index) in daftarProgress"
          :key="item.id"
        >
          <td>{{ index + 1 }}</td>
          <td>{{ item.nama_pelatihan }}</td>
          <td>{{ item.tahun_program || '-' }}</td>
          <td>{{ item.nama_lembaga_penyelenggara }}</td>
          <td>{{ item.negara_tujuan_pelatihan || '-' }}</td>
          <td>{{ item.jumlah_peserta_awal }}</td>
          <td>{{ item.jumlah_peserta_akhir }}</td>
          <td>{{ item.jumlah_belum_ada_p3mi }}</td>
          <td>{{ item.jumlah_siap_penempatan }}</td>
          <td>{{ item.jumlah_proses_penempatan }}</td>
          <td>{{ item.jumlah_penempatan }}</td>
          <td>{{ item.status_pelatihan }}</td>
          <td>
            <button
              type="button"
              class="btn-edit"
              @click="editProgress(item)"
            >
              Edit
            </button>

            <button
            type="button"
            class="btn-delete"
            @click="hapusProgress(item)">
              Hapus
            </button>
          </td>
        </tr>
      </tbody>
    </table>
  </div>

  <div v-else class="empty-state">
    <p>Belum ada data progress SMK Go Global.</p>
  </div>

  <!-- Rekap Progress Bulanan -->
  <div class="section-header rekap-section-header">
    <div>
      <h2>Rekap Progress Bulanan</h2>
      <p>Jumlah peserta yang memasuki setiap tahapan berdasarkan periode.</p>
    </div>
  </div>

  <div v-if="daftarRekapProgress.length > 0" class="table-container progress-table-container">
    <table>
      <thead>
        <tr>
          <th>No.</th>
          <th>Nama Pelatihan</th>
          <th>Bulan</th>
          <th>Tahun</th>
          <th>Masuk Siap Penempatan</th>
          <th>Masuk Proses Penempatan</th>
          <th>Sudah Ditempatkan</th>
        </tr>
      </thead>

      <tbody>
        <tr
          v-for="(item, index) in daftarRekapProgress"
          :key="item.id"
        >
          <td>{{ index + 1 }}</td>
          <td>{{ item.nama_pelatihan }}</td>
          <td>
            {{ new Date(2000, item.bulan - 1).toLocaleString('id-ID', { month: 'long' }) }}
          </td>
          <td>{{ item.tahun }}</td>
          <td>{{ item.jumlah_masuk_siap_penempatan }}</td>
          <td>{{ item.jumlah_masuk_proses_penempatan }}</td>
          <td>{{ item.jumlah_sudah_ditempatkan }}</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div v-else class="empty-state">
    <p>Belum ada rekap progress bulanan.</p>
  </div>
</template>

</section>

  </main>
</template>

<style scoped>

* {
  box-sizing: border-box;
}

.smk-container {
  min-height: 100vh;
  padding: 30px;
  background: #f8f7f3;
  color: #263445;
  font-family: Arial, sans-serif;
}

.page-header {
  display: flex;
  align-items: center;
  padding: 22px 26px;
  margin-bottom: 20px;
  background: linear-gradient(120deg, #142b49, #243e5e);
  border: none;
  border-radius: 12px;
  color: white;
  box-shadow: 0 3px 12px rgba(20, 43, 73, 0.08);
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

/* NAVIGASI TAB SMK GO GLOBAL */
.smk-tabs {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  padding: 8px;
  margin-bottom: 20px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
}

.smk-tabs button {
  appearance: none;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 10px 17px;
  background: transparent;
  color: #475569;
  border: 1px solid transparent;
  border-radius: 7px;
  font-family: inherit;
  font-size: 13px;
  font-weight: 600;
  line-height: 1.4;
  white-space: nowrap;
  cursor: pointer;
  transition: all 0.2s ease;
}

.smk-tabs button:hover:not(.active) {
  background: #f5f0e5;
  color: #17365d;
}

.smk-tabs button.active {
  background: #17365d;
  color: #ffffff;
  border-color: #17365d;
}

@media (max-width: 768px) {
  .smk-tabs {
    gap: 6px;
  }

  .smk-tabs button {
    padding: 9px 13px;
  }
}


.smk-content {
  background: white;
  padding: 25px;
  border: 1px solid #e2e8f0;
  border-left: none;
  border-radius: 9px;
  box-shadow: 0 2px 6px rgba(38, 52, 69, 0.04);
}

.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 22px;
}

.section-header h2 {
  margin: 0 0 8px;
  font-size: 17px;
  color: #263445;
}

.section-header p {
  margin: 0;
  color: #64748b;
  font-size: 13px;
}

.section-header button {
  padding: 10px 18px;
  background: #263445;
  color: white;
  border: none;
  border-bottom: none;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
}


/* ==============================
   KARTU PELATIHAN - TAHAPAN
============================== */

.pelatihan-tahapan-card {
  margin-bottom: 14px;
  overflow: hidden;
  background: #ffffff;
  border: 1px solid #dce3eb;
  border-radius: 9px;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.pelatihan-tahapan-card:hover {
  border-color: #b8c7d9;
  box-shadow: 0 3px 10px rgba(23, 54, 93, 0.06);
}

.pelatihan-tahapan-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  padding: 18px 20px;
  background: #ffffff;
  cursor: pointer;
  transition: background 0.2s ease;
}

.pelatihan-tahapan-header:hover {
  background: #f8fafc;
}

.pelatihan-tahapan-header h3 {
  margin: 0 0 6px;
  color: #263445;
  font-size: 14px;
  font-weight: 700;
}

.pelatihan-tahapan-header p {
  margin: 0;
  color: #64748b;
  font-size: 12px;
}

.pelatihan-tahapan-header > span {
  flex-shrink: 0;
  color: #17365d;
  font-size: 12px;
  font-weight: 700;
}

/* ==============================
   DETAIL TAHAPAN
============================== */

.detail-tahapan-content {
  padding: 20px;
  background: #f8fafc;
  border-top: 1px solid #e2e8f0;
}

.detail-tahapan-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 16px;
}

.detail-tahapan-header h4 {
  margin: 0;
  color: #263445;
  font-size: 14px;
  font-weight: 700;
}

.detail-tahapan-header button {
  padding: 9px 14px;
  background: #263445;
  color: white;
  border: none;
  border-bottom: none;
  border-radius: 5px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s ease;
}

.detail-tahapan-header button:hover {
  background: #17365d;
}

.detail-tahapan-content .data-table {
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 7px;
}


/* FORMULIR */
.form-container {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 18px 22px;

  width: 100%;
  max-width: 850px;
  margin: 22px auto 0;
  padding: 26px;

  background: #f8fafc;
  border: 1px solid #dce3eb;
  border-radius: 10px;
}

.form-container h3 {
  grid-column: 1 / -1;
  margin: 0;
  padding-bottom: 14px;
  border-bottom: 1px solid #e2e8f0;
  font-size: 16px;
  color: #263445;
}

.form-group {
  min-width: 0;
  margin-bottom: 0;
}

/* Pilihan pelatihan menggunakan lebar penuh */
.form-group-wide {
  grid-column: 1 / -1;
}

.form-hint {
  display: block;
  margin-top: 7px;
  color: #8491a3;
  font-size: 12px;
  line-height: 1.5;
}

/* Isian yang membutuhkan ruang lebih luas */
.form-group:has(textarea) {
  grid-column: 1 / -1;
}

/* Tombol formulir */
.form-actions {
  grid-column: 1 / -1;
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 10px;
}

.form-group label {
  display: block;
  margin-bottom: 7px;
  font-size: 13px;
  font-weight: 600;
  color: #263445;
}

.form-group input:not([type="checkbox"]),
.form-group select,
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

.form-group input[type="checkbox"] {
  width: 18px;
  height: 18px;
  margin: 0;
  accent-color: #17365d;
  cursor: pointer;
  vertical-align: middle;
}

.form-group input:not([type="checkbox"]):focus,
.form-group select:focus,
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
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 20px;
}

.form-actions button {
  padding: 10px 18px;
  border: none;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
}

.form-actions button:first-child {
  background: #263445;
  color: white;
}

.form-actions button:last-child {
  background: #e2e8f0;
  color: #334155;
}

.form-actions button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.program-list {
  margin-top: 22px;
  overflow-x: auto;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}

.data-table {
  width: 100%;
  min-width: 750px;
  border-collapse: collapse;
  font-size: 13px;
  color: #334155;
}

.data-table th {
  padding: 13px 14px;
  background: #17365d;
  color: white;
  text-align: left;
  font-weight: 600;
  white-space: nowrap;
}

.data-table td {
  padding: 12px 14px;
  border-bottom: 1px solid #e2e8f0;
  vertical-align: middle;
}

.data-table tbody tr:nth-child(even) {
  background: #f8fafc;
}

.data-table tbody tr:hover {
  background: #f1f5f9;
}

.data-table tbody tr:last-child td {
  border-bottom: none;
}

.data-table td .btn-edit,
.data-table td .btn-delete {
  margin: 2px;
  padding: 7px 12px;
  border: none;
  border-radius: 5px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
}

.data-table td .btn-edit {
  background: #e8eef7;
  color: #17365d;
}

.data-table td .btn-edit:hover {
  background: #d5e1f1;
}

.data-table td .btn-delete {
  background: #fbe9e7;
  color: #b83227;
}

.data-table td .btn-delete:hover {
  background: #f5d4d0;
}


/* KHUSUS TABEL PESERTA */
.peserta-table {
  min-width: 1350px;
  table-layout: fixed;
}

.peserta-table th,
.peserta-table td {
  padding: 15px 16px;
  vertical-align: middle;
}

/* Pengaturan lebar kolom */
.peserta-table th:nth-child(1) { width: 4%; }
.peserta-table th:nth-child(2) { width: 13%; }
.peserta-table th:nth-child(3) { width: 13%; }
.peserta-table th:nth-child(4) { width: 12%; }
.peserta-table th:nth-child(5) { width: 8%; }
.peserta-table th:nth-child(6) { width: 10%; }
.peserta-table th:nth-child(7) { width: 12%; }
.peserta-table th:nth-child(8) { width: 10%; }
.peserta-table th:nth-child(9) { width: 9%; }
.peserta-table th:nth-child(10) { width: 9%; }

/* Teks boleh turun baris */
.peserta-table td:nth-child(2),
.peserta-table td:nth-child(3),
.peserta-table td:nth-child(4),
.peserta-table td:nth-child(5),
.peserta-table td:nth-child(6),
.peserta-table td:nth-child(7),
.peserta-table td:nth-child(9) {
  white-space: normal;
  overflow-wrap: break-word;
  line-height: 1.6;
}

/* Nomor, status, dan aksi tetap satu baris */
.peserta-table td:first-child,
.peserta-table td:nth-child(8),
.peserta-table td:last-child {
  white-space: nowrap;
}

/* Kolom aksi */
.peserta-table th:last-child,
.peserta-table td:last-child {
  text-align: center;
}

.peserta-table .action-buttons {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 8px;
}

.peserta-table td .btn-edit,
.peserta-table td .btn-delete {
  margin: 0;
}

/* Judul kolom boleh menjadi dua baris */
.peserta-table th:nth-child(7),
.peserta-table th:nth-child(9) {
  white-space: normal;
  line-height: 1.4;
  min-width: 100px;
}


.loading {
  padding: 25px;
  text-align: center;
  color: #64748b;
  font-size: 13px;
}

.empty-data {
  padding: 25px;
  text-align: center;
  color: #64748b;
  font-size: 13px;
  background: #f8fafc;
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

@media (max-width: 768px) {
  .smk-container {
    padding: 18px;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start;
    padding: 20px;
  }

  .btn-back {
    width: 100%;
  }

  .smk-content {
    padding: 18px;
  }

  .section-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .section-header button {
    width: 100%;
  }

  .smk-tabs {
    gap: 6px;
  }

  .smk-tabs button {
    flex: 1;
  }

  .form-actions button {
    flex: 1;
  }
}

@media (max-width: 480px) {
  .page-header h1 {
    font-size: 21px;
  }

  .smk-tabs button {
    font-size: 12px;
    padding: 10px;
  }

  .form-container {
    padding: 16px;
  }
}

/* STATUS BADGE */

.status-badge {
  display: inline-block;
  padding: 5px 10px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 600;
  white-space: nowrap;
}

.status-active {
  background: #e5f4eb;
  color: #237647;
}

.status-inactive {
  background: #fff2df;
  color: #a76713;
}

.status-process {
  background: #e8eef7;
  color: #17365d;
}

.status-completed {
  background: #e5f4eb;
  color: #237647;
}

.status-withdrawn {
  background: #fbe9e7;
  color: #b83227;
}

/* TOMBOL AKSI TABEL */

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

/* TOGGLE STATUS */
.status-form-group {
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
}

.status-toggle-wrapper {
  display: flex;
  align-items: center;
  gap: 12px;
  min-height: 42px;
}

.toggle-switch {
  position: relative;
  display: inline-block;
  width: 44px;
  height: 24px;
  margin: 0;
  flex-shrink: 0;
}

.toggle-switch input {
  width: 0;
  height: 0;
  opacity: 0;
}

.toggle-slider {
  position: absolute;
  inset: 0;
  background: #cbd5e1;
  border-radius: 30px;
  cursor: pointer;
  transition: 0.25s ease;
}

.toggle-slider::before {
  content: "";
  position: absolute;
  width: 18px;
  height: 18px;
  left: 3px;
  top: 3px;
  background: white;
  border-radius: 50%;
  transition: 0.25s ease;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.2);
}

.toggle-switch input:checked + .toggle-slider {
  background: #17365d;
}

.toggle-switch input:checked + .toggle-slider::before {
  transform: translateX(20px);
}

.toggle-switch input:focus-visible + .toggle-slider {
  outline: 3px solid rgba(23, 54, 93, 0.2);
  outline-offset: 3px;
}

.toggle-label {
  font-size: 13px;
  font-weight: 600;
  color: #475569;
}


/* RINGKASAN DATA SMK GO GLOBAL */
.smk-summary {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
  margin: 20px 0 22px;
}

.summary-card {
  display: flex;
  align-items: center;
  gap: 18px;
  padding: 22px 24px;
  background: #ffffff;
  border: 1px solid #dce3eb;
  border-left: none;
  border-radius: 9px;
  box-shadow: 0 2px 8px rgba(23, 54, 93, 0.04);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.summary-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(23, 54, 93, 0.08);
}

.summary-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 52px;
  height: 52px;
  flex-shrink: 0;
  background: #eaf0f8;
  border-radius: 10px;
  font-size: 25px;
}

.summary-info p {
  margin: 0 0 5px;
  color: #64748b;
  font-size: 13px;
  font-weight: 600;
}

.summary-info h3 {
  margin: 0 0 4px;
  color: #17365d;
  font-size: 27px;
  font-weight: 700;
}

.summary-info span {
  color: #94a3b8;
  font-size: 11px;
}

@media (max-width: 600px) {
  .smk-summary {
    grid-template-columns: 1fr;
    gap: 12px;
  }
}

/* Tombol Filter dan Tambah Peserta */
.header-actions {
  display: flex;
  align-items: center;
  gap: 10px;
}

.btn-filter {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px 16px;
  border: 1px solid #d6dce5;
  border-radius: 6px;
  background: white;
  color: #263445;
  cursor: pointer;
  font-weight: 600;
}

/* Latar belakang pop-up */
.filter-overlay {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: rgba(15, 23, 42, 0.55);
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 20px;
}

/* Kotak pop-up */
.filter-modal {
  width: 100%;
  max-width: 620px;
  max-height: 90vh;
  overflow-y: auto;
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.2);
}

.filter-modal-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 20px;
}

.filter-modal-header h3 {
  margin: 0 0 6px;
  color: #263445;
}

.filter-modal-header p {
  margin: 0;
  color: #64748b;
  font-size: 13px;
}

.btn-close-filter {
  border: none;
  background: transparent;
  color: #64748b;
  font-size: 28px;
  cursor: pointer;
}

/* Susunan filter dua kolom */
.filter-container {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}

.filter-modal-actions {
  display: flex;
  justify-content: flex-end;
  margin-top: 22px;
}

.filter-modal-actions button {
  padding: 10px 22px;
  border: none;
  border-radius: 6px;
  background: #263445;
  color: white;
  font-weight: 600;
  cursor: pointer;
}

@media (max-width: 600px) {
  .filter-container {
    grid-template-columns: 1fr;
  }

  .filter-modal {
    padding: 18px;
  }
}

.filter-modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 22px;
}

.btn-reset-filter {
  padding: 10px 22px;
  border: 1px solid #d6dce5 !important;
  border-radius: 6px;
  background: white !important;
  color: #263445 !important;
  font-weight: 600;
  cursor: pointer;
}

.page-header {
    background: linear-gradient(120deg, #142b49, #243e5e);
    border-left: 5px solid #c9a45c;
    border-radius: 12px;
    padding: 26px 30px;
    box-shadow: 0 5px 18px rgba(20, 43, 73, 0.10);
}

.page-heading {
    display: flex;
    align-items: center;
    gap: 16px;
}

.page-heading-icon {
    width: 52px;
    height: 52px;
    flex-shrink: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.12);
    color: #e2c27e;
}

.page-header h1 {
    margin-bottom: 7px;
    font-size: 23px;
    letter-spacing: 0.2px;
}

.page-header p {
    line-height: 1.6;
    font-size: 13px;
    color: #dce5ef;
}

.btn-back {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 10px 15px;
    border: 1px solid rgba(255, 255, 255, 0.35);
    border-radius: 8px;
    background: white;
    color: #17365d;
    font-size: 13px;
    font-weight: 600;
    white-space: nowrap;
    transition: 0.2s ease;
}

.btn-back:hover {
    background: #f5f1e8;
    border-color: #c9a45c;
}

/* HEADER JUDUL HALAMAN */
.page-title {
  display: flex;
  align-items: center;
  gap: 15px;
  min-width: 0;
}

.title-icon {
  width: 50px;
  height: 50px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 12px;
  background: rgba(255, 255, 255, 0.12);
  color: #e2c27e;
}

/* IKON KARTU RINGKASAN */
.summary-icon {
  width: 50px;
  height: 50px;
  border-radius: 12px;
}

.icon-pelatihan {
  background: #eaf0f8;
  color: #17365d;
}

.icon-peserta {
  background: #f5f0e5;
  color: #b18a3d;
}

/* PENYESUAIAN RESPONSIF */
@media (max-width: 768px) {
  .page-title {
    align-items: flex-start;
  }

  .title-icon {
    width: 44px;
    height: 44px;
  }
}

@media (max-width: 480px) {
  .page-title {
    gap: 12px;
  }

  .title-icon {
    width: 40px;
    height: 40px;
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

/* RESPONSIVE FORMULIR */
@media (max-width: 768px) {
  .form-container {
    grid-template-columns: 1fr;
    padding: 20px;
    gap: 16px;
  }

  .form-group-wide,
  .form-group:has(textarea),
  .form-actions {
    grid-column: 1;
  }

  .form-container h3 {
    grid-column: 1;
  }

  .form-actions button {
    flex: 1;
  }
}

@media (max-width: 480px) {
  .form-container {
    padding: 16px;
    margin-top: 16px;
  }

  .form-actions {
    flex-direction: column;
  }

  .form-actions button {
    width: 100%;
  }
}

.form-section-title {
  grid-column: 1 / -1;
  width: 100%;
  margin: 12px 0 4px;
}

.progress-table-container {
  width: 100%;
  overflow-x: auto;
}

.progress-table-container table {
  width: 100%;
  min-width: 1100px;
  border-collapse: collapse;
  table-layout: auto;
}

.progress-table-container th,
.progress-table-container td {
  padding: 10px 12px;
  white-space: nowrap;
  text-align: left;
}

/* Jarak antara tabel Progress Terkini dan Rekap Bulanan */
.rekap-section-header {
  margin-top: 30px;
  padding-top: 22px;
  border-top: 1px solid #e2e8f0;
}


/* Wadah tabel */
.progress-table-container {
  width: 100%;
  overflow-x: auto;
  margin-top: 16px;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  background: #ffffff;
}

/* Struktur tabel */
.progress-table-container table {
  width: 100%;
  min-width: 1100px;
  border-collapse: separate;
  border-spacing: 0;
  table-layout: auto;
}

/* Header tabel */
.progress-table-container thead th {
  background-color: #193653;
  color: #ffffff;
  font-size: 13px;
  font-weight: 600;
  padding: 16px 18px;
  text-align: left;
  white-space: normal;
  line-height: 1.5;
  border-bottom: 2px solid #d4a95e;
}

/* Sudut header */
.progress-table-container thead th:first-child {
  border-top-left-radius: 9px;
}

.progress-table-container thead th:last-child {
  border-top-right-radius: 9px;
}

/* Isi tabel */
.progress-table-container tbody td {
  padding: 16px 18px;
  font-size: 13px;
  line-height: 1.6;
  color: #334155;
  vertical-align: middle;
  border-bottom: 1px solid #e8edf3;
  white-space: nowrap;
}

/* Warna baris selang-seling */
.progress-table-container tbody tr:nth-child(even) {
  background-color: #f8fafc;
}

/* Efek hover */
.progress-table-container tbody tr:hover {
  background-color: #eef3f8;
}

/* Hilangkan garis bawah pada baris terakhir */
.progress-table-container tbody tr:last-child td {
  border-bottom: none;
}

/* Tombol Edit */
.btn-edit-progress {
  background-color: #193653;
  color: #ffffff;
  border: none;
  padding: 8px 16px;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: background-color 0.2s ease, transform 0.2s ease;
}

.btn-edit-progress:hover {
  background-color: #294d70;
  transform: translateY(-1px);
}

.btn-edit-progress:active {
  transform: translateY(0);
}


</style>