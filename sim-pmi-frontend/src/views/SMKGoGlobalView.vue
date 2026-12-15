<script setup>
import { ref, onMounted, computed } from 'vue'
import {
  Globe2,
  Building2,
  Users,
  ArrowLeft,
  CalendarDays,
  X,
  GraduationCap,
  MapPin,
  Clock,
  Eye,
  ArrowUpRight,
  ClipboardList,
  Search
} from '@lucide/vue'

import { Bar } from 'vue-chartjs'
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  BarElement,
  CategoryScale,
  LinearScale
} from 'chart.js'

// Menampilkan angka langsung pada batang grafik
const angkaGrafikPlugin = {
  id: 'angkaGrafik',

  afterDatasetsDraw(chart) {
    const { ctx, chartArea } = chart

    ctx.save()

    chart.data.datasets.forEach((dataset, datasetIndex) => {
      const meta = chart.getDatasetMeta(datasetIndex)

      meta.data.forEach((bar, index) => {
        const nilai = Number(dataset.data[index] || 0)

        ctx.font = 'bold 12px Arial'
        ctx.textBaseline = 'middle'

        if (nilai > 0) {
          ctx.fillStyle = '#FFFFFF'
          ctx.textAlign = 'right'
          ctx.fillText(String(nilai), bar.x - 8, bar.y)
        } else {
          ctx.fillStyle = '#17365D'
          ctx.textAlign = 'left'
          ctx.fillText('0', chartArea.left + 8, bar.y)
        }
      })
    })

    ctx.restore()
  }
}

ChartJS.register(
  Title,
  Tooltip,
  Legend,
  BarElement,
  CategoryScale,
  LinearScale,
  angkaGrafikPlugin
)

import api from '../services/api'

const daftarPelatihan = ref([])

// Informasi pendaftaran pelatihan CPMI
const daftarInformasiPelatihan = ref([])
const informasiTerpilih = ref(null)
const sedangMemuatInformasi = ref(false)
const pesanErrorInformasi = ref('')


// Navigasi tab SMK Go Global
const tabAktif = ref('informasi')

// Filter informasi pendaftaran
const pencarianPelatihan = ref('')
const bulanPendaftaran = ref('')
const statusPendaftaranFilter = ref('Semua')


// Filter daftar informasi pelatihan
const daftarInformasiPelatihanTerfilter = computed(() => {
  return daftarInformasiPelatihan.value.filter((item) => {
    // Filter berdasarkan nama pelatihan
    const cocokNama = item.nama
      ?.toLowerCase()
      .includes(pencarianPelatihan.value.toLowerCase())

    // Filter berdasarkan bulan dan tahun tanggal pembukaan
    const cocokBulan = !bulanPendaftaran.value ||
      item.tanggal_buka?.startsWith(bulanPendaftaran.value)

    // Filter berdasarkan status pendaftaran
    const cocokStatus =
      statusPendaftaranFilter.value === 'Semua' ||
      item.status_pendaftaran === statusPendaftaranFilter.value

    return cocokNama && cocokBulan && cocokStatus
  })
})


// Filter progress SMK Go Global
const tahunProgressTerpilih = ref('')
const bulanProgressTerpilih = ref(new Date().getMonth() + 1)
const pelatihanProgressTerpilih = ref('')

// Data progress publik
const dataProgressBulanan = ref({
  rekap_bulanan: [],
  snapshot_bulanan: []
})

// Data grafik kondisi peserta
const kondisiPesertaChartData = computed(() => {
  const snapshot = dataProgressBulanan.value.snapshot_bulanan

  const total = (field) =>
    snapshot.reduce(
      (jumlah, item) => jumlah + Number(item[field] || 0),
      0
    )

  return {
    labels: [
      'Belum Ada P3MI',
      'Siap Penempatan',
      'Proses Penempatan',
      'Sudah Ditempatkan'
    ],
    datasets: [
      {
        label: 'Jumlah Peserta',
        data: [
          total('jumlah_belum_ada_p3mi'),
          total('jumlah_siap_penempatan'),
          total('jumlah_proses_penempatan'),
          total('jumlah_penempatan')
        ],
        backgroundColor: '#17365D',
        borderColor: '#D8B45A',
        borderWidth: 2,
        borderRadius: 6,
        barThickness: 24
      }
    ]
  }
})

// Pengaturan grafik kondisi peserta
const kondisiPesertaChartOptions = {
  indexAxis: 'y',
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: false
    },
    tooltip: {
      callbacks: {
        label: (context) => `${context.parsed.x} peserta`
      }
    }
  },
  scales: {
    x: {
      beginAtZero: true,
      ticks: {
        precision: 0,
        stepSize: 1
      },
      grid: {
        color: '#edf0f3'
      }
    },
    y: {
      grid: {
        display: false
      },
      ticks: {
        color: '#334155',
        font: {
          size: 12,
          weight: '500'
        }
      }
    }
  }
}

// Informasi pelatihan yang dipilih pada filter progress
const pelatihanProgressDipilih = computed(() => {
  return daftarPelatihan.value.find(
    pelatihan =>
      Number(pelatihan.id) ===
      Number(pelatihanProgressTerpilih.value)
  ) || null
})


const sedangMemuatProgress = ref(false)
const pesanErrorProgress = ref('')

// Program yang dipilih
const programTerpilih = ref('')

// Pelatihan yang dipilih pengunjung
const pelatihanTerpilih = ref(null)

// Pencarian peserta
const pencarianPeserta = ref('')

// Halaman pagination peserta
const halamanPeserta = ref(1)

// Jumlah peserta per halaman
const batasPeserta = 10

// Daftar peserta berdasarkan pencarian
const pesertaHasilPencarian = computed(() => {
  if (!pelatihanTerpilih.value) return []

  const kataKunci = pencarianPeserta.value.toLowerCase().trim()

  return pelatihanTerpilih.value.daftar_peserta.filter(peserta =>
    peserta.nama_lengkap.toLowerCase().includes(kataKunci)
  )
})

// Jumlah halaman peserta
const totalHalamanPeserta = computed(() => {
  return Math.ceil(
    pesertaHasilPencarian.value.length / batasPeserta
  )
})

// Peserta yang ditampilkan pada halaman aktif
const pesertaPerHalaman = computed(() => {
  const awal = (halamanPeserta.value - 1) * batasPeserta
  const akhir = awal + batasPeserta

  return pesertaHasilPencarian.value.slice(awal, akhir)
})


// Daftar tahun program untuk filter progress
const daftarTahunProgress = computed(() => {
  const tahunUnik = [
    ...new Set(
      daftarPelatihan.value.map(
        pelatihan => pelatihan.tahun_program
      )
    )
  ]

  return tahunUnik.sort((a, b) => b - a)
})

