<script setup>

import { routerKey, useRouter } from 'vue-router'

const router = useRouter()

const menuPMI = [
  {
    judul: 'Data Identitas PMI',
    deskripsi: 'Kelola informasi identitas Pekerja Migran Indonesia.',
    icon: 'users',
    route: '/dashboard/identitas-pmi',
  },
  {
    judul: 'Penempatan PMI',
    deskripsi: 'Kelola riwayat negara dan pekerjaan penempatan PMI.',
    icon: 'plane-takeoff',
    route: '/dashboard/penempatan-pmi',
  },
  {
    judul: 'Pemulangan PMI',
    deskripsi: 'Kelola informasi riwayat pemulangan PMI.',
    icon: 'plane-landing',
    route: '/dashboard/pemulangan-pmi',
  },
  {
    judul: 'Pengaduan PMI',
    deskripsi: 'Kelola informasi pengaduan dan status penanganan PMI.',
    icon: 'message-square-warning',
    route: '/dashboard/pengaduan-pmi',
  },
]

const bukaModul = (route) => {
  router.push(route)
}
</script>


<template>
  <div class="pmi-container">

  <nav class="breadcrumb">
    <RouterLink to="/dashboard">Dashboard</RouterLink>
    <span></span>
    <span class="breadcrumb-current">Kelola Data PMI</span>
  </nav>

    <!-- HEADER HALAMAN -->
    <div class="page-header">
      <div>
        <h1>Kelola Data PMI</h1>
        <p>Pengelolaan data Pekerja Migran Indonesia BP3MI Sulawesi Tenggara</p>
      </div>

    </div>

    <!-- DAFTAR MODUL -->
    <div class="pmi-content">
      <div class="section-header">
        <div>
          <h2>Modul Pengelolaan Data PMI</h2>
          <p>Pilih kategori data yang ingin dikelola.</p>
        </div>
      </div>

      <div class="module-grid">
        <div
          v-for="menu in menuPMI"
          :key="menu.route"
          class="module-card"
          @click="bukaModul(menu.route)"
        >

        <div class="module-icon">
  <svg
    v-if="menu.icon === 'users'"
    xmlns="http://www.w3.org/2000/svg"
    width="30"
    height="30"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="1.8"
    stroke-linecap="round"
    stroke-linejoin="round"
  >
    <path d="M16 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
    <circle cx="10" cy="7" r="4"/>
    <path d="M20 21v-2a4 4 0 0 0-3-3.87"/>
    <path d="M16 3.13a4 4 0 0 1 0 7.75"/>
  </svg>

  <svg
    v-else-if="menu.icon === 'plane-takeoff'"
    xmlns="http://www.w3.org/2000/svg"
    width="30"
    height="30"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="1.8"
    stroke-linecap="round"
    stroke-linejoin="round"
  >
    <path d="M2 22h20"/>
    <path d="M6.36 17.4 4 10l3.5 1 3.5-5 2 1-1 5 5 2 3-1 2 2-5 2-7-1-3 1.4Z"/>
  </svg>

  <svg
    v-else-if="menu.icon === 'plane-landing'"
    xmlns="http://www.w3.org/2000/svg"
    width="30"
    height="30"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="1.8"
    stroke-linecap="round"
    stroke-linejoin="round"
  >
    <path d="M2 22h20"/>
    <path d="M3 15 21 9l-2-2-6 1-3-5-2 1 2 6-7 2-2-2-1 1 3 5Z"/>
  </svg>

  <svg
    v-else-if="menu.icon === 'message-square-warning'"
    xmlns="http://www.w3.org/2000/svg"
    width="30"
    height="30"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="1.8"
    stroke-linecap="round"
    stroke-linejoin="round"
  >
    <path d="M21 15a4 4 0 0 1-4 4H7l-4 3V7a4 4 0 0 1 4-4h10a4 4 0 0 1 4 4z"/>
    <path d="M12 8v4"/>
    <path d="M12 16h.01"/>
  </svg>
</div>

          <h3>{{ menu.judul }}</h3>
          <p>{{ menu.deskripsi }}</p>

          <div class="module-link">
            Kelola Data
            <span>→</span>
          </div>
        </div>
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
  padding: 7px 12px;
  border: none;
  border-radius: 4px;
  background: #d6a638;
  color: #263445;
  cursor: pointer;
}

.action-buttons .btn-delete {
  padding: 7px 12px;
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

/* GRID MODUL PMI */
.module-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 22px;
  margin-top: 20px;
}

/* KARTU MODUL */
.module-card {
  padding: 25px;
  background: white;
  border: 1px solid #e0e5eb;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.25s ease;
}

.module-card:hover {
  border-color: #d6a638;
  box-shadow: 0 8px 20px rgba(23, 54, 93, 0.08);
  transform: translateY(-4px);
}

/* IKON MODUL */
.module-icon {
  width: 58px;
  height: 58px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 18px;
  border-radius: 10px;
  background: #fff5df;
  color: #17365d;
}

.module-card h3 {
  margin: 0 0 9px;
  color: #17365d;
  font-size: 17px;
}

.module-card p {
  margin: 0;
  color: #718096;
  font-size: 13px;
  line-height: 1.6;
}

.module-link {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 20px;
  padding-top: 13px;
  border-top: 1px solid #e5e9ef;
  color: #17365d;
  font-size: 13px;
  font-weight: 600;
}

.module-link span {
  color: #c49a35;
  font-size: 19px;
}

/* RESPONSIVE */
@media (max-width: 600px) {
  .module-grid {
    grid-template-columns: 1fr;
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