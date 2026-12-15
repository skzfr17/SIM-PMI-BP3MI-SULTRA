
<script setup>
import { ref, onMounted, onBeforeUnmount, watch, nextTick } from 'vue'
import * as echarts from 'echarts'
import api from '../services/api'

// Data informasi PMI
const daftarTahun = ref([])
const tahunDipilih = ref('')
const jenisInformasi = ref('penempatan')
const dataAlurPMI = ref([])
const totalPMI = ref(0)

// Referensi diagram
const diagramSankey = ref(null)
let chartInstance = null

// Status halaman
const loadingTahun = ref(false)
const loadingAlur = ref(false)
const errorMessage = ref('')
const errorAlur = ref('')

// Mengambil daftar tahun
const ambilDaftarTahun = async () => {
  loadingTahun.value = true
  errorMessage.value = ''

  try {
    const response = await api.get('pmi/tahun/')

    daftarTahun.value = response.data.tahun || []

    if (daftarTahun.value.length > 0) {
      tahunDipilih.value = daftarTahun.value[0]
    }
  } catch (error) {
    console.error('Gagal mengambil daftar tahun PMI:', error)
    errorMessage.value = 'Daftar tahun informasi PMI belum dapat dimuat.'
  } finally {
    loadingTahun.value = false
  }
}

// Mengambil data penempatan atau pemulangan
const ambilDataAlur = async () => {
  if (!tahunDipilih.value) return

  loadingAlur.value = true
  errorAlur.value = ''

  try {
    const response = await api.get('pmi/informasi/', {
      params: {
        jenis: jenisInformasi.value,
        tahun: tahunDipilih.value,
      },
    })

    dataAlurPMI.value = response.data.flow || []
    totalPMI.value = response.data.total || 0

    await tampilkanDiagramSankey()
  } catch (error) {
    console.error('Gagal mengambil informasi PMI:', error)

    errorAlur.value = 'Data informasi PMI belum dapat dimuat.'
    dataAlurPMI.value = []
    totalPMI.value = 0

    await tampilkanDiagramSankey()
  } finally {
    loadingAlur.value = false
  }
}

// Membuat diagram persebaran PMI


// Membuat diagram alur PMI vertikal
const tampilkanDiagramSankey = async () => {
  await nextTick()

  if (!diagramSankey.value) return

  if (!chartInstance) {
    chartInstance = echarts.init(diagramSankey.value)
  }

  if (!dataAlurPMI.value.length) {
    chartInstance.clear()
    return
  }

  const lebar = diagramSankey.value.clientWidth
  const tinggi = diagramSankey.value.clientHeight

  // Mengambil daftar negara tujuan
  const daftarNegara = [
    ...new Set(dataAlurPMI.value.map(item => item.target))
  ]

  // Mengurutkan daerah berdasarkan kecenderungan negara tujuan
  const urutanNegara = new Map(
    daftarNegara.map((nama, index) => [nama, index])
  )

  const daftarKota = [
    ...new Set(dataAlurPMI.value.map(item => item.source))
  ].sort((a, b) => {
    const hitungRataRataTujuan = (kota) => {
      const hubungan = dataAlurPMI.value.filter(
        item => item.source === kota
      )

      const total = hubungan.reduce(
        (sum, item) => sum + item.value,
        0
      )

      if (!total) return 0

      return hubungan.reduce(
        (sum, item) =>
          sum + urutanNegara.get(item.target) * item.value,
        0
      ) / total
    }

    return hitungRataRataTujuan(a) - hitungRataRataTujuan(b)
  })

  // Mengatur posisi node secara horizontal
  const buatPosisiX = (jumlah) => {
    const margin = 85

    if (jumlah === 1) {
      return [lebar / 2]
    }

    return Array.from(
      { length: jumlah },
      (_, index) =>
        margin + index * ((lebar - margin * 2) / (jumlah - 1))
    )
  }

  const posisiKota = buatPosisiX(daftarKota.length)
  const posisiNegara = buatPosisiX(daftarNegara.length)

  // Mengatur jarak vertikal
  const posisiAtas = 65
  const posisiBawah = tinggi - 65

  // Membuat node daerah asal
  const nodeKota = daftarKota.map((nama, index) => ({
    name: nama,
    x: posisiKota[index],
    y: posisiAtas,
    symbol: 'roundRect',
    symbolSize: [132, 42],
    itemStyle: {
      color: '#EAF0F7',
      borderColor: '#C5D2E2',
      borderWidth: 1
    },
    label: {
      show: true,
      color: '#142D4E',
      fontSize: 12,
      fontWeight: 600
    }
  }))

  // Membuat node negara tujuan
  const nodeNegara = daftarNegara.map((nama, index) => ({
    name: nama,
    x: posisiNegara[index],
    y: posisiBawah,
    symbol: 'roundRect',
    symbolSize: [132, 42],
    itemStyle: {
      color: '#F5EEDC',
      borderColor: '#E5D5A8',
      borderWidth: 1
    },
    label: {
      show: true,
      color: '#142D4E',
      fontSize: 12,
      fontWeight: 600
    }
  }))

  // Membuat garis penghubung berdasarkan jumlah PMI
  const daftarLink = dataAlurPMI.value.map(item => ({
    source: item.source,
    target: item.target,
    value: item.value,
    lineStyle: {
      color: '#B08A3E',
      opacity: 0.55,
      width: Math.min(5, Math.max(1.5, Math.sqrt(item.value) * 1.5)),
      curveness: 0.35
    },
    label: {
      show: true,
      formatter: `${item.value} PMI`,
      color: '#142D4E',
      fontSize: 10,
      backgroundColor: '#FFFFFF',
      padding: [3, 5],
      borderRadius: 4
    }
  }))

  chartInstance.setOption({
    tooltip: {
      trigger: 'item',
      formatter: (params) => {
        if (params.dataType === 'edge') {
          return `${params.data.source} → ${params.data.target}<br/>Jumlah: ${params.data.value} PMI`
        }

        return params.name
      }
    },

    series: [{
      type: 'graph',
      layout: 'none',
      coordinateSystem: null,
      data: [
        ...nodeKota,
        ...nodeNegara
      ],
      links: daftarLink,
      roam: false,
      edgeSymbol: ['none', 'arrow'],
      edgeSymbolSize: 7,
      emphasis: {
        focus: 'adjacency'
      },
      lineStyle: {
        color: '#B08A3E',
        opacity: 0.55,
        curveness: 0.35
      }
    }]
  }, true)

  chartInstance.resize()
}