// Daftar bulan untuk filter progress
const daftarBulanProgress = [
  { nilai: 1, nama: 'Januari' },
  { nilai: 2, nama: 'Februari' },
  { nilai: 3, nama: 'Maret' },
  { nilai: 4, nama: 'April' },
  { nilai: 5, nama: 'Mei' },
  { nilai: 6, nama: 'Juni' },
  { nilai: 7, nama: 'Juli' },
  { nilai: 8, nama: 'Agustus' },
  { nilai: 9, nama: 'September' },
  { nilai: 10, nama: 'Oktober' },
  { nilai: 11, nama: 'November' },
  { nilai: 12, nama: 'Desember' },
]

// Daftar program yang tersedia
const daftarProgram = computed(() => {
  const programUnik = new Map()

  daftarPelatihan.value.forEach(pelatihan => {
    programUnik.set(pelatihan.nama_program, {
      nama_program: pelatihan.nama_program,
      tahun_program: pelatihan.tahun_program,
    })
  })

  return [...programUnik.values()].sort(
    (a, b) => b.tahun_program - a.tahun_program
  )
})

// Pelatihan berdasarkan program yang dipilih
const pelatihanBerdasarkanProgram = computed(() => {
  return daftarPelatihan.value.filter(
    pelatihan => pelatihan.nama_program === programTerpilih.value
  )
})


const sedangMemuat = ref(false)
const pesanError = ref('')

// Mengambil data progress berdasarkan filter
const ambilDataProgressBulanan = async () => {
  if (!tahunProgressTerpilih.value || !bulanProgressTerpilih.value) {
    return
  }

  sedangMemuatProgress.value = true
  pesanErrorProgress.value = ''

  try {
    const response = await api.get(
      'smk-go-global/progress-bulanan-public/',
      {
        params: {
          tahun: tahunProgressTerpilih.value,
          bulan: bulanProgressTerpilih.value,
          pelatihan: pelatihanProgressTerpilih.value || undefined
        }
      }
    )

    dataProgressBulanan.value = response.data

    console.log('Data Progress Bulanan:', response.data)

  } catch (error) {
    console.error('Gagal mengambil data progress:', error)

    pesanErrorProgress.value =
      'Data progress belum dapat ditampilkan.'

    dataProgressBulanan.value = {
      rekap_bulanan: [],
      snapshot_bulanan: []
    }

  } finally {
    sedangMemuatProgress.value = false
  }
}

// Ketika tahun program progress diubah
const ubahTahunProgress = async () => {
  const pelatihanPertama = daftarPelatihan.value.find(
    pelatihan =>
      Number(pelatihan.tahun_program) ===
      Number(tahunProgressTerpilih.value)
  )

  pelatihanProgressTerpilih.value = pelatihanPertama
    ? pelatihanPertama.id
    : ''

  await ambilDataProgressBulanan()
}

// Mengambil informasi pendaftaran pelatihan CPMI
const ambilInformasiPelatihan = async () => {
  sedangMemuatInformasi.value = true
  pesanErrorInformasi.value = ''

  try {
    const response = await api.get('pelatihan-cpmi/')

   daftarInformasiPelatihan.value = response.data.results ?? response.data

    console.log(
      'Informasi Pendaftaran Pelatihan:',
      response.data
    )

  } catch (error) {
    console.error(
      'Gagal mengambil informasi pendaftaran:',
      error
    )

    pesanErrorInformasi.value =
      'Informasi pendaftaran pelatihan belum dapat ditampilkan.'

    daftarInformasiPelatihan.value = []

  } finally {
    sedangMemuatInformasi.value = false
  }
}

// Membuka detail informasi pendaftaran
const bukaDetailInformasi = (item) => {
  informasiTerpilih.value = item
}

// Menutup detail informasi
const tutupDetailInformasi = () => {
  informasiTerpilih.value = null
}

const formatTanggalInformasi = (tanggal) => {
  if (!tanggal) return '-'

  return new Date(`${tanggal}T00:00:00`).toLocaleDateString('id-ID', {
    day: 'numeric',
    month: 'long',
    year: 'numeric'
  })
}

const ambilDataPelatihan = async () => {
  sedangMemuat.value = true
  pesanError.value = ''

  try {
    const response = await api.get('smk-go-global/pelatihan/')
    daftarPelatihan.value = response.data
    console.log('Data Pelatihan Publik:', response.data)

// Otomatis memilih program terbaru
if (daftarProgram.value.length > 0) {
  programTerpilih.value = daftarProgram.value[0].nama_program
}
// Otomatis memilih tahun program terbaru
if (daftarTahunProgress.value.length > 0) {
  tahunProgressTerpilih.value = daftarTahunProgress.value[0]

  // Pilih pelatihan pertama pada tahun tersebut
  const pelatihanPertama = daftarPelatihan.value.find(
    pelatihan =>
      pelatihan.tahun_program === tahunProgressTerpilih.value
  )

  if (pelatihanPertama) {
    pelatihanProgressTerpilih.value = pelatihanPertama.id
  }

  // Ambil progress berdasarkan filter awal
  await ambilDataProgressBulanan()
}

  } catch (error) {
    console.error('Gagal mengambil data pelatihan:', error)
    pesanError.value = 'Data pelatihan belum dapat ditampilkan.'
  } finally {
    sedangMemuat.value = false
  }
}

// Membuka detail pelatihan
const bukaDetailPelatihan = (pelatihan) => {
  pelatihanTerpilih.value = pelatihan
  pencarianPeserta.value = ''
  halamanPeserta.value = 1
}

// Kembali ke daftar pelatihan
const kembaliKePelatihan = () => {
  pelatihanTerpilih.value = null
  pencarianPeserta.value = ''
  halamanPeserta.value = 1
}

// Berpindah halaman peserta
const ubahHalamanPeserta = (halaman) => {
  if (halaman < 1 || halaman > totalHalamanPeserta.value) return

  halamanPeserta.value = halaman
}

onMounted(() => {
  ambilDataPelatihan()
  ambilInformasiPelatihan()
})
</script>

<template>
  <main class="smk-public-page">
    <section class="smk-hero">
    <div class="smk-hero-content">
      <p class="hero-label">PROGRAM PENGEMBANGAN KOMPETENSI</p>
        <h1>SMK Go Global</h1>
      <p class="hero-description">
        Program pengembangan kompetensi
        untuk mempersiapkan tenaga kerja yang kompeten dan berdaya saing global
      </p>
    </div>
    </section>

    
<!-- NAVIGASI TAB SMK GO GLOBAL -->
<div class="smk-tab-navigation">
  <button
    type="button"
    :class="{ 'tab-aktif': tabAktif === 'informasi' }"
    @click="tabAktif = 'informasi'"
  >
    <ClipboardList :size="17" />
    Informasi Pendaftaran
  </button>

  <button
    type="button"
    :class="{ 'tab-aktif': tabAktif === 'pelatihan' }"
    @click="tabAktif = 'pelatihan'"
  >
    <GraduationCap :size="17" />
    Daftar Pelatihan
  </button>
</div>

    
<!-- INFORMASI PENDAFTARAN PELATIHAN CPMI -->
<template v-if="tabAktif === 'informasi'">
<section class="informasi-pendaftaran-section">
  <div class="header-konten">
    <div>
      <h2>Informasi Pendaftaran Pelatihan</h2>
      <p>
        Temukan informasi pelatihan dan kesempatan mengikuti
        program persiapan kerja ke luar negeri.
      </p>
    </div>
  </div>

 
