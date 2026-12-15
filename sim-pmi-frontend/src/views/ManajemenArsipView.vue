<script setup>
import { ref } from 'vue'

const tabAktif = ref('daftar-arsip')
</script>

<template>
  <div class="arsip-container">
    <div class="page-header">
      <div>
        <h2>Manajemen Arsip</h2>
        <p>Pengelolaan klasifikasi dan daftar arsip aktif BP3MI Sulawesi Tenggara.</p>
      </div>
    </div>

    <div class="tab-menu">
      <button
        :class="{ active: tabAktif === 'daftar-arsip' }"
        @click="tabAktif = 'daftar-arsip'"
      >
        Daftar Arsip Aktif
      </button>

      <button
        :class="{ active: tabAktif === 'klasifikasi' }"
        @click="tabAktif = 'klasifikasi'"
      >
        Klasifikasi Arsip
      </button>
    </div>

    <div class="content-area">
      <div v-if="tabAktif === 'daftar-arsip'">
        <h3>Daftar Arsip Aktif</h3>
        <p>Data berkas dan item arsip akan ditampilkan di sini.</p>
      </div>

      <div v-else-if="tabAktif === 'klasifikasi'">
        <h3>Klasifikasi Arsip</h3>
        <p>Data klasifikasi arsip akan ditampilkan di sini.</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.arsip-container {
  padding: 24px;
  color: #243247;
}

.page-header {
  margin-bottom: 24px;
}

.page-header h2 {
  margin: 0 0 8px;
  font-size: 24px;
  font-weight: 700;
}

.page-header p {
  margin: 0;
  color: #718096;
  font-size: 14px;
}

.tab-menu {
  display: flex;
  gap: 8px;
  border-bottom: 1px solid #e2e8f0;
  margin-bottom: 24px;
}

.tab-menu button {
  padding: 12px 18px;
  border: none;
  border-bottom: 3px solid transparent;
  background: transparent;
  color: #64748b;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
}

.tab-menu button.active {
  color: #17365d;
  border-bottom-color: #17365d;
}

.content-area {
  min-height: 300px;
  padding: 20px;
  background: #fff;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}

.content-area h3 {
  margin: 0 0 8px;
  font-size: 18px;
}

.content-area p {
  color: #718096;
  font-size: 14px;
}
</style>
