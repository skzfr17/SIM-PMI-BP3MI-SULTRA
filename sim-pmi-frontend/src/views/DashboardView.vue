<script setup>
import { computed, ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../services/api'

import { Folder, Files, Tags, FileCheck, File } from '@lucide/vue'

const router = useRouter()

const username = sessionStorage.getItem('username') || 'Pengguna'

const roles = computed(() => {
  try {
    return JSON.parse(sessionStorage.getItem('roles') || '[]')
  } catch {
    return []
  }
})

const isAdminArsip = computed(() =>
  roles.value.includes('Admin Arsip')
)

const submenuArsipTerbuka = ref(false)

const statistikArsip = ref({
  tahun: new Date().getFullYear(),
  total_berkas: 0,
  total_item: 0,
  total_klasifikasi: 0,
  total_dokumen_terunggah: 0,
  jumlah_bulan_ini: 0,
  grafik_bulanan: [],
})

const selectedTahun = ref(new Date().getFullYear())
const selectedBulan = ref('')

const loadingStatistikArsip = ref(false)
const errorStatistikArsip = ref('')


const ambilStatistikArsip = async () => {
  if (!isAdminArsip.value) return

  loadingStatistikArsip.value = true
  errorStatistikArsip.value = ''

  try {
    const response = await api.get('admin/arsip/statistik/', {
      params: {
        tahun: selectedTahun.value,
        bulan: selectedBulan.value || undefined,
      }
    })

    statistikArsip.value = response.data
  } catch (error) {
    console.error('Gagal mengambil statistik arsip:', error)
    errorStatistikArsip.value =
      'Data statistik arsip gagal dimuat.'
  } finally {
    loadingStatistikArsip.value = false
  }
}


onMounted(() => {
  ambilStatistikArsip()
})

const menuItems = computed(() => {
  const menus = []

  // Superadmin memiliki akses seluruh modul
  if (roles.value.includes('Superadmin')) {
    return [
      'Kelola Pengguna',
      'Kelola Hak Akses',
      'Pengaturan Sistem',
      'Kelola Berita',
      'Kelola Profil',
      'Kelola Karir',
      'Kelola Tata Cara Menjadi PMI',
      'Kelola SMK Go Global',
      'Kelola Data PMI',
      'Kelola Pelatihan CPMI',
      'Kelola Pemberdayaan PMI Purna',
      'Import dan Export Data',
      'Laporan Data PMI',
      'Kelola Arsip',
    ]
  }

  // Admin Konten dan Informasi
  if (roles.value.includes('Admin Konten dan Informasi')) {
    menus.push(
      'Kelola Berita',
      'Kelola Profil',
      'Kelola Karir',
      'Kelola Tata Cara Menjadi PMI'
    )
  }

  // Admin Data PMI
  if (roles.value.includes('Admin Data PMI')) {
    menus.push(
      'Kelola SMK Go Global',
      'Kelola Data PMI',
      'Kelola Pelatihan CPMI',
      'Kelola Pemberdayaan PMI Purna',
      'Import dan Export Data',
      'Laporan Data PMI'
    )
  }

  if (roles.value.includes('Admin Arsip')) {
    menus.push(
      'Daftar Arsip Aktif',
      'Klasifikasi Arsip'
    )
  }

  return menus
})

const bukaMenu = (menu) => {
  const routes = {
    'Kelola Berita': '/dashboard/berita',
    'Kelola Profil': '/dashboard/profil',
    'Kelola Karir': '/dashboard/karir',
    'Kelola Tata Cara Menjadi PMI': '/dashboard/tata-cara-pmi',
    'Kelola SMK Go Global': '/dashboard/smk-go-global',
    'Kelola Data PMI': '/dashboard/data-pmi',
    'Kelola Pelatihan CPMI': '/dashboard/pelatihan-cpmi',
    'Kelola Pemberdayaan PMI Purna': '/dashboard/pemberdayaan-pmi-purna',
    'Import dan Export Data': '/dashboard/import-export',
    'Laporan Data PMI': '/dashboard/laporan-data-pmi',
    'Kelola Arsip': '/dashboard/arsip',
  }

  if (routes[menu]) {
    router.push(routes[menu])
  }
}

const handleLogout = async () => {
  try {
    await api.post('logout/')
  } catch (error) {
    console.error('Logout API:', error)
  } finally {
    sessionStorage.removeItem('token')
    sessionStorage.removeItem('username')
    sessionStorage.removeItem('roles')

    router.replace('/login')
  }
}
</script>


<template>
  <div class="dashboard-container">

    <!-- Sidebar -->
    <aside class="sidebar">
      <div class="brand">
        <div class="brand-logo">
          <img src="/image/logo-bp3mi.svg" alt="Logo BP3MI" />
        </div>

        <div>
          <h2>SIM PMI</h2>
          <p>Sulawesi Tenggara</p>
        </div>
      </div>

      <div class="sidebar-divider"></div>

      <!-- Menu Utama -->
      <p class="menu-label">MENU UTAMA</p>

      <div class="sidebar-menu">
        <div
          class="sidebar-item active"
          @click="router.push('/dashboard')"
        >
          <span>▦</span>
          {{ isAdminArsip ? 'Dashboard Arsip' : 'Dashboard' }}
        </div>
      </div>

      <!-- Menu Pengelolaan -->
      <p class="menu-label">PENGELOLAAN</p>

      <div class="sidebar-menu">

        <!-- Navigasi Admin Arsip -->
        <template v-if="isAdminArsip">
          <div
            class="sidebar-item clickable"
            @click="router.push('/dashboard/arsip-aktif')"
          >
            <span>›</span>
            Daftar Arsip Aktif
          </div>

          <div
            class="sidebar-item clickable"
            @click="router.push('/dashboard/klasifikasi-arsip')"
          >
            <span>›</span>
            Klasifikasi Arsip
          </div>
        </template>

        <!-- Navigasi role lainnya -->
        <template v-else>
          <div
            v-for="menu in menuItems"
            :key="menu"
            class="sidebar-item clickable"
            @click="bukaMenu(menu)"
          >
            <span>›</span>
            {{ menu }}
          </div>
        </template>

      </div>

      <!-- Footer Sidebar -->
      <div class="sidebar-footer">
        <p>Sistem Informasi</p>
        <strong>BP3MI Sulawesi Tenggara</strong>
      </div>
    </aside>

    <!-- Area Utama -->
    <div class="main-area">

      <!-- Topbar -->
      <header class="topbar">
        <div>
          <h1>
            {{ isAdminArsip ? 'Dashboard Arsip' : 'Dashboard' }}
          </h1>
          <p>Panel Administrasi SIM PMI</p>
        </div>

        <button class="logout-button" @click="handleLogout">
          Logout
        </button>
      </header>

      <!-- Konten Dashboard -->
      <main class="dashboard-content">

        <!-- Sambutan -->
        <section class="welcome-card">
          <div>
            <p class="welcome-label">SELAMAT DATANG</p>
            <h2>{{ username }}</h2>

            <p v-if="isAdminArsip">
              Selamat bekerja. Kelola dan pantau pengarsipan
              dokumen BP3MI Sulawesi Tenggara melalui halaman ini.
            </p>

            <p v-else>
              Selamat bekerja. Silakan pilih modul pengelolaan
              sesuai dengan kewenangan akun Anda.
            </p>
          </div>
        </section>

        <!-- Informasi Akun -->
        <section class="account-section">
          <h3>Informasi Akun</h3>

          <div class="account-card">
            <div>
              <span class="account-label">Username</span>
              <strong>{{ username }}</strong>
            </div>

            <div>
              <span class="account-label">Role Pengguna</span>

              <div class="role-list">
                <span
                  v-for="role in roles"
                  :key="role"
                  class="role-badge"
                >
                  {{ role }}
                </span>

                <span v-if="!roles.length">
                  Belum ada role
                </span>
              </div>
            </div>
          </div>
        </section>

        <!-- Modul Pengelolaan -->

        <!-- Statistik Dashboard Admin Arsip -->
        
        <section v-if="isAdminArsip" class="statistik-section">

          <div class="section-heading">
            <div>
              <h3>Ringkasan Pengarsipan</h3>
              <p>Rekapitulasi data arsip BP3MI Sulawesi Tenggara.</p>
            </div>
            <span class="tahun-statistik">
              Tahun {{ statistikArsip.tahun }}
            </span>
          </div>

          <p v-if="loadingStatistikArsip" class="status-statistik">
            Memuat data statistik...
          </p>

          <p v-else-if="errorStatistikArsip" class="error-statistik">
            {{ errorStatistikArsip }}
          </p>

          <div v-else>
            <div class="statistik-grid">

              <div class="statistik-card">
                <div class="statistik-icon">
                  <Folder :size="22"/>
                </div>
                <div>
                  <span>Total Berkas</span>
                  <h2>{{ statistikArsip.total_berkas }}</h2>
                </div>
              </div>

              <div class="statistik-card">
                <div class="statistik-icon">
                  <Files :size="22" />
                </div>
                <div>
                  <span>Total Item Arsip</span>
                  <h2>{{ statistikArsip.total_item }}</h2>
                </div>
              </div>

              <div class="statistik-card">
                <div class="statistik-icon">
                  <Tags :size="22" />
                </div>
                <span>Klasifikasi Arsip</span>
                <h2>{{ statistikArsip.total_klasifikasi }}</h2>
              </div>

              <div class="statistik-card">
                <div class="statistik-icon">
                  <FileCheck :size="22"/>
                </div>
                <span>Dokumen Terunggah</span>
                <h2>{{ statistikArsip.total_dokumen_terunggah }}</h2>
              </div>

            </div>
            
            <div class="grafik-card">
              <div class="grafik-heading">
                <div class="grafik-info">
                  <h3>Penginputan Arsip Bulanan</h3>
                  <p>Jumlah item arsip yang ditambahkan ke sistem.</p>
                </div>

                <div class="grafik-filter">
                  <div class="filter-item">
                    <label for="filterTahun">Tahun</label>
                    <select
                      id="filterTahun"
                      v-model="selectedTahun"
                      @change="ambilStatistikArsip"
                    >
                    <option
                      v-for="tahun in statistikArsip.tahun_tersedia"
                      :key="tahun"
                      :value="tahun"
                    >
                      {{ tahun }}
                    </option>
                    </select>
                  </div>

                  <div class="filter-item">
                    <label for="filterBulan">Bulan</label>
                    <select
                      id="filterBulan"
                      v-model="selectedBulan"
                      @change="ambilStatistikArsip"
                    >
                      <option value="">Semua Bulan</option>
                      <option value="1">Januari</option>
                      <option value="2">Februari</option>
                      <option value="3">Maret</option>
                      <option value="4">April</option>
                      <option value="5">Mei</option>
                      <option value="6">Juni</option>
                      <option value="7">Juli</option>
                      <option value="8">Agustus</option>
                      <option value="9">September</option>
                      <option value="10">Oktober</option>
                      <option value="11">November</option>
                      <option value="12">Desember</option>
                    </select>
                  </div>
                </div>

                <div class="jumlah-bulan-ini">
                  <span>Bulan ini</span>
                  <strong>{{ statistikArsip.jumlah_bulan_ini }}</strong>
                  <small>Item Arsip</small>
                </div>
              </div>

              <div class="grafik-bulanan">
                <div
                v-for="item in statistikArsip.grafik_bulanan"
                :key="item.bulan"
                class="grafik-kolom"
                :title="`${item.bulan} ${selectedTahun}: ${item.jumlah} item arsip`"
                >
                  <span class="grafik-angka">{{ item.jumlah }}</span>

                  <div class="grafik-area">
                    <div
                      class="grafik-batang"
                      :title="`${item.bulan} ${selectedTahun}: ${item.jumlah} item arsip`"
                      :style="{
                        height: `${item.jumlah === 0
                        ? 0
                        : Math.max(
                          8,
                          (item.jumlah / Math.max(
                            ...statistikArsip.grafik_bulanan.map(
                              data => data.jumlah
                            ),
                            1
                          )) * 100
                        )}%`
                      }"
                    >

                    </div>
                  </div>

                  <span class="grafik-label">
                    {{ item.bulan.substring(0, 3) }}
                  </span>

                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- Modul Pengelolaan untuk Role Lain -->
        <section v-else class="module-section">
          <div class="section-heading">
            <div>
              <h3>Modul Pengelolaan</h3>
              <p>Daftar modul berdasarkan hak akses pengguna.</p>
            </div>

            <span class="module-count">
                {{ menuItems.length }} Modul
            </span>
          </div>

          <div v-if="menuItems.length" class="module-grid">
            <div
              v-for="(menu, index) in menuItems"
              :key="menu"
              class="module-card"
            >
              <div class="module-icon">
              {{ String(index + 1).padStart(2, '0') }}
              </div>

              <h4>{{ menu }}</h4>
              <p>Modul pengelolaan SIM PMI</p>
            </div>
          </div>

          <div v-else class="empty-state">
            Akun ini belum memiliki role yang terdaftar.
          </div>
        </section>
      </main>

      <!-- Footer -->
      <footer class="dashboard-footer">
        © 2026 BP3MI Sulawesi Tenggara
      </footer>

    </div>
  </div>