<!-- FILTER INFORMASI PENDAFTARAN -->
<div class="filter-informasi-pelatihan">

  <div class="filter-informasi-group">
    <label for="cari-pelatihan">Cari Nama Pelatihan</label>
    <div class="input-pencarian-pelatihan">
      <Search :size="17" />
      <input
        id="cari-pelatihan"
        v-model="pencarianPelatihan"
        type="text"
        placeholder="Masukkan nama pelatihan..."
      />
    </div>
  </div>

  <div class="filter-informasi-group">
    <label for="bulan-pendaftaran">Bulan Pendaftaran</label>
    <input
      id="bulan-pendaftaran"
      v-model="bulanPendaftaran"
      type="month"
    />
  </div>

  <div class="filter-informasi-group">
    <label for="status-pendaftaran">Status Pendaftaran</label>
    <select
      id="status-pendaftaran"
      v-model="statusPendaftaranFilter"
    >
      <option value="Semua">Semua Status</option>
      <option value="Belum Dibuka">Belum Dibuka</option>
      <option value="Pendaftaran Dibuka">Pendaftaran Dibuka</option>
      <option value="Pendaftaran Ditutup">Pendaftaran Ditutup</option>
      <option value="Informasi Belum Tersedia">Informasi Belum Tersedia</option>
    </select>
  </div>

  <button
    type="button"
    class="tombol-reset-filter"
    @click="
      pencarianPelatihan = '';
      bulanPendaftaran = '';
      statusPendaftaranFilter = 'Semua'
    "
  >
    <X :size="15" />
    Reset
  </button>

</div>


  <!-- Status Memuat -->
  <div v-if="sedangMemuatInformasi" class="status-data">
    Memuat informasi pelatihan...
  </div>

  <!-- Status Error -->
  <div v-else-if="pesanErrorInformasi" class="status-data error">
    {{ pesanErrorInformasi }}
  </div>

  <!-- Data Kosong -->
  <div
    v-else-if="daftarInformasiPelatihan.length === 0"
    class="status-data"
  >
    Belum ada informasi pendaftaran pelatihan yang tersedia.
  </div>

  <div
  v-else-if="daftarInformasiPelatihanTerfilter.length === 0"
  class="status-data"
>
  Tidak ditemukan pelatihan yang sesuai dengan filter.
</div>

  <!-- Daftar Kartu Pelatihan -->
  <div v-else class="grid-pelatihan">
    <article
      v-for="program in daftarInformasiPelatihanTerfilter"
      :key="program.id"
      class="kartu-pelatihan"
    >
      <!-- Gambar -->
      <div class="gambar-pelatihan">
        <img
          v-if="program.gambar"
          :src="program.gambar"
          :alt="program.nama"
        />

        <div v-else class="gambar-placeholder">
          <GraduationCap :size="42" />
          <span>Pelatihan CPMI</span>
        </div>
      </div>

      <!-- Informasi Kartu -->
      <div class="isi-kartu">
        <h3>{{ program.nama }}</h3>

        <p class="ringkasan">
          {{ program.ringkasan || 'Informasi pelatihan tersedia.' }}
        </p>

        <div class="info-program">
          <span>
            <MapPin :size="15" />
            {{ program.lokasi || 'Lokasi belum tersedia' }}
          </span>

          <span>
            <CalendarDays :size="15" />
            {{ formatTanggalInformasi(program.tanggal_mulai) }}
          </span>
        </div>

        <div class="aksi-program">
          <div class="status-program">
            <Clock :size="12" />
            {{ program.status_pendaftaran || 'Informasi tersedia' }}
          </div>

          <button
            type="button"
            class="tombol-detail"
            @click="bukaDetailInformasi(program)"
          >
            <Eye :size="14" />
            Lihat Detail
          </button>
        </div>
      </div>
    </article>
  </div>
</section>

<!-- MODAL DETAIL INFORMASI PELATIHAN -->
<div
  v-if="informasiTerpilih"
  class="overlay-modal"
  @click.self="tutupDetailInformasi"
>
  <div class="modal-detail">
    <button
      type="button"
      class="tombol-tutup"
      @click="tutupDetailInformasi"
      aria-label="Tutup detail"
    >
      <X :size="20" />
    </button>

    <div class="modal-header">
      <span class="label-modal">INFORMASI PELATIHAN CPMI</span>
      <h2>{{ informasiTerpilih.nama }}</h2>
    </div>

    <!-- Informasi Jadwal dan Lokasi -->
    <div class="detail-info">
      <div>
        <MapPin :size="17" />
        <span>
          {{ informasiTerpilih.lokasi || 'Lokasi belum tersedia' }}
        </span>
      </div>

      <div>
        <CalendarDays :size="17" />
        <span>
          {{ formatTanggalInformasi(informasiTerpilih.tanggal_mulai) }}
          -
          {{ formatTanggalInformasi(informasiTerpilih.tanggal_selesai) }}
        </span>
      </div>

      <div>
        <Clock :size="17" />
        <span>
          Pendaftaran:
          {{ formatTanggalInformasi(informasiTerpilih.tanggal_buka) }}
          -
          {{ formatTanggalInformasi(informasiTerpilih.tanggal_tutup) }}
        </span>
      </div>
    </div>

    <!-- Status Pendaftaran -->
    <div class="status-modal">
      {{ informasiTerpilih.status_pendaftaran }}
    </div>

    <!-- Deskripsi -->
    <div class="isi-detail">
      <h3>Ringkasan</h3>
      <p>{{ informasiTerpilih.ringkasan || '-' }}</p>

      <h3>Deskripsi Pelatihan</h3>
      <p class="teks-deskripsi">
        {{ informasiTerpilih.deskripsi || 'Belum ada deskripsi.' }}
      </p>

      <h3>Persyaratan</h3>
      <p class="teks-deskripsi">
        {{ informasiTerpilih.persyaratan || 'Belum ada informasi persyaratan.' }}
      </p>
    </div>

    <!-- Tombol Informasi dan Pendaftaran -->
    <div class="aksi-modal-pendaftaran">
      <a
        v-if="informasiTerpilih.link_informasi"
        :href="informasiTerpilih.link_informasi"
        target="_blank"
        rel="noopener noreferrer"
        class="tombol-informasi-resmi"
      >
        Informasi Resmi
        <ArrowUpRight :size="16" />
      </a>

      <a
        v-if="
          informasiTerpilih.status_pendaftaran === 'Pendaftaran Dibuka'
          && informasiTerpilih.link_pendaftaran
        "
        :href="informasiTerpilih.link_pendaftaran"
        target="_blank"
        rel="noopener noreferrer"
        class="tombol-daftar"
      >
        Daftar Pelatihan
        <ArrowUpRight :size="16" />
      </a>
    </div>
  </div>
</div>
</template>