// Memperbarui diagram ketika filter berubah
watch([tahunDipilih, jenisInformasi], () => {
  if (tahunDipilih.value) {
    ambilDataAlur()
  }
})

// Menyesuaikan ukuran diagram ketika halaman berubah ukuran
const aturUkuranDiagram = () => {
  if (chartInstance) {
    chartInstance.resize()
  }
}

onMounted(() => {
  ambilDaftarTahun()
  window.addEventListener('resize', aturUkuranDiagram)
})

onBeforeUnmount(() => {
  window.removeEventListener('resize', aturUkuranDiagram)

  if (chartInstance) {
    chartInstance.dispose()
    chartInstance = null
  }
})
</script>


<template>
  <main class="informasi-pmi-page">

    <!-- Hero Informasi PMI -->
    <section class="informasi-hero">
      <div class="container">
        <p class="hero-label">DATA DAN INFORMASI</p>

        <h1>
          Informasi
          <span>Pekerja Migran Indonesia</span>
        </h1>

        <p class="hero-description">
          Informasi statistik penempatan dan pemulangan
          Pekerja Migran Indonesia asal Sulawesi Tenggara
        </p>
      </div>
    </section>

    <!-- Konten Informasi PMI -->
    <section class="filter-section">
      <div class="container">

        <!-- Pengantar -->
        <div class="section-heading">
          <p>DATA STATISTIK</p>
          <h2>Informasi PMI</h2>
          <span>
            Pilih tahun untuk melihat informasi penempatan
            dan pemulangan Pekerja Migran Indonesia.
          </span>
        </div>

        <!-- Filter dan Ringkasan Total PMI -->
        <div class="filter-controls">

          <!-- Filter Tahun -->
          <div class="year-filter">
            <label for="tahun-pmi">Pilih Tahun</label>

            <div v-if="loadingTahun" class="filter-message">
              Memuat daftar tahun...
            </div>

            <div v-else-if="errorMessage" class="filter-error">
              {{ errorMessage }}
            </div>

            <div v-else-if="daftarTahun.length === 0" class="filter-message">
              Belum ada data informasi PMI.
            </div>

            <select
              v-else
              id="tahun-pmi"
              v-model="tahunDipilih"
            >
              <option
                v-for="tahun in daftarTahun"
                :key="tahun"
                :value="tahun"
              >
                {{ tahun }}
              </option>
            </select>
          </div>

          <!-- Pilihan Jenis Informasi -->
          <div class="type-filter">
            <label>Jenis Informasi</label>

            <div class="type-options">
              <button
                type="button"
                :class="{ active: jenisInformasi === 'penempatan' }"
                @click="jenisInformasi = 'penempatan'"
              >
                Penempatan PMI
              </button>

              <button
                type="button"
                :class="{ active: jenisInformasi === 'pemulangan' }"
                @click="jenisInformasi = 'pemulangan'"
              >
                Pemulangan PMI
              </button>
            </div>
          </div>

          <!-- Ringkasan Total PMI -->
          <div class="total-pmi-summary">
            <div class="total-pmi-icon">
              <svg
                xmlns="http://www.w3.org/2000/svg"
                width="24"
                height="24"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="1.8"
                stroke-linecap="round"
                stroke-linejoin="round"
              >
                <path d="M16 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2" />
                <circle cx="10" cy="7" r="4" />
                <path d="M20 21v-2a4 4 0 0 0-3-3.87" />
                <path d="M16 3.13a4 4 0 0 1 0 7.75" />
              </svg>
            </div>

            <div class="total-pmi-info">
              <span class="total-pmi-label">
                TOTAL PEKERJA MIGRAN INDONESIA
              </span>
              <strong>{{ totalPMI.toLocaleString('id-ID') }} PMI</strong>
            </div>
          </div>

        </div>

        <!-- Diagram Informasi PMI -->
        <div class="diagram-section">

          <!-- Legenda Diagram -->
          <div class="diagram-legend">
            <div class="legend-item">
              <span class="legend-color legend-city"></span>
              <span>Kabupaten/Kota Asal</span>
            </div>

            <div class="legend-item">
              <span class="legend-color legend-country"></span>
              <span>Negara Penempatan</span>
            </div>

            <div class="legend-item">
              <span class="legend-line"></span>
              <span>Jumlah PMI</span>
            </div>
          </div>

          <!-- Status Diagram -->
          <div v-if="loadingAlur" class="diagram-message">
            Memuat diagram informasi PMI...
          </div>

          <div
            v-else-if="!dataAlurPMI.length && !errorAlur"
            class="diagram-message"
          >
            Belum ada data untuk ditampilkan pada tahun ini.
          </div>

          <div
            v-show="dataAlurPMI.length > 0"
            ref="diagramSankey"
            class="sankey-chart"
          ></div>

        </div>

        <!-- Pesan Kesalahan -->
        <div v-if="errorAlur" class="filter-error">
          {{ errorAlur }}
        </div>

      </div>
    </section>
  </main>