</template>



<style scoped>
* {
  box-sizing: border-box;
}

.dashboard-container {
  min-height: 100vh;
  display: flex;
  background: #f4f6f9;
  color: #263445;
  font-family: Arial, sans-serif;
}

/* Sidebar */
.sidebar {
  width: 260px;
  min-height: 100vh;
  background: #263445;
  color: white;
  padding: 25px 18px;
  display: flex;
  flex-direction: column;
  flex-shrink: 0;
}

.brand {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 5px 8px 20px;
}

.brand-logo {
  width: 42px;
  height: 42px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  overflow: hidden;
  border-radius: 8px;
  background: white;
}

.brand-logo img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

.brand h2 {
  margin: 0;
  font-size: 20px;
}

.brand p {
  margin: 5px 0 0;
  color: #cbd5e1;
  font-size: 12px;
}

.sidebar-divider {
  height: 1px;
  background: #475569;
  margin: 5px 0 22px;
}

.menu-label {
  color: #aab6c5;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 1px;
  padding: 0 10px;
  margin: 15px 0 10px;
}

.sidebar-menu {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.sidebar-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 10px;
  border-radius: 6px;
  font-size: 13px;
  color: #e2e8f0;
}

.sidebar-item span {
  color: #d4ad55;
  font-size: 18px;
}