<template v-else-if="tabAktif === 'pelatihan'">
    <section class="pelatihan-section">
      <h2>Daftar Pelatihan</h2>
      <p class="section-description">
        Informasi pelatihan dalam program SMK Go Global.
      </p>

    <!-- Pilihan Tahun Program -->
<!-- Pilihan Program -->
<div
  v-if="!sedangMemuat && !pesanError && daftarProgram.length > 0"
  class="program-selector"
>
  <button
    v-for="program in daftarProgram"
    :key="program.nama_program"
    type="button"
    class="program-button"
    :class="{ 'program-aktif': programTerpilih === program.nama_program }"
    @click="programTerpilih = program.nama_program"
  >
    {{ program.nama_program }}
  </button>
</div>

<!-- DETAIL PESERTA PELATIHAN -->
<section v-if="pelatihanTerpilih" class="detail-pelatihan">

  <button
    type="button"
    class="tombol-kembali"
    @click="kembaliKePelatihan"
  >
    <ArrowLeft :size="16" />
    <span>Daftar Pelatihan</span>
  </button>

  <div class="detail-header">
    <h2>{{ pelatihanTerpilih.nama_pelatihan }}</h2>

    <p>
      {{ pelatihanTerpilih.nama_program }}
      · {{ pelatihanTerpilih.tahun_program }}
      · {{ pelatihanTerpilih.negara_tujuan }}
    </p>

    <div class="detail-meta">
    <div class="detail-lembaga">
      <span>Lembaga Penyelenggara</span>
      <strong>
        {{ pelatihanTerpilih.nama_lembaga_penyelenggara || 'Belum dicantumkan' }}
      </strong>

    </div>
    <div class="detail-jumlah">
      <span>{{ pelatihanTerpilih.jumlah_peserta }}</span>
      Peserta
  </div>
  </div>
  </div>

  <div class="daftar-peserta-header">
    <h3>Daftar Peserta</h3>

    <input
      v-model="pencarianPeserta"
      type="text"
      placeholder="Cari nama peserta..."
      @input="halamanPeserta = 1"
    />
  </div>

  <!-- TABEL DAFTAR PESERTA -->
<div class="tabel-peserta-wrapper">
  <table class="tabel-peserta">
    <thead>
      <tr>
        <th>No.</th>
        <th>Nama Peserta</th>
        <th>Asal Kota</th>
        <th>Provinsi</th>
        <th>Negara Penempatan</th>
        <th>Skema Penempatan</th>
      </tr>
    </thead>

    <tbody>
      <tr
        v-for="(peserta, index) in pesertaPerHalaman"
        :key="peserta.id"
      >
        <td>
          {{ (halamanPeserta - 1) * batasPeserta + index + 1 }}
        </td>
        <td>{{ peserta.nama_lengkap }}</td>
        <td>{{ peserta.asal_kota || '-' }}</td>
        <td>{{ peserta.provinsi || '-' }}</td>
        <td>{{ peserta.negara_tujuan || '-' }}</td>
        <td>{{ peserta.skema_penempatan || '-' }}</td>
      </tr>

      <tr v-if="pesertaHasilPencarian.length === 0">
        <td colspan="6" class="peserta-kosong">
          Tidak ada peserta yang ditemukan.
        </td>
      </tr>
    </tbody>
  </table>
<!-- PAGINATION PESERTA -->
<div
  v-if="totalHalamanPeserta > 1"
  class="pagination-peserta"
>
  <div class="pagination-tombol">
    <button
      type="button"
      class="pagination-icon"
      :disabled="halamanPeserta === 1"
      @click="ubahHalamanPeserta(halamanPeserta - 1)"
      aria-label="Halaman sebelumnya"
      title="Halaman sebelumnya"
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
        <path d="m15 18-6-6 6-6" />
      </svg>
    </button>

    <button
      type="button"
      class="pagination-icon"
      :disabled="halamanPeserta === totalHalamanPeserta"
      @click="ubahHalamanPeserta(halamanPeserta + 1)"
      aria-label="Halaman berikutnya"
      title="Halaman berikutnya"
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
        <path d="m9 18 6-6-6-6" />
      </svg>
    </button>
  </div>
</div>
</div>

</section>

      <!-- Kartu pelatihan akan ditampilkan di sini -->
<div v-if="!pelatihanTerpilih && sedangMemuat" class="pesan-status">
  Memuat data pelatihan...
</div>

<div v-else-if="!pelatihanTerpilih && pesanError" class="pesan-status pesan-error">
  {{ pesanError }}
</div>

<div v-else-if="!pelatihanTerpilih && daftarPelatihan.length === 0" class="pesan-status">
  Belum ada pelatihan yang tersedia.
</div>

<div v-else-if="!pelatihanTerpilih" class="pelatihan-grid">
  <article
  v-for="pelatihan in pelatihanBerdasarkanProgram"
  :key="pelatihan.id"
  class="pelatihan-card"
  @click="bukaDetailPelatihan(pelatihan)"
>
    <h3>{{ pelatihan.nama_pelatihan }}</h3>

    <p class="pelatihan-info">
      {{ pelatihan.nama_program }}
      · {{ pelatihan.negara_tujuan }}
    </p>

    <div class="lembaga-info">
      <div class="lembaga-label">
        <Building2 :size="15"/>
      <span>Lembaga Penyelenggara</span>
      </div>

      <strong>
        {{ pelatihan.nama_lembaga_penyelenggara || 'Belum dicantumkan'}}
      </strong>
    </div>

    <div class="jumlah-peserta">
      <Users :size="20" />
      <strong>{{ pelatihan.jumlah_peserta }}</strong>
      <span>Peserta</span>
    </div>
  </article>
</div>
    </section>

  </template>
    <!-- PROGRESS SMK GO GLOBAL -->
<section class="progress-section">
  <h2>Progress SMK Go Global</h2>

  <p class="section-description">
    Pantau perkembangan peserta dalam setiap tahapan penempatan kerja.
  </p>

  <!-- FILTER PROGRESS -->
<div class="progress-filter">

  <!-- Filter Tahun Program -->
  <div class="filter-group">
    <label for="tahun-progress">Tahun Program</label>
    <select
      id="tahun-progress"
      v-model="tahunProgressTerpilih"
      @change="ubahTahunProgress"
    >
      <option
        v-for="tahun in daftarTahunProgress"
        :key="tahun"
        :value="tahun"
      >
        {{ tahun }}
      </option>
    </select>
  </div>

  <!-- Filter Bulan -->
  <div class="filter-group">
    <label for="bulan-progress">Bulan</label>
    <select
      id="bulan-progress"
      v-model="bulanProgressTerpilih"
      @change="ambilDataProgressBulanan"
    >
      <option
        v-for="bulan in daftarBulanProgress"
        :key="bulan.nilai"
        :value="bulan.nilai"
      >
        {{ bulan.nama }}
      </option>
    </select>
  </div>

  <!-- Filter Pelatihan -->
  <div class="filter-group">
    <label for="pelatihan-progress">Pelatihan</label>
    <select
      id="pelatihan-progress"
      v-model="pelatihanProgressTerpilih"
      @change="ambilDataProgressBulanan"
    >
      <option
        v-for="pelatihan in daftarPelatihan.filter(
          item => Number(item.tahun_program) === Number(tahunProgressTerpilih)
        )"
        :key="pelatihan.id"
        :value="pelatihan.id"
      >
        {{ pelatihan.nama_pelatihan }}
      </option>
    </select>
  </div>
