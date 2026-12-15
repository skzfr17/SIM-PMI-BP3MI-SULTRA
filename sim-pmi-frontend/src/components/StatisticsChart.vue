
<script setup>
import { ref, computed } from 'vue'

import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js'

import { Line } from 'vue-chartjs'

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
)

// Menerima data dari HomeView
const props = defineProps({
  records: {
    type: Array,
    required: true,
  },
  selectedYear: {
    type: String,
    required: true,
  },
})

// Kategori grafik
const selectedCategory = ref('penempatan')

const statisticsData = {
  penempatan: {
    label: 'Penempatan',
    color: '#315B91',
  },
  pemulangan: {
    label: 'Pemulangan',
    color: '#B8323C',
  },
  pengaduan: {
    label: 'Pengaduan',
    color: '#C9A34A',
  },
}

// Daftar bulan
const months = [
  'Januari', 'Februari', 'Maret', 'April',
  'Mei', 'Juni', 'Juli', 'Agustus',
  'September', 'Oktober', 'November', 'Desember',
]

// Data grafik berdasarkan kategori dan filter
const chartData = computed(() => {
  const selected = statisticsData[selectedCategory.value]

  const labels =
    props.selectedYear === 'Semua Tahun'
      ? [...new Set(props.records.map((item) => item.year))]
      : months

  const values = labels.map((label) => {
    const matchingRecords = props.records.filter((item) => {
      if (props.selectedYear === 'Semua Tahun') {
        return item.year === label
      }

      return item.month === label
    })

    return matchingRecords.reduce(
      (total, item) => total + item[selectedCategory.value],
      0
    )
  })

  return {
    labels,
    datasets: [
      {
        label: selected.label,
        backgroundColor: selected.color,
        borderColor: selected.color,
        pointBackgroundColor: selected.color,
        data: values,
        tension: 0.3,
        fill: false,
      },
    ],
  }
})

// Pengaturan grafik
const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,

  plugins: {
    legend: {
      position: 'top',
    },
  },

  scales: {
    y: {
      beginAtZero: true,
    },
  },
}
</script>

<template>
  <section class="chart-section">
    <div class="chart-heading">
      <div>
        <p class="chart-label">VISUALISASI DATA</p>
        <h2>Statistik Pekerja Migran Indonesia</h2>
        <span>
          Perkembangan data berdasarkan tahun dan wilayah yang dipilih.
        </span>
      </div>
    </div>

    <!-- Pilihan kategori -->
    <div class="category-filter">
      <button
        v-for="(item, key) in statisticsData"
        :key="key"
        type="button"
        :class="{ active: selectedCategory === key }"
        @click="selectedCategory = key"
      >
        {{ item.label }}
      </button>
    </div>

    <!-- Grafik -->
    <div class="chart-container">
      <Line
        :key="selectedCategory + selectedYear + records.length"
        :data="chartData"
        :options="chartOptions"
      />
    </div>
  </section>
</template>

<style scoped>
.chart-section {
  background: white;
  border: 1px solid #e8edf2;
  border-radius: 10px;
  padding: 28px;
  margin-top: 35px;
}

.chart-heading {
  margin-bottom: 25px;
}

.chart-label {
  color: #14765b;
  font-size: 12px;
  font-weight: bold;
  letter-spacing: 1.5px;
  margin-bottom: 10px;
}

.chart-heading h2 {
  font-size: 22px;
  margin-bottom: 8px;
}

.chart-heading span {
  color: #718096;
  font-size: 14px;
}

.category-filter {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 25px;
}

.category-filter button {
  padding: 10px 18px;
  border: 1px solid #e2e8f0;
  background: white;
  color: #526174;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  transition: 0.2s;
}

.category-filter button:hover {
  border-color: #14765b;
}

.category-filter button.active {
  background: #14765b;
  color: white;
  border-color: #14765b;
}

.chart-container {
  position: relative;
  height: 350px;
}

@media (max-width: 768px) {
  .chart-section {
    padding: 18px;
  }

  .chart-container {
    height: 280px;
  }
}
</style>