</template>


<style scoped>
/* DASAR HALAMAN */
.informasi-pmi-page {
  color: #263445;
  background: #FFFFFF;
  font-family: Arial, sans-serif;
}

.informasi-pmi-page * {
  box-sizing: border-box;
}

/* HERO */
.informasi-hero {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 360px;
  overflow: hidden;
  background: #172B4D;
  color: #FFFFFF;
  text-align: center;
}

.informasi-hero .container {
  max-width: 950px;
  padding: 70px 24px;
}

.informasi-hero .hero-label {
  margin-bottom: 18px;
  color: #E5C477;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 3px;
}

.informasi-hero h1 {
  margin-bottom: 20px;
  color: #FFFFFF;
  font-size: clamp(32px, 5vw, 52px);
  font-weight: 800;
  line-height: 1.2;
}

.informasi-hero h1 span {
  display: block;
  margin-top: 8px;
  color: #E5C477;
  font-size: 0.82em;
}

.informasi-hero .hero-description {
  max-width: 680px;
  margin: 0 auto;
  color: #E4E8EF;
  font-size: 15px;
  line-height: 1.8;
}

/* BAGIAN KONTEN */
.filter-section {
  padding: 40px 0;
  background: #F8FAFC;
}

/* PENGANTAR */
.section-heading {
  margin-bottom: 28px;
  text-align: center;
}

.section-heading p {
  margin-bottom: 8px;
  color: #B08A3E;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 1.5px;
}

.section-heading h2 {
  margin-bottom: 10px;
  color: #142D4E;
  font-size: 28px;
  font-weight: 700;
}

.section-heading span {
  color: #64748B;
  font-size: 14px;
  line-height: 1.7;
}

/* FILTER DAN RINGKASAN PMI */
.filter-controls {
  display: grid;
  grid-template-columns: 180px minmax(0, 1fr) auto;
  align-items: end;
  gap: 28px;
  padding: 22px 24px;
  margin-bottom: 28px;
  background: #FFFFFF;
  border: 1px solid #E8EDF3;
  border-radius: 12px;
}

/* FILTER TAHUN */
.year-filter,
.type-filter {
  display: flex;
  flex-direction: column;
  gap: 9px;
  min-width: 0;
}

.year-filter label,
.type-filter label {
  color: #263445;
  font-size: 13px;
  font-weight: 600;
}

.year-filter select {
  width: 100%;
  height: 44px;
  padding: 0 14px;
  border: 1px solid #D5DDE7;
  border-radius: 7px;
  background: #FFFFFF;
  color: #263445;
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s ease;
}