</div>

<!-- PERKEMBANGAN BULANAN -->
<div class="progress-content">

  <div class="progress-subtitle">
    <h3>Perkembangan Bulanan</h3>
    <p>
      Jumlah peserta yang memasuki tahapan penempatan pada bulan terpilih.
    </p>
  </div>

  <div v-if="sedangMemuatProgress" class="progress-loading">
    Memuat data progress...
  </div>

  <div
    v-else-if="pesanErrorProgress"
    class="progress-empty"
  >
    {{ pesanErrorProgress }}
  </div>

  <div
    v-else
    class="progress-monthly-grid"
  >
    <div class="progress-monthly-item">
      <span>Siap Penempatan</span>
      <strong>
        {{
          dataProgressBulanan.rekap_bulanan.reduce(
            (total, item) =>
              total + Number(item.jumlah_masuk_siap_penempatan || 0),
            0
          )
        }}
      </strong>
      <small>Peserta</small>
    </div>

    <div class="progress-monthly-item">
      <span>Proses Penempatan</span>
      <strong>
        {{
          dataProgressBulanan.rekap_bulanan.reduce(
            (total, item) =>
              total + Number(item.jumlah_masuk_proses_penempatan || 0),
            0
          )
        }}
      </strong>
      <small>Peserta</small>
    </div>

    <div class="progress-monthly-item">
      <span>Sudah Ditempatkan</span>
      <strong>
        {{
          dataProgressBulanan.rekap_bulanan.reduce(
            (total, item) =>
              total + Number(item.jumlah_sudah_ditempatkan || 0),
            0
          )
        }}
      </strong>
      <small>Peserta</small>
    </div>
  </div>

</div>

<!-- KONDISI PESERTA -->
<div class="progress-content">

  <div class="progress-subtitle">
    <h3>Kondisi Peserta</h3>
    <p>
      Jumlah peserta yang tercatat pada bulan terpilih.
    </p>
  </div>

  <div
    v-if="sedangMemuatProgress"
    class="progress-loading"
  >
    Memuat grafik kondisi peserta...
  </div>

  <div
    v-else-if="pesanErrorProgress"
    class="progress-empty"
  >
    {{ pesanErrorProgress }}
  </div>

  <div
    v-else-if="dataProgressBulanan.snapshot_bulanan.length === 0"
    class="progress-empty"
  >
    Belum ada data kondisi peserta untuk periode ini.
  </div>

<div v-else class="progress-chart-container">

  <!-- INFORMASI PELATIHAN -->
  <div
    v-if="pelatihanProgressDipilih"
    class="progress-training-info"
  >
    <div class="training-info-item">
      <span>Nama Pelatihan</span>
      <strong>
        {{ pelatihanProgressDipilih.nama_pelatihan }}
      </strong>
    </div>

    <div class="training-info-item">
      <span>Negara Penempatan</span>
      <strong>
        <Globe2 :size="15" />
        {{ pelatihanProgressDipilih.negara_tujuan || 'Belum dicantumkan' }}
      </strong>
    </div>
  </div>

  <!-- GRAFIK KONDISI PESERTA -->
  <div class="progress-chart-wrapper">
    <Bar
      :data="kondisiPesertaChartData"
      :options="kondisiPesertaChartOptions"
    />
  </div>

</div>

</div>

</section>

  </main>
</template>

<style scoped>
.smk-public-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px 40px;
  color: #263445;
}

/* HERO SMK GO GLOBAL */
.smk-hero {
  width: 100vw;
  min-height: 420px;
  position: relative;
  left: 50%;
  margin-left: -50vw;
  margin-bottom: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 75px 24px;
  background: #172B4D;
  color: #FFFFFF;
  box-sizing: border-box;
  text-align: center;
  overflow: hidden;
}

.smk-hero-content {
  position: relative;
  z-index: 1;
  width: 100%;
  max-width: 900px;
  margin: 0 auto;
  text-align: center;
}

.smk-hero .hero-label {
  display: inline-block;
  margin: 0 0 18px;
  color: #E5C477;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 3px;
}

.smk-hero h1 {
  margin: 0 0 20px;
  color: #FFFFFF;
  font-size: clamp(32px, 5vw, 52px);
  font-weight: 800;
  line-height: 1.2;
}

.smk-hero .hero-description {
  max-width: 680px;
  margin: 0 auto;
  color: #E4E8EF;
  font-size: 15px;
  line-height: 1.8;
}


/* JUDUL DAFTAR PELATIHAN */
.pelatihan-section h2 {
  margin-bottom: 10px;
  color: #142d4e;
  font-size: 25px;
  font-weight: 700;
}

.section-description {
  margin-bottom: 25px;
  color: #64748b;
  font-size: 14px;
  line-height: 1.7;
}

/* PILIHAN PROGRAM */
.program-selector {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 30px;
}

.program-button {
  padding: 11px 20px;
  color: #142d4e;
  background: #ffffff;
  border: 1px solid #dce3eb;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.program-button:hover {
  color: #142d4e;
  background: #fff8e8;
  border-color: #d8b45a;
}

.program-button.program-aktif {
  color: #ffffff;
  background: #142d4e;
  border-color: #142d4e;
  box-shadow: 0 3px 8px rgba(20, 45, 78, 0.15);
}

/* PILIHAN PROGRAM */
.program-selector {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-bottom: 28px;
}

.program-button {
  padding: 10px 20px;
  color: #17365d;
  background: #ffffff;
  border: 1px solid #dce3eb;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.program-button:hover {
  border-color: #d4ad55;
  background: #fffaf0;
}

.program-button.program-aktif {
  color: #ffffff;
  background: #17365d;
  border-color: #17365d;
}

/* DETAIL PELATIHAN */
.detail-pelatihan {
  margin-top: 24px;
}

/* TOMBOL KEMBALI */
.tombol-kembali {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  margin-bottom: 18px;
  padding: 9px 15px;
  color: #142d4e;
  background: #ffffff;
  border: 1px solid #d8e0e8;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.tombol-kembali:hover {
  color: #ffffff;
  background: #142d4e;
  border-color: #142d4e;
}

.tombol-kembali svg {
  flex-shrink: 0;
}

/* INFORMASI DETAIL PELATIHAN */
.detail-header {
  max-width: 450px;
  box-sizing: border-box;
  padding: 18px 20px;
  margin-bottom: 26px;
  background: #f8f6ef;
  border: 1px solid #ebe7dc;
  border-radius: 10px;
}

.detail-header h2 {
  margin: 0 0 5px;
  color: #142d4e;
  font-size: 19px;
  font-weight: 700;
}

.detail-header p {
  margin: 0 0 14px;
  color: #64748b;
  font-size: 12px;
  line-height: 1.5;
}