.sidebar-item.active {
  background: #3b4c60;
  color: white;
  border-left: 3px solid #d4ad55;
}

.sidebar-item.clickable {
  cursor: pointer;
}

.sidebar-item.clickable:hover {
  background: #3b4c60;
  color: white;
}

.sidebar-footer {
  margin-top: auto;
  padding: 20px 8px 5px;
  border-top: 1px solid #475569;
  font-size: 11px;
  color: #cbd5e1;
}

.sidebar-footer p {
  margin: 0 0 5px;
}

/* Main area */
.main-area {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
}

.topbar {
  min-height: 85px;
  background: white;
  border-bottom: 1px solid #e2e8f0;
  padding: 18px 35px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.topbar h1 {
  font-size: 21px;
  margin: 0 0 5px;
}

.topbar p {
  margin: 0;
  font-size: 13px;
  color: #64748b;
}

.logout-button {
  background: #a92d32;
  color: white;
  border: none;
  border-radius: 6px;
  padding: 10px 18px;
  cursor: pointer;
  font-weight: 600;
}

.logout-button:hover {
  background: #8f2025;
}

.dashboard-content {
  padding: 30px 35px;
  flex: 1;
}

.welcome-card {
  background: #263445;
  color: white;
  padding: 30px;
  border-radius: 10px;
  border-bottom: 4px solid #d4ad55;
  margin-bottom: 30px;
}

.welcome-label {
  color: #e3c578;
  font-size: 11px;
  letter-spacing: 1.5px;
  font-weight: 700;
}

.welcome-card h2 {
  font-size: 25px;
  margin: 10px 0;
}

.welcome-card p:last-child {
  color: #d4dce6;
  font-size: 14px;
  line-height: 1.6;
  margin-bottom: 0;
}

.account-section,
.module-section {
  margin-bottom: 30px;
}

.account-section h3,
.module-section h3 {
  font-size: 17px;
  margin: 0 0 15px;
}

.account-card {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 20px;
  background: white;
  padding: 22px;
  border-radius: 9px;
  border: 1px solid #e2e8f0;
}

.account-label {
  display: block;
  color: #64748b;
  font-size: 12px;
  margin-bottom: 10px;
}

.role-list {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.role-badge {
  background: #fff5df;
  color: #8b6825;
  border: 1px solid #ead7a8;
  border-radius: 20px;
  padding: 6px 11px;
  font-size: 12px;
}

.section-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.section-heading h3 {
  margin-bottom: 5px;
}

.section-heading p {
  color: #64748b;
  font-size: 13px;
  margin: 0;
}

.module-count {
  color: #64748b;
  font-size: 12px;
}

.module-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 16px;
}

.module-card {
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 9px;
  padding: 20px;
  transition: 0.2s;
}

.module-card:hover {
  border-color: #d4ad55;
  transform: translateY(-2px);
}

.module-icon {
  display: inline-flex;
  background: #263445;
  color: #e3c578;
  border-radius: 6px;
  padding: 9px 11px;
  font-size: 12px;
  font-weight: 700;
  margin-bottom: 14px;
}

.module-card h4 {
  font-size: 14px;
  margin: 0 0 8px;
}

.module-card p {
  color: #64748b;
  font-size: 12px;
  margin: 0;
}

.empty-state {
  background: white;
  padding: 25px;
  border-radius: 8px;
  color: #64748b;
}

.dashboard-footer {
  padding: 18px 35px;
  background: white;
  border-top: 1px solid #e2e8f0;
  color: #64748b;
  font-size: 12px;
}

@media (max-width: 800px) {
  .sidebar {
    width: 210px;
  }

  .dashboard-content {
    padding: 22px;
  }
}

@media (max-width: 600px) {
  .dashboard-container {
    flex-direction: column;
  }

  .sidebar {
    width: 100%;
    min-height: auto;
  }

  .sidebar-footer {
    display: none;
  }

  .account-card {
    grid-template-columns: 1fr;
  }

  .topbar {
    padding: 16px 20px;
  }

  .dashboard-content {
    padding: 20px;
  }

  .clickable {
  cursor: pointer;
  }

  .clickable:hover {
  background: #3b4c60;
  color: white;
  }
}

.sidebar-submenu {
  margin-left: 20px;
  padding-left: 12px;
  border-left: 1px solid #64748b;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.sidebar-subitem {
  padding: 10px;
  color: #cbd5e1;
  font-size: 12px;
  border-radius: 5px;
  cursor: pointer;
}

.sidebar-subitem:hover {
  background: #3b4c60;
  color: white;
}

.submenu-arrow {
  margin-left: auto;
}

/* Dashboard Statistik Arsip */
.statistik-section {
  margin-bottom: 30px;
}

.statistik-section .section-heading h3 {
  font-size: 17px;
  margin: 0 0 5px;
}

.statistik-section .section-heading p {
  color: #64748b;
  font-size: 13px;
  margin: 0;
}

.tahun-statistik {
  font-size: 12px;
  font-weight: 600;
  color: #8b6825;
  background: #fff5df;
  padding: 8px 13px;
  border-radius: 6px;
}

.statistik-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 16px;
  margin-bottom: 22px;
}