.year-filter select:focus {
  border-color: #142D4E;
}

/* PILIHAN JENIS INFORMASI */
.type-filter {
  align-items: flex-start;
}

.type-options {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.type-options button {
  min-height: 44px;
  padding: 0 18px;
  border: 1px solid #D5DDE7;
  border-radius: 7px;
  background: #FFFFFF;
  color: #475569;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.type-options button:hover {
  border-color: #D8B45A;
  color: #142D4E;
  background: #FFFCF5;
}

.type-options button.active {
  border-color: #142D4E;
  background: #142D4E;
  color: #FFFFFF;
}

/* RINGKASAN TOTAL PMI */
.total-pmi-summary {
  display: flex;
  align-items: center;
  justify-self: end;
  gap: 11px;
  margin: 0 28px 0 0;
}

.total-pmi-icon {
  display: flex;
  width: 44px;
  height: 44px;
  flex-shrink: 0;
  align-items: center;
  justify-content: center;
  border-radius: 9px;
  background: #EAF0F7;
  color: #24466B;
}

.total-pmi-info {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.total-pmi-label {
  color: #64748B;
  font-size: 10px;
  font-weight: 600;
  letter-spacing: 0.4px;
}

.total-pmi-info strong {
  color: #142D4E;
  font-size: 23px;
  font-weight: 700;
  line-height: 1.2;
}

/* RESPONSIVE FILTER */
@media (max-width: 768px) {
  .filter-controls {
    grid-template-columns: 1fr;
    gap: 20px;
    padding: 20px;
  }

  .year-filter select {
    max-width: none;
  }

  .total-pmi-summary {
    justify-self: start;
    margin: 0;
  }

}


/* KOTAK DIAGRAM */
.diagram-section {
  width: 100%;
  max-width: 100%;
  margin: 0 auto;
  padding: 22px 24px 16px;
  border: 1px solid #E8EDF3;
  border-radius: 12px;
  background: #FFFFFF;
  box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
}

/* LEGENDA DIAGRAM */
.diagram-legend {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: flex-end;
  gap: 22px;
  padding: 0 4px 16px;
  margin-bottom: 8px;
  border-bottom: 1px solid #F0F2F5;
}

.legend-item {
  display: flex;
  align-items: center;
  gap: 7px;
  color: #64748B;
  font-size: 12px;
  white-space: nowrap;
}

.legend-color {
  width: 13px;
  height: 13px;
  flex-shrink: 0;
  border-radius: 4px;
}

.legend-city {
  border: 1px solid #C5D2E2;
  background: #EAF0F7;
}

.legend-country {
  border: 1px solid #E5D5A8;
  background: #F5EEDC;
}

.legend-line {
  width: 22px;
  height: 3px;
  flex-shrink: 0;
  border-radius: 3px;
  background: #B08A3E;
}


/* PESAN DIAGRAM */
.diagram-message {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 280px;
  padding: 40px 20px;
  color: #64748B;
  background: #FAFBFC;
  border-radius: 8px;
  font-size: 14px;
  text-align: center;
}

/* AREA ECHARTS */
.sankey-chart {
  width: 100%;
  height: 340px;
}

/* PESAN KESALAHAN */
.filter-error {
  margin: 20px auto;
  color: #B42318;
  text-align: center;
  font-size: 14px;
}

/* RESPONSIVE TABLET DAN HP */
@media (max-width: 768px) {
  .filter-controls {
    grid-template-columns: 1fr;
    gap: 18px;
  }

  .year-filter select {
    max-width: none;
  }

  .type-filter {
    align-items: flex-start;
  }

  .total-pmi-summary {
    justify-self: start;
  }

  .total-pmi-info strong {
    font-size: 23px;
  }

  .diagram-legend {
    justify-content: flex-end;
    gap: 14px;
  }
}

/* RESPONSIVE HP KECIL */
@media (max-width: 640px) {
  .informasi-hero {
    min-height: 320px;
  }

  .informasi-hero h1 {
    font-size: 30px;
  }

  .filter-section {
    padding: 32px 0;
  }

  .section-heading {
    margin-bottom: 24px;
    padding: 0 16px;
  }

  .section-heading h2 {
    font-size: 23px;
  }

  .section-heading span {
    font-size: 13px;
  }

  .type-options {
    width: 100%;
  }

  .type-options button {
    flex: 1;
    padding: 11px 8px;
    font-size: 12px;
  }

  .diagram-section {
    padding: 14px 10px 8px;
  }

  .diagram-legend {
    justify-content: flex-end;
    gap: 14px;
  }

  .legend-item {
    font-size: 10px;
  }

  .sankey-chart {
    height: 280px;
  }
}
</style>