.detail-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding-top: 11px;
  border-top: 1px solid #e8e3d7;
}

.detail-lembaga {
  display: flex;
  flex-direction: column;
  gap: 7px;
}

.detail-lembaga span {
  color: #7b8490;
  font-size: 11px;
}

.detail-lembaga strong {
  color: #334155;
  font-size: 13px;
  font-weight: 600;
}

.detail-jumlah {
  color: #64748b;
  font-size: 12px;
  white-space: nowrap;
}

.detail-jumlah span {
  color: #142d4e;
  font-size: 15px;
  font-weight: 700;
}

/* Tampilan layar kecil */
@media (max-width: 600px) {
  .detail-header {
    width: 100%;
    max-width: 100%;
    padding: 16px;
  }

  .detail-meta {
    align-items: flex-start;
  }
}

/* HEADER DAFTAR PESERTA */
.daftar-peserta-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 18px;
  margin-bottom: 20px;
}

.daftar-peserta-header h3 {
  margin: 0;
  color: #142d4e;
  font-size: 19px;
  font-weight: 700;
}

.daftar-peserta-header input {
  width: 280px;
  padding: 11px 14px;
  color: #263445;
  background: #ffffff;
  border: 1px solid #dce3eb;
  border-radius: 8px;
  font-size: 13px;
  outline: none;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.daftar-peserta-header input:focus {
  border-color: #d8b45a;
  box-shadow: 0 0 0 3px rgba(216, 180, 90, 0.15);
}

.daftar-peserta-header input::placeholder {
  color: #94a3b8;
}

/* TABEL PESERTA */
.tabel-peserta-wrapper {
  width: 100%;
  overflow-x: auto;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
}

.tabel-peserta {
  width: 100%;
  min-width: 850px;
  border-collapse: collapse;
}

.tabel-peserta th,
.tabel-peserta td {
  padding: 14px 16px;
  border-bottom: 1px solid #e2e8f0;
  text-align: left;
  font-size: 13px;
}

.tabel-peserta th {
  color: #17365d;
  background: #f1f5f9;
  font-weight: 700;
}

.tabel-peserta tbody tr:hover {
  background: #f8fafc;
}

.peserta-kosong {
  padding: 30px !important;
  color: #64748b;
  text-align: center !important;
}

/* PAGINATION PESERTA */
.pagination-peserta {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  margin-top: 20px;
}

.pagination-tombol {
  display: flex;
  align-items: center;
  gap: 8px;
}

.pagination-tombol .pagination-icon {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 36px;
  height: 36px;
  padding: 0;
  color: #ffffff;
  background: #142d4e;
  border: 1px solid #142d4e;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.pagination-tombol .pagination-icon:not(:disabled):hover {
  color: #142d4e;
  background: #d8b45a;
  border-color: #d8b45a;
}

.pagination-tombol .pagination-icon:disabled {
  color: #94a3b8;
  background: #f1f5f9;
  border-color: #e2e8f0;
  cursor: not-allowed;
}

/* GRID KARTU PELATIHAN */
.pelatihan-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 22px;
}

/* KARTU PELATIHAN */
.pelatihan-card {
  position: relative;
  padding: 25px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-top: 4px solid #d8b45a;
  border-radius: 12px;
  box-shadow: 0 4px 14px rgba(20, 45, 78, 0.06);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.pelatihan-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 9px 22px rgba(20, 45, 78, 0.12);
}

.pelatihan-card h3 {
  margin: 0 0 14px;
  color: #142d4e;
  font-size: 18px;
  font-weight: 700;
  line-height: 1.5;
}

.pelatihan-info {
  margin: 0 0 22px;
  color: #64748b;
  font-size: 13px;
  line-height: 1.8;
}

/* JUMLAH PESERTA */
.jumlah-peserta {
  display: flex;
  align-items: baseline;
  gap: 8px;
  padding-top: 16px;
  border-top: 1px solid #e8edf3;
  color: #142d4e;
}

.jumlah-peserta strong {
  color: #142d4e;
  font-size: 27px;
  font-weight: 700;
}

.jumlah-peserta span {
  color: #64748b;
  font-size: 13px;
}

/* PESAN STATUS */
.pesan-status {
  padding: 24px;
  color: #64748b;
  text-align: center;
  background: #f8fafc;
  border-radius: 8px;
}

.pesan-error {
  color: #b42318;
  background: #fef3f2;
}

/* RESPONSIVE */
@media (max-width: 900px) {
  .pelatihan-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 600px) {
  .pelatihan-grid {
    grid-template-columns: 1fr;
  }
}

/* RESPONSIVE DETAIL PESERTA */
@media (max-width: 600px) {
  .detail-header {
    padding: 18px;
  }

  .detail-header h2 {
    font-size: 20px;
  }

  .daftar-peserta-header {
    flex-direction: column;
    align-items: stretch;
  }

  .daftar-peserta-header input {
    width: 100%;
    box-sizing: border-box;
  }

  .pagination-peserta {
    align-items: flex-start;
    flex-direction: column;
  }

  .pagination-tombol {
    width: 100%;
    justify-content: space-between;
    gap: 6px;
  }

  .pagination-tombol button {
    padding: 8px 10px;
    font-size: 12px;
  }
}

.lembaga-info {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 7px;
  margin: 16px 0;
  padding: 13px 15px;
  background: #f8f7f3;
  border-radius: 8px;
}

.lembaga-label {
  display: flex;
  align-items: center;
  gap: 7px;
}

.lembaga-label span {
  font-size: 11px;
  font-weight: 600;
  color: #8b7653;
  text-transform: uppercase;
  letter-spacing: 0.4px;
}

.lembaga-label svg {
  color: #a38650;
  flex-shrink: 0;
}

.lembaga-info strong {
  font-size: 13px;
  font-weight: 600;
  color: #263b55;
  line-height: 1.5;
}

/* Ikon informasi program */
.pelatihan-info {
  display: flex;
  align-items: center;
  gap: 7px;
}

/* Ikon jumlah peserta */
.jumlah-peserta {
  display: flex;
  align-items: center;
  gap: 9px;
}

.jumlah-peserta svg {
  color: #a38650;
  flex-shrink: 0;
}


/* =================================
   PROGRESS SMK GO GLOBAL
================================= */

.progress-section {
  margin-top: 55px;
  padding: 30px;
  background: #f8f7f2;
  border: 1px solid #ebe7dc;
  border-radius: 14px;
}

.progress-section h2 {
  margin: 0 0 10px;
  color: #142d4e;
  font-size: 25px;
  font-weight: 700;
}

.progress-filter {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
  margin: 25px 0 32px;
  padding: 20px;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 10px;
}

.filter-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.filter-group label {
  color: #334155;
  font-size: 13px;
  font-weight: 600;
}

.filter-group select {
  width: 100%;
  padding: 11px 12px;
  color: #263445;
  background: #ffffff;
  border: 1px solid #dce3eb;
  border-radius: 8px;
  font-size: 13px;
  outline: none;
}

.filter-group select:focus {
  border-color: #d8b45a;
  box-shadow: 0 0 0 3px rgba(216, 180, 90, 0.15);
}

