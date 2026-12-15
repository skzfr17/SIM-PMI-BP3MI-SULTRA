import { createRouter, createWebHistory } from 'vue-router'
import api from '../services/api'

import DashboardView from '../views/DashboardView.vue'
import LoginView from '../views/LoginView.vue'
import HomeView from '../views/HomeView.vue'
import ProfilView from '../views/ProfilView.vue'
import NewsView from '../views/NewsView.vue'
import NewsDetailView from '../views/NewsDetailView.vue'
import ApiTestView from '../views/ApiTestView.vue'
import AdminBeritaView from '../views/AdminBeritaView.vue'
import ManajemenProfilView from '../views/ManajemenProfilView.vue'
import ManajemenSMKGoGlobalView from '../views/ManajemenSMKGoGlobalView.vue'
import SMKGoGlobalView from '../views/SMKGoGlobalView.vue'
import DataPMIView from '../views/DataPMIView.vue'
import IdentitasPMIView from '../views/IdentitasPMIView.vue'
import PenempatanPMIView from '../views/PenempatanPMIView.vue'
import PemulanganPMIView from '../views/PemulanganPMIView.vue'
import PengaduanPMIView from '../views/PengaduanPMIView.vue'
import InformasiPMIView from '../views/InformasiPMIView.vue'
import ManajemenPelatihanCPMIView from '../views/ManajemenPelatihanCPMIView.vue'
import ManajemenPemberdayaanPMIPurnaView from '../views/ManajemenPemberdayaanPMIPurnaView.vue'
import PelatihanCPMIView from '../views/PelatihanCPMIView.vue'
import PemberdayaanPMIPurnaView from '../views/PemberdayaanPMIPurnaView.vue'
import LayananPengaduanView from '../views/LayananPengaduanView.vue'
import KarirAdminView from '../views/KarirAdminView.vue'
import KarirView from '../views/KarirView.vue'
import AdminTataCaraPMI from '../views/AdminTataCaraPMIView.vue'
import TataCaraPMI from '../views/TataCaraPmiView.vue'
import DaftarArsipAktifView from '../views/DaftarArsipAktifView.vue'
import KlasifikasiArsipView from '../views/KlasifikasiArsipView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),

  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
      path: '/login',
      name: 'login',
      component: LoginView,
      meta: { guestOnly: true },
    },
    {
      path: '/dashboard',
      name: 'dashboard',
      component: DashboardView,
      meta: { requiresAuth: true },
    },
    {
      path: '/profil',
      name: 'profil',
      component: ProfilView,
    },
    {
      path: '/berita',
      name: 'berita',
      component: NewsView,
    },
    {
      path: '/berita/:id',
      name: 'berita-detail',
      component: NewsDetailView,
    },
    {
      path: '/uji-api',
      name: 'uji-api',
      component: ApiTestView,
    },
    {
      path: '/dashboard/berita',
      name: 'admin-berita',
      component: AdminBeritaView,
      meta: { requiresAuth: true },
    },

    {
      path: '/dashboard/karir',
      name: 'admin-karir',
      component: KarirAdminView,
      meta: { requiresAuth: true },
    },

    {
      path: '/karir',
      name: 'karir',
      component: KarirView,
    },

    {
      path: '/dashboard/tata-cara-pmi',
      name: 'admin-tata-cara-pmi',
      component: AdminTataCaraPMI,
      meta: {
        requiresAuth: true,
        allowedRoles: ['Superadmin', 'Admin Konten dan Informasi']
      },
    },

    {
      path: '/tata-cara-pmi',
      name: 'tata-cara-pmi',
      component: TataCaraPMI
    },

    {
      path: '/dashboard/profil',
      name: 'admin-profil',
      component: ManajemenProfilView,
      meta: { requiresAuth: true },
    },
    {
      path: '/dashboard/smk-go-global',
      name: 'admin-smk-go-global',
      component: ManajemenSMKGoGlobalView,
      meta: { requiresAuth: true },
    },
    {
      path: '/smk-go-global',
      name: 'smk-go-global',
      component: SMKGoGlobalView,
    },
    {
      path: '/dashboard/data-pmi',
      name: 'admin-data-pmi',
      component: DataPMIView,
      meta: { requiresAuth: true },
    },
    {
      path: '/dashboard/penempatan-pmi',
      name: 'admin-penempatan-pmi',
      component: PenempatanPMIView,
      meta: { requiresAuth: true },
    },
    {
      path: '/dashboard/pemulangan-pmi',
      name: 'admin-pemulangan-pmi',
      component: PemulanganPMIView,
      meta: { requiresAuth: true },
    },
    {
      path: '/dashboard/identitas-pmi',
      name: 'admin-identitas-pmi',
      component: IdentitasPMIView,
      meta: { requiresAuth: true },
    },
    {
      path: '/dashboard/pengaduan-pmi',
      name: 'admin-pengaduan-pmi',
      component: PengaduanPMIView,
      meta: { requiresAuth: true },
    },

    {
      path: '/informasi-pmi',
      name: 'InformasiPMI',
      component: InformasiPMIView,
    },

    {
    path: '/dashboard/pelatihan-cpmi',
    name: 'ManajemenPelatihanCPMI',
    component: ManajemenPelatihanCPMIView,
    meta: { requiresAuth: true }
    },

    {
    path: '/dashboard/pemberdayaan-pmi-purna',
    name: 'ManajemenPemberdayaanPMIPurna',
    component: ManajemenPemberdayaanPMIPurnaView,
    meta: { requiresAuth: true }
  },

  {
    path: '/pelatihan-cpmi',
    name: 'PelatihanCPMI',
    component: PelatihanCPMIView,
  },

  {
    path: '/pemberdayaan-pmi-purna',
    name: 'PemberdayaanPMIPurna',
    component: PemberdayaanPMIPurnaView,
  },

  {
    path: '/layanan-pengaduan',
    name: 'LayananPengaduan',
    component: LayananPengaduanView,
  },

  // HALAMAN ADMIN ARSIP
{
  path: '/dashboard/arsip-aktif',
  name: 'arsip-aktif',
  component: DaftarArsipAktifView,
  meta: {
    requiresAuth: true,
    allowedRoles: ['Superadmin', 'Admin Arsip']
  },
},