.statistik-card {
  display: flex;
  align-items: center;
  gap: 15px;
  background: white;
  padding: 22px 18px;
  border: 1px solid #e2e8f0;
  border-radius: 9px;
}

.statistik-icon {
  width: 43px;
  height: 43px;
  flex-shrink: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #263445;
  color: #e3c578;
  border-radius: 8px;
}

.statistik-card span {
  color: #64748b;
  font-size: 12px;
}

.statistik-card h2 {
  margin: 7px 0 0;
  font-size: 25px;
  color: #263445;
}

.grafik-card {
  background: white;
  padding: 25px;
  border: 1px solid #e2e8f0;
  border-radius: 9px;
}


.grafik-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 24px;
  flex-wrap: wrap;
  margin-bottom: 28px;
}

.grafik-info {
  flex: 1;
  min-width: 180px;
}

.grafik-heading h3 {
  margin: 0 0 6px;
  font-size: 16px;
}

.grafik-heading p {
  margin: 0;
  color: #64748b;
  font-size: 12px;
}

.grafik-filter {
  display: flex;
  align-items: flex-end;
  gap: 12px;
}

.filter-item {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.filter-item label {
  font-size: 11px;
  font-weight: 600;
  color: #64748b;
}

.filter-item select {
  min-width: 125px;
  padding: 9px 12px;
  border: 1px solid #dbe2ea;
  border-radius: 6px;
  background: white;
  color: #263445;
  font-size: 12px;
  outline: none;
}

.filter-item select:focus {
  border-color: #c49a42;
}

.jumlah-bulan-ini {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  justify-content: center;
  gap: 5px;
  min-width: 90px;
  padding-left: 20px;
  border-left: 1px solid #e2e8f0;
}

.jumlah-bulan-ini span,
.jumlah-bulan-ini small {
  color: #64748b;
  font-size: 11px;
}

.jumlah-bulan-ini strong {
  color: #263445;
  font-size: 25px;
  line-height: 1.2;
  margin: 0;
}

.grafik-bulanan {
  display: grid;
  grid-template-columns: repeat(12, minmax(0, 1fr));
  gap: 12px;
  min-height: 230px;
  border-bottom: 1px solid #e2e8f0;
}

.grafik-kolom {
  display: flex;
  flex-direction: column;
  align-items: center;
  min-width: 0;
  max-width: 100px;
  width: 100%;
  justify-self: center;
}

.grafik-batang {
  width: 55%;
  min-height: 0;
  background: #263445;
  border-radius: 5px 5px 0 0;
  transition: height 0.3s ease, background 0.2s ease;
  cursor: pointer;
}

.grafik-batang:hover {
  background: #c49a42;
  filter: brightness(1.05);
  transform: scaleX(1.08);
}


.grafik-kolom {
  display: flex;
  flex-direction: column;
  align-items: center;
  min-width: 0;
}

.grafik-angka {
  color: #64748b;
  font-size: 11px;
  margin-bottom: 8px;
}

.grafik-area {
  width: 100%;
  height: 160px;
  display: flex;
  align-items: flex-end;
  justify-content: center;
  border-bottom: 1px dashed #e2e8f0;
}

.grafik-kolom:nth-child(12) .grafik-batang {
  background: #c49a42;
}

.grafik-label {
  margin-top: 10px;
  margin-bottom: 10px;
  color: #64748b;
  font-size: 11px;
}

.status-statistik,
.error-statistik {
  padding: 20px;
  background: white;
  border-radius: 8px;
  color: #64748b;
}

.error-statistik {
  color: #a92d32;
}

@media (max-width: 1000px) {
  .statistik-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 600px) {
  .statistik-grid {
    grid-template-columns: 1fr;
  }

  .grafik-card {
    overflow-x: auto;
  }

  .grafik-bulanan {
    min-width: 600px;
  }

  .grafik-heading {
    align-items: flex-start;
  }
}

</style>