/* KONTEN PROGRESS */

.progress-content {
  margin-top: 28px;
}

.progress-subtitle {
  margin-bottom: 16px;
}

.progress-subtitle h3 {
  margin: 0 0 6px;
  color: #17365d;
  font-size: 18px;
  font-weight: 700;
}

.progress-subtitle p {
  margin: 0;
  color: #64748b;
  font-size: 13px;
  line-height: 1.6;
}

.progress-loading,
.progress-empty {
  padding: 24px;
  color: #64748b;
  text-align: center;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
}

/* PERKEMBANGAN BULANAN */

.progress-monthly-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
}

.progress-monthly-item {
  display: flex;
  flex-direction: column;
  gap: 9px;
  padding: 22px;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-left: 4px solid #d8b45a;
  border-radius: 10px;
}

.progress-monthly-item span {
  color: #64748b;
  font-size: 13px;
  font-weight: 600;
}

.progress-monthly-item strong {
  color: #142d4e;
  font-size: 30px;
  font-weight: 700;
}

.progress-monthly-item small {
  color: #94a3b8;
  font-size: 12px;
}

/* KONDISI PESERTA */

.progress-condition {
  display: flex;
  flex-direction: column;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 10px;
  overflow: hidden;
}

.progress-condition-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  padding: 17px 20px;
  border-bottom: 1px solid #edf0f3;
}

.progress-condition-item:last-child {
  border-bottom: none;
}

.progress-condition-item span {
  color: #475569;
  font-size: 13px;
  font-weight: 500;
}

.progress-condition-item strong {
  color: #142d4e;
  font-size: 18px;
  font-weight: 700;
}

/* RESPONSIVE PROGRESS */

@media (max-width: 700px) {
  .progress-section {
    padding: 22px 16px;
    margin-top: 40px;
  }

  .progress-filter {
    grid-template-columns: 1fr;
    padding: 16px;
    gap: 13px;
  }

  .progress-monthly-grid {
    grid-template-columns: 1fr;
    gap: 12px;
  }

  .progress-monthly-item {
    padding: 18px;
  }

  .progress-monthly-item strong {
    font-size: 26px;
  }
}

@media (max-width: 400px) {
  .progress-condition-item {
    padding: 15px;
  }

  .progress-condition-item span {
    font-size: 12px;
  }
}


/* GRAFIK KONDISI PESERTA */
.progress-chart-wrapper {
  position: relative;
  width: 100%;
  height: 280px;
  padding: 20px;
  box-sizing: border-box;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 10px;
}

@media (max-width: 600px) {
  .progress-chart-wrapper {
    height: 300px;
    padding: 12px;
  }
}