{
  path: '/dashboard/klasifikasi-arsip',
  name: 'klasifikasi-arsip',
  component: KlasifikasiArsipView,
  meta: {
    requiresAuth: true,
    allowedRoles: ['Superadmin', 'Admin Arsip']
  },
},

    
  ],
})

// Pemeriksaan akses halaman
router.beforeEach(async (to) => {
  const token = sessionStorage.getItem('token')

  // Dashboard membutuhkan token
  if (to.meta.requiresAuth) {
    if (!token) {
      return '/login'
    }

    try {
  await api.get('me/')

  // Memeriksa role yang diizinkan untuk halaman
  if (to.meta.allowedRoles) {
    const roles = JSON.parse(
      sessionStorage.getItem('roles') || '[]'
    )

    const memilikiAkses = to.meta.allowedRoles.some(
      role => roles.includes(role)
    )

    if (!memilikiAkses) {
      return '/dashboard'
    }
  }

  return true
} catch (error) {
      sessionStorage.removeItem('token')
      sessionStorage.removeItem('username')
      sessionStorage.removeItem('roles')

      return '/login'
    }
  }

  // Pengguna yang sudah login tidak perlu kembali ke halaman login
  if (to.meta.guestOnly && token) {
    try {
      await api.get('me/')
      return '/dashboard'
    } catch (error) {
      sessionStorage.removeItem('token')
      sessionStorage.removeItem('username')
      sessionStorage.removeItem('roles')

      return true
    }
  }

  return true
})

export default router