/* CONTAINER GRAFIK DAN INFORMASI PELATIHAN */
.progress-chart-container {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

/* INFORMASI PELATIHAN */
.progress-training-info {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  padding: 17px 20px;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-left: 4px solid #d8b45a;
  border-radius: 10px;
}

.training-info-item {
  display: flex;
  flex-direction: column;
  gap: 7px;
  min-width: 0;
}

.training-info-item span {
  color: #94a3b8;
  font-size: 11px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.training-info-item strong {
  display: flex;
  align-items: center;
  gap: 7px;
  color: #17365d;
  font-size: 14px;
  font-weight: 700;
  line-height: 1.5;
}

.training-info-item strong svg {
  flex-shrink: 0;
  color: #b18b3d;
}

@media (max-width: 600px) {
  .progress-training-info {
    grid-template-columns: 1fr;
    gap: 13px;
    padding: 16px;
  }
}


/* =================================
   INFORMASI PENDAFTARAN PELATIHAN CPMI
================================= */

.informasi-pendaftaran-section {
  margin: 45px 0 55px;
}

.informasi-pendaftaran-section .header-konten {
  margin-bottom: 25px;
}

.informasi-pendaftaran-section .header-konten h2 {
  margin: 0 0 9px;
  color: #142d4e;
  font-size: 25px;
  font-weight: 700;
}

.informasi-pendaftaran-section .header-konten p {
  max-width: 700px;
  margin: 0;
  color: #64748b;
  font-size: 14px;
  line-height: 1.7;
}

/* GRID INFORMASI PELATIHAN */
.grid-pelatihan {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 22px;
}

/* KARTU INFORMASI */
.kartu-pelatihan {
  display: flex;
  flex-direction: column;
  min-width: 0;
  overflow: hidden;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  box-shadow: 0 4px 14px rgba(20, 45, 78, 0.06);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.kartu-pelatihan:hover {
  transform: translateY(-4px);
  box-shadow: 0 9px 22px rgba(20, 45, 78, 0.12);
}

.gambar-pelatihan {
  width: 100%;
  height: 190px;
  overflow: hidden;
  background: #f1f5f9;
}

.gambar-pelatihan img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.gambar-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 10px;
  width: 100%;
  height: 100%;
  color: #a38650;
  background: #f8f6ef;
}

.gambar-placeholder span {
  color: #64748b;
  font-size: 13px;
  font-weight: 600;
}

.isi-kartu {
  display: flex;
  flex-direction: column;
  flex: 1;
  padding: 20px;
}

.isi-kartu h3 {
  margin: 0 0 10px;
  color: #142d4e;
  font-size: 17px;
  font-weight: 700;
  line-height: 1.5;
}

.ringkasan {
  display: -webkit-box;
  min-height: 60px;
  margin: 0 0 16px;
  overflow: hidden;
  color: #64748b;
  font-size: 13px;
  line-height: 1.6;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: 3;
}

/* INFORMASI LOKASI DAN TANGGAL */
.info-program {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 18px;
}

.info-program span {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  color: #64748b;
  font-size: 12px;
  line-height: 1.5;
}

.info-program svg {
  flex-shrink: 0;
  color: #a38650;
}

/* STATUS DAN TOMBOL DETAIL */
.aksi-program {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: auto;
  padding-top: 15px;
  border-top: 1px solid #edf0f3;
}

.status-program {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 7px 10px;
  color: #85651f;
  background: #fff8e8;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 600;
}

.tombol-detail {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 9px 12px;
  color: #ffffff;
  background: #17365d;
  border: 1px solid #17365d;
  border-radius: 7px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.tombol-detail:hover {
  color: #142d4e;
  background: #e5c477;
  border-color: #e5c477;
}

/* STATUS MEMUAT, KOSONG, DAN ERROR */
.status-data {
  padding: 28px 20px;
  color: #64748b;
  text-align: center;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  font-size: 13px;
}

.status-data.error {
  color: #b42318;
  background: #fef3f2;
  border-color: #fecdca;
}

/* =================================
   MODAL DETAIL INFORMASI PELATIHAN
================================= */

.overlay-modal {
  position: fixed;
  inset: 0;
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  background: rgba(15, 23, 42, 0.65);
  overflow-y: auto;
}

.modal-detail {
  position: relative;
  width: 100%;
  max-width: 650px;
  max-height: 90vh;
  padding: 30px;
  overflow-y: auto;
  background: #ffffff;
  border-radius: 14px;
  box-shadow: 0 15px 45px rgba(0, 0, 0, 0.2);
}

.tombol-tutup {
  position: absolute;
  top: 17px;
  right: 17px;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 35px;
  height: 35px;
  padding: 0;
  color: #64748b;
  background: #f1f5f9;
  border: none;
  border-radius: 50%;
  cursor: pointer;
  transition: all 0.2s ease;
}

.tombol-tutup:hover {
  color: #ffffff;
  background: #17365d;
}

.modal-header {
  padding-right: 35px;
  margin-bottom: 22px;
}

.label-modal {
  display: inline-block;
  margin-bottom: 10px;
  color: #a38650;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 1.2px;
}

.modal-header h2 {
  margin: 0;
  color: #142d4e;
  font-size: 23px;
  font-weight: 700;
  line-height: 1.4;
}

/* DETAIL TANGGAL DAN LOKASI */
.detail-info {
  display: flex;
  flex-direction: column;
  gap: 12px;
  padding: 17px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 9px;
}

.detail-info div {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  color: #475569;
  font-size: 13px;
  line-height: 1.5;
}

.detail-info svg {
  flex-shrink: 0;
  color: #a38650;
}

/* STATUS PENDAFTARAN MODAL */
.status-modal {
  display: inline-flex;
  margin: 17px 0;
  padding: 8px 13px;
  color: #85651f;
  background: #fff8e8;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 700;
}

/* ISI DETAIL */
.isi-detail {
  padding-top: 5px;
}

.isi-detail h3 {
  margin: 17px 0 7px;
  color: #142d4e;
  font-size: 15px;
  font-weight: 700;
}

.isi-detail p {
  margin: 0;
  color: #64748b;
  font-size: 13px;
  line-height: 1.8;
  white-space: pre-line;
}

.teks-deskripsi {
  white-space: pre-line;
}

/* TOMBOL INFORMASI RESMI DAN PENDAFTARAN */
.aksi-modal-pendaftaran {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 25px;
  padding-top: 20px;
  border-top: 1px solid #e2e8f0;
}

.tombol-informasi-resmi,
.tombol-daftar {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 11px 17px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  text-decoration: none;
  transition: all 0.2s ease;
}

.tombol-informasi-resmi {
  color: #17365d;
  background: #ffffff;
  border: 1px solid #17365d;
}

.tombol-informasi-resmi:hover {
  color: #ffffff;
  background: #17365d;
}

.tombol-daftar {
  color: #ffffff;
  background: #17365d;
  border: 1px solid #17365d;
}

.tombol-daftar:hover {
  color: #142d4e;
  background: #e5c477;
  border-color: #e5c477;
}

/* RESPONSIVE INFORMASI PENDAFTARAN */
@media (max-width: 900px) {
  .grid-pelatihan {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 600px) {
  .informasi-pendaftaran-section {
    margin: 35px 0 40px;
  }

  .informasi-pendaftaran-section .header-konten h2 {
    font-size: 21px;
  }

  .grid-pelatihan {
    grid-template-columns: 1fr;
    gap: 17px;
  }

  .gambar-pelatihan {
    height: 200px;
  }

  .isi-kartu {
    padding: 17px;
  }

  .aksi-program {
    align-items: flex-start;
  }

  .overlay-modal {
    align-items: flex-start;
    padding: 12px;
  }

  .modal-detail {
    max-height: 94vh;
    padding: 23px 18px;
    margin: auto 0;
  }

  .modal-header h2 {
    font-size: 20px;
  }

  .aksi-modal-pendaftaran {
    flex-direction: column;
  }

  .tombol-informasi-resmi,
  .tombol-daftar {
    width: 100%;
    box-sizing: border-box;
  }
}



/* =================================
   NAVIGASI TAB SMK GO GLOBAL
================================= */

.smk-tab-navigation {
  display: flex;
  align-items: center;
  gap: 10px;
  margin: 0 0 28px;
  padding: 7px;
  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
}

.smk-tab-navigation button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 9px;
  flex: 1;
  padding: 13px 18px;
  color: #64748b;
  background: transparent;
  border: 1px solid transparent;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.smk-tab-navigation button:hover {
  color: #17365d;
  background: #ffffff;
}

.smk-tab-navigation button.tab-aktif {
  color: #ffffff;
  background: #17365d;
  border-color: #17365d;
  box-shadow: 0 3px 8px rgba(20, 45, 78, 0.15);
}

.smk-tab-navigation button.tab-aktif svg {
  color: #e5c477;
}

@media (max-width: 600px) {
  .smk-tab-navigation {
    gap: 6px;
    padding: 5px;
  }

  .smk-tab-navigation button {
    flex-direction: column;
    gap: 6px;
    padding: 11px 6px;
    font-size: 11px;
    text-align: center;
  }
}


/* =================================
   FILTER INFORMASI PENDAFTARAN
================================= */

.filter-informasi-pelatihan {
  display: grid;
  grid-template-columns: 1.5fr 1fr 1fr auto;
  align-items: end;
  gap: 14px;
  margin-bottom: 25px;
  padding: 20px;
  background: #f8f7f2;
  border: 1px solid #ebe7dc;
  border-radius: 10px;
}

.filter-informasi-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 0;
}

.filter-informasi-group label {
  color: #334155;
  font-size: 12px;
  font-weight: 600;
}

.filter-informasi-group input,
.filter-informasi-group select {
  width: 100%;
  min-width: 0;
  height: 42px;
  box-sizing: border-box;
  padding: 10px 12px;
  color: #263445;
  background: #ffffff;
  border: 1px solid #dce3eb;
  border-radius: 8px;
  font-family: inherit;
  font-size: 13px;
  outline: none;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.filter-informasi-group input:focus,
.filter-informasi-group select:focus {
  border-color: #d8b45a;
  box-shadow: 0 0 0 3px rgba(216, 180, 90, 0.15);
}

.filter-informasi-group input::placeholder {
  color: #94a3b8;
}

/* INPUT PENCARIAN */
.input-pencarian-pelatihan {
  position: relative;
  display: flex;
  align-items: center;
}

.input-pencarian-pelatihan svg {
  position: absolute;
  left: 12px;
  color: #94a3b8;
  pointer-events: none;
}

.input-pencarian-pelatihan input {
  padding-left: 38px;
}

/* TOMBOL RESET */
.tombol-reset-filter {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  height: 42px;
  padding: 0 15px;
  color: #17365d;
  background: #ffffff;
  border: 1px solid #dce3eb;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.tombol-reset-filter:hover {
  color: #ffffff;
  background: #17365d;
  border-color: #17365d;
}

/* RESPONSIVE FILTER */
@media (max-width: 900px) {
  .filter-informasi-pelatihan {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .tombol-reset-filter {
    width: fit-content;
  }
}

@media (max-width: 600px) {
  .filter-informasi-pelatihan {
    grid-template-columns: 1fr;
    gap: 13px;
    padding: 16px;
  }

  .tombol-reset-filter {
    width: 100%;
  }
}


</style>