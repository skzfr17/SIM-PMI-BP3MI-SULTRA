<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '../services/api'

const router = useRouter()

const kembaliDashboard = () => {
    router.push('/dashboard')
}

const daftarPelatihan = ref([])
const daftarKategori = ref([])
const loadingKategori = ref(false)
const tampilFormKategori = ref(false)
const menyimpanKategori = ref(false)
const modeKategori = ref('tambah')
const idEditKategori = ref(null)

const formKategori = ref({
    nama: '',
    deskripsi: '',
    status_aktif: true
})

const resetFormKategori = () => {
    formKategori.value = {
        nama: '',
        deskripsi: '',
        status_aktif: true
    }
}

const bukaFormKategori = () => {
    resetFormKategori()
    modeKategori.value = 'tambah'
    idEditKategori.value = null
    tampilFormKategori.value = true
}

const editKategori = (item) => {
    modeKategori.value = 'edit'
    idEditKategori.value = item.id

    formKategori.value = {
        nama: item.nama || '',
        deskripsi: item.deskripsi || '',
        status_aktif: item.status_aktif
    }

    tampilFormKategori.value = true
}


const hapusKategori = async (item) => {
    const konfirmasi = confirm(
        `Apakah kamu yakin ingin menghapus kategori "${item.nama}"?`
    )

    if (!konfirmasi) return

    pesanError.value = ''
    pesanSukses.value = ''

    try {
        await api.delete(
            `admin/kategori-pemberdayaan-pmi-purna/${item.id}/`
        )

        pesanSukses.value = 'Kategori berhasil dihapus.'
        await ambilKategori()

    } catch (error) {
        console.error('Gagal menghapus kategori:', error)

        if (error.response?.status === 400) {
            pesanError.value =
                'Kategori tidak dapat dihapus karena masih digunakan oleh program.'
        } else {
            pesanError.value = 'Gagal menghapus kategori.'
        }
    }
}


const tutupFormKategori = () => {
    tampilFormKategori.value = false
    resetFormKategori()
    modeKategori.value = 'tambah'
    idEditKategori.value = null
}

const simpanKategori = async () => {
    menyimpanKategori.value = true
    pesanError.value = ''

    try {
        const data = {
            nama: formKategori.value.nama,
            deskripsi: formKategori.value.deskripsi,
            status_aktif: formKategori.value.status_aktif
        }

        if (modeKategori.value === 'edit') {
            await api.patch(
                `admin/kategori-pemberdayaan-pmi-purna/${idEditKategori.value}/`,
                data
            )

            pesanSukses.value = 'Kategori berhasil diperbarui.'
        } else {
            await api.post(
                'admin/kategori-pemberdayaan-pmi-purna/',
                data
            )

            pesanSukses.value = 'Kategori berhasil ditambahkan.'
        }

        await ambilKategori()
        tutupFormKategori()

    } catch (error) {
        console.error('Gagal menyimpan kategori:', error)

        const errors = error.response?.data

        pesanError.value = errors
            ? Object.values(errors).flat().join(' ')
            : 'Gagal menyimpan kategori.'

    } finally {
        menyimpanKategori.value = false
    }
}

const loading = ref(false)
const pesanSukses = ref('')
const pesanError = ref('')


const tampilForm = ref(false)
const menyimpan = ref(false)

const modeForm = ref('tambah')
const idEdit = ref(null)

const tampilDetail = ref(false)
const detailPelatihan = ref(null)

const form = ref({
    nama: '',
    kategori:'',
    ringkasan: '',
    deskripsi: '',
    persyaratan: '',
    tanggal_buka: '',
    tanggal_tutup: '',
    tanggal_mulai: '',
    tanggal_selesai: '',
    lokasi: '',
    link_pendaftaran: '',
    status_publikasi: 'Draft',
    gambar: null
})

const resetForm = () => {
    form.value = {
        nama: '',
        kategori:'',
        ringkasan: '',
        deskripsi: '',
        persyaratan: '',
        tanggal_buka: '',
        tanggal_tutup: '',
        tanggal_mulai: '',
        tanggal_selesai: '',
        lokasi: '',
        link_pendaftaran: '',
        status_publikasi: 'Draft',
        gambar: null
    }
}

const bukaForm = () => {
    resetForm()
    modeForm.value = 'tambah'
    idEdit.value = null
    tampilForm.value = true
}

const editPelatihan = (item) => {
    modeForm.value = 'edit'
    idEdit.value = item.id

    form.value = {
        nama: item.nama || '',
        kategori:item.kategori || '',
        ringkasan: item.ringkasan || '',
        deskripsi: item.deskripsi || '',
        persyaratan: item.persyaratan || '',
        tanggal_buka: item.tanggal_buka || '',
        tanggal_tutup: item.tanggal_tutup || '',
        tanggal_mulai: item.tanggal_mulai || '',
        tanggal_selesai: item.tanggal_selesai || '',
        lokasi: item.lokasi || '',
        link_pendaftaran: item.link_pendaftaran || '',
        status_publikasi: item.status_publikasi || 'Draft',
        gambar: null
    }

    tampilForm.value = true
}

const bukaDetail = (item) => {
    detailPelatihan.value = item
    tampilDetail.value = true
}

const tutupDetail = () => {
    tampilDetail.value = false
    detailPelatihan.value = null
}

const hapusPelatihan = async (item) => {
    const konfirmasi = window.confirm(
        `Apakah Anda yakin ingin menghapus pelatihan "${item.nama}"?`
    )

    if (!konfirmasi) return

    try {
        await api.delete(`admin/pemberdayaan-pmi-purna/${item.id}/`)

        pesanSukses.value = 'Pelatihan PMI Purna berhasil dihapus'
        pesanError.value = ''

        await ambilPelatihan()

    } catch (error) {
        console.error('Gagal menghapus pelatihan:', error)
        pesanError.value = 'Gagal menghapus data pelatihan.'
        pesanSukses.value = ''
    }
}


const tutupForm = () => {
    tampilForm.value = false
    resetForm()
    modeForm.value = 'tambah'
    idEdit.value = null
}

const pilihGambar = (event) => {
    form.value.gambar = event.target.files[0] || null
}

const simpanPelatihan = async () => {
    menyimpan.value = true
    pesanError.value = ''

    try {
        const data = new FormData()

        Object.entries(form.value).forEach(([key, value]) => {
            if (value !== null && value !== '') {
                data.append(key, value)
            }
        })

        if (modeForm.value === 'edit') {
            await api.patch(`admin/pemberdayaan-pmi-purna/${idEdit.value}/`, data)
            pesanSukses.value = 'Pelatihan PMI Purna berhasil diperbarui.'
        } else {
            await api.post('admin/pemberdayaan-pmi-purna/', data)
            pesanSukses.value = 'Pelatihan PMI Purna berhasil ditambahkan.'
        }

        pesanError.value = ''


        tutupForm()
        await ambilPelatihan()

    } catch (error) {
        console.error('Gagal menyimpan pelatihan:', error)

        const errors = error.response?.data
        pesanError.value = errors
            ? Object.values(errors).flat().join(' ')
            : 'Gagal menyimpan data pelatihan.'

    } finally {
        menyimpan.value = false
    }
}


const totalPelatihan = computed(() => daftarPelatihan.value.length)

const totalPublished = computed(() =>
    daftarPelatihan.value.filter(
        item => item.status_publikasi === 'Published'
    ).length
)

const ambilPelatihan = async () => {
    loading.value = true
    pesanError.value = ''

    try {
        const response = await api.get('admin/pemberdayaan-pmi-purna/')
        daftarPelatihan.value = response.data.results ?? response.data
    } catch (error) {
        console.error('Gagal mengambil data pelatihan:', error)
        pesanError.value = 'Gagal mengambil data pelatihan PMI Purna'
    } finally {
        loading.value = false
    }
}


const ambilKategori = async () => {
    loadingKategori.value = true

    try {
        const response = await api.get(
            'admin/kategori-pemberdayaan-pmi-purna/'
        )

        daftarKategori.value = response.data.results ?? response.data
    } catch (error) {
        console.error('Gagal mengambil kategori:', error)
        pesanError.value = 'Gagal mengambil data kategori program.'
    } finally {
        loadingKategori.value = false
    }
}


const formatTanggal = (tanggal) => {
    if (!tanggal) return '-'

    return new Date(`${tanggal}T00:00:00`).toLocaleDateString('id-ID', {
        day: 'numeric',
        month: 'long',
        year: 'numeric'
    })
}

onMounted(() => {
    ambilPelatihan()
    ambilKategori()
})
</script>


<template>
    <div class="halaman-pelatihan">
        <!-- BREADCRUMB -->
        <nav class="breadcrumb">
            <RouterLink to="/dashboard">Dashboard</RouterLink>
            <span>›</span>
            <span class="breadcrumb-current">Pemberdayaan PMI Purna</span>
        </nav>

        <!-- HEADER -->
        <div class="header-halaman">
            <div>
                <h1>Manajemen Pemberdayaan PMI Purna</h1>
                <p>Kelola informasi dan publikasi program pemberdayaan PMI Purna</p>
            </div>
        </div>

        <!-- RINGKASAN -->
        <div class="ringkasan">
            <div class="kartu-ringkasan">
                <span>Total Program</span>
                <strong>{{ totalPelatihan }}</strong>
            </div>

            <div class="kartu-ringkasan">
                <span>Dipublikasikan</span>
                <strong>{{ totalPublished }}</strong>
            </div>

            <div class="kartu-ringkasan">
                <span>Draft</span>
                <strong>{{ totalPelatihan - totalPublished }}</strong>
            </div>
        </div>

        <!-- PESAN -->
        <div v-if="pesanError" class="pesan error">
            {{ pesanError }}
        </div>

        <div v-if="pesanSukses" class="pesan sukses">
            {{ pesanSukses }}
        </div>

        <div v-if="tampilFormKategori" class="form-kategori-container">
            <div class="form-header">
                <div>
                    <h2>
                        {{ modeKategori === 'edit'
                        ? 'Edit Kategori Program'
                    : 'Tambah Kategori Program'
                     }}
                    </h2>
                    <p>Kelola kategori program pemberdayaan PMI Purna</p>
                </div>

                <button class="tombol-tutup" @click="tutupFormKategori">
                    ×
                </button>
            </div>
    

                <form @submit.prevent="simpanKategori">
                    <div class="form-grid">
                        <div class="form-group full">
                            <label>Nama Kategori</label>
                            <input
                            v-model="formKategori.nama"
                            type="text"
                            placeholder="Contoh: Pelatihan, Seminar, Pendampingan Usaha"
                            required
                            >
                        </div>

                        <div class="form-group full">
                            <label>Status Kategori</label>
                            <select v-model="formKategori.status_aktif">
                                <option :value="true">Aktif</option>
                                <option :value="false">Tidak Aktif</option>
                            </select>
                        </div>
                    </div>

                    <div class="form-actions">
                        <button type="button" class="tombol-batal" @click="tutupFormKategori">
                            Batal
                        </button>

                        <button type="submit" class="tombol-simpan" :disabled="menyimpanKategori">
                            {{ menyimpanKategori
                            ? 'Menyimpan...'
                        : modeKategori === 'edit'
                            ? 'Simpan Perubahan'
                            : 'Simpan Kategori' 
                            }}
                        </button>
                    </div>
                </form>
        </div>

        <!-- FORM PROGRAM -->
        <div v-if="tampilForm" class="form-container">
            <div class="form-header">
                <div>
                    <h2>
                        {{ modeForm === 'edit'
                            ? 'Edit Program Pemberdayaan'
                            : 'Tambah Program Pemberdayaan'
                        }}
                    </h2>

                    <p>
                        Lengkapi informasi program pemberdayaan PMI Purna.
                    </p>
                </div>

                <button class="tombol-tutup" @click="tutupForm">
                    ×
                </button>
            </div>

            <form @submit.prevent="simpanPelatihan">
                <div class="form-grid">

                    <!-- NAMA PROGRAM -->
                    <div class="form-group full">
                        <label>Nama Program *</label>
                        <input
                            v-model="form.nama"
                            type="text"
                            placeholder="Masukkan nama program"
                            required
                        >
                    </div>

                    <!-- KATEGORI -->
                    <div class="form-group full">
                        <label>Kategori Program *</label>

                        <select v-model="form.kategori" required>
                            <option value="" disabled>
                                Pilih kategori program
                            </option>

                            <option
                                v-for="kategori in daftarKategori.filter(item => item.status_aktif)"
                                :key="kategori.id"
                                :value="kategori.id"
                            >
                                {{ kategori.nama }}
                            </option>
                        </select>

                        <small v-if="loadingKategori">
                            Memuat kategori...
                        </small>

                        <small v-else-if="daftarKategori.filter(item => item.status_aktif).length === 0">
                            Belum ada kategori aktif. Silakan tambahkan kategori terlebih dahulu.
                        </small>
                    </div>

                    <!-- RINGKASAN -->
                    <div class="form-group full">
                        <label>Ringkasan *</label>
                        <textarea
                            v-model="form.ringkasan"
                            rows="3"
                            placeholder="Masukkan ringkasan program"
                            required
                        ></textarea>
                    </div>

                    <!-- DESKRIPSI -->
                    <div class="form-group full">
                        <label>Deskripsi *</label>
                        <textarea
                            v-model="form.deskripsi"
                            rows="5"
                            placeholder="Jelaskan informasi program secara lengkap"
                            required
                        ></textarea>
                    </div>

                    <!-- PERSYARATAN -->
                    <div class="form-group full">
                        <label>Persyaratan</label>
                        <textarea
                            v-model="form.persyaratan"
                            rows="3"
                            placeholder="Masukkan persyaratan jika ada"
                        ></textarea>
                    </div>

                    <!-- TANGGAL PENDAFTARAN -->
                    <div class="form-group">
                        <label>Tanggal Buka Pendaftaran</label>
                        <input v-model="form.tanggal_buka" type="date">
                    </div>

                    <div class="form-group">
                        <label>Tanggal Tutup Pendaftaran</label>
                        <input v-model="form.tanggal_tutup" type="date">
                    </div>

                    <!-- PERIODE KEGIATAN -->
                    <div class="form-group">
                        <label>Tanggal Mulai Kegiatan</label>
                        <input v-model="form.tanggal_mulai" type="date">
                    </div>

                    <div class="form-group">
                        <label>Tanggal Selesai Kegiatan</label>
                        <input v-model="form.tanggal_selesai" type="date">
                    </div>

                    <!-- LOKASI -->
                    <div class="form-group">
                        <label>Lokasi Kegiatan</label>
                        <input
                            v-model="form.lokasi"
                            type="text"
                            placeholder="Masukkan lokasi kegiatan"
                        >
                    </div>

                    <!-- LINK PENDAFTARAN -->
                    <div class="form-group">
                        <label>Link Pendaftaran</label>
                        <input
                            v-model="form.link_pendaftaran"
                            type="url"
                            placeholder="https://..."
                        >
                    </div>

                    <!-- GAMBAR -->
                    <div class="form-group">
                        <label>Gambar Program</label>
                        <input
                            type="file"
                            accept="image/*"
                            @change="pilihGambar"
                        >
                    </div>

                    <!-- STATUS -->
                    <div class="form-group">
                        <label>Status Publikasi *</label>
                        <select v-model="form.status_publikasi" required>
                            <option value="Draft">Draft</option>
                            <option value="Published">Published</option>
                        </select>
                    </div>
                </div>

                <!-- TOMBOL FORM -->
                <div class="form-actions">
                    <button
                        type="button"
                        class="tombol-batal"
                        @click="tutupForm"
                    >
                        Batal
                    </button>

                    <button
                        type="submit"
                        class="tombol-simpan"
                        :disabled="menyimpan"
                    >
                        {{
                            menyimpan
                                ? 'Menyimpan...'
                                : modeForm === 'edit'
                                    ? 'Simpan Perubahan'
                                    : 'Simpan Program'
                        }}
                    </button>
                </div>
            </form>
        </div>

        <!-- DAFTAR KATEGORI -->
        <section class="konten-tabel">
            <div class="judul-konten">
                <div> 
                     <h2>Kategori Program</h2>
                     <p>Kelola jenis kegiatan pemberdayaan PMI Purna.</p>
                </div>

                <button class="tombol-simpan" @click="bukaFormKategori">
                    + Tambah Kategori
                </button>
            </div>
            <div v-if="loadingKategori" class="status-loading">
                Memuat kategori...
            </div>

            <div v-else-if="daftarKategori.length === 0" class="data-kosong">
                Belum ada kategori program.
            </div>

            <div v-else class="tabel-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>Nama Kategori</th>
                            <th>Status</th>
                            <th>Aksi</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr
                            v-for="item in daftarKategori"
                            :key="item.id"
                        >
                            <td><strong>{{ item.nama }}</strong></td>
                            <td>
                                {{ item.status_aktif ? 'Aktif' : 'Tidak Aktif' }}
                            </td>
                            <td>
                                <div class="aksi-tombol">
                                    <button
                                        type="button"
                                        class="tombol-edit"
                                        @click="editKategori(item)"
                                    >
                                        Edit
                                    </button>

                                    <button
                                        type="button"
                                        class="tombol-hapus"
                                        @click="hapusKategori(item)"
                                    >
                                        Hapus
                                    </button>
                                </div>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </section>

        <!-- DAFTAR PROGRAM -->
        <section class="konten-tabel">
            <div class="judul-konten">
                <div>
                    <h2>Daftar Program</h2>
                    <p>Informasi seluruh program pemberdayaan PMI Purna</p>
                </div>

                <button class="tombol-tambah" @click="bukaForm">
                    + Tambah Program
                </button>
            </div>

            <div v-if="loading" class="status-loading">
                Memuat data program...
            </div>

            <div
                v-else-if="daftarPelatihan.length === 0"
                class="data-kosong"
            >
                Belum ada data program pemberdayaan PMI Purna.
            </div>

            <div v-else class="tabel-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>Nama Program</th>
                            <th>Kategori</th>
                            <th>Periode Kegiatan</th>
                            <th>Lokasi</th>
                            <th>Status Pendaftaran</th>
                            <th>Publikasi</th>
                            <th>Aksi</th>
                        </tr>
                    </thead>

                    <tbody>
                        <tr
                            v-for="item in daftarPelatihan"
                            :key="item.id"
                        >
                            <td>
                                <strong>{{ item.nama }}</strong>
                            </td>

                            <td>
                                {{ item.nama_kategori || '-' }}
                            </td>

                            <td>
                                {{ formatTanggal(item.tanggal_mulai) }}
                                <span class="pemisah-tanggal">s.d.</span>
                                {{ formatTanggal(item.tanggal_selesai) }}
                            </td>

                            <td>{{ item.lokasi || '-' }}</td>

                            <td>
                                <span class="status-label">
                                    {{ item.status_pendaftaran }}
                                </span>
                            </td>

                            <td>
                                <span
                                    class="status-publikasi"
                                    :class="item.status_publikasi === 'Published'
                                        ? 'published'
                                        : 'draft'"
                                >
                                    {{ item.status_publikasi }}
                                </span>
                            </td>

                            <td>
                                <div class="aksi-tombol">
                                    <button
                                        type="button"
                                        class="tombol-detail"
                                        @click="bukaDetail(item)"
                                    >
                                        Detail
                                    </button>

                                    <button
                                        type="button"
                                        class="tombol-edit"
                                        @click="editPelatihan(item)"
                                    >
                                        Edit
                                    </button>

                                    <button
                                        type="button"
                                        class="tombol-hapus"
                                        @click="hapusPelatihan(item)"
                                    >
                                        Hapus
                                    </button>
                                </div>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </section>

        <!-- MODAL DETAIL -->
        <div
            v-if="tampilDetail && detailPelatihan"
            class="modal-overlay"
            @click.self="tutupDetail"
        >
            <div class="modal-detail">
                <div class="modal-header">
                    <div>
                        <h2>Detail Program Pemberdayaan</h2>
                        <p>Informasi lengkap program pemberdayaan PMI Purna</p>
                    </div>

                    <button
                        class="tombol-tutup"
                        @click="tutupDetail"
                    >
                        ×
                    </button>
                </div>

                <div class="detail-konten">
                    <div class="detail-item">
                        <label>Nama Program</label>
                        <p>{{ detailPelatihan.nama || '-' }}</p>
                    </div>

                    <div class="detail-item">
                        <label>Kategori Program</label>
                        <p>{{ detailPelatihan.nama_kategori || '-' }}</p>
                    </div>

                    <div class="detail-item">
                        <label>Ringkasan</label>
                        <p>{{ detailPelatihan.ringkasan || '-' }}</p>
                    </div>

                    <div class="detail-item">
                        <label>Deskripsi</label>
                        <p class="teks-panjang">
                            {{ detailPelatihan.deskripsi || '-' }}
                        </p>
                    </div>

                    <div class="detail-item">
                        <label>Persyaratan</label>
                        <p class="teks-panjang">
                            {{ detailPelatihan.persyaratan || '-' }}
                        </p>
                    </div>

                    <div class="detail-grid">
                        <div class="detail-item">
                            <label>Tanggal Buka Pendaftaran</label>
                            <p>{{ formatTanggal(detailPelatihan.tanggal_buka) }}</p>
                        </div>

                        <div class="detail-item">
                            <label>Tanggal Tutup Pendaftaran</label>
                            <p>{{ formatTanggal(detailPelatihan.tanggal_tutup) }}</p>
                        </div>

                        <div class="detail-item">
                            <label>Tanggal Mulai Kegiatan</label>
                            <p>{{ formatTanggal(detailPelatihan.tanggal_mulai) }}</p>
                        </div>

                        <div class="detail-item">
                            <label>Tanggal Selesai Kegiatan</label>
                            <p>{{ formatTanggal(detailPelatihan.tanggal_selesai) }}</p>
                        </div>

                        <div class="detail-item">
                            <label>Lokasi</label>
                            <p>{{ detailPelatihan.lokasi || '-' }}</p>
                        </div>

                        <div class="detail-item">
                            <label>Status Publikasi</label>
                            <p>{{ detailPelatihan.status_publikasi }}</p>
                        </div>
                    </div>

                    <div class="detail-item">
                        <label>Link Pendaftaran</label>

                        <p v-if="detailPelatihan.link_pendaftaran">
                            <a
                                :href="detailPelatihan.link_pendaftaran"
                                target="_blank"
                                rel="noopener noreferrer"
                            >
                                Buka Link Pendaftaran
                            </a>
                        </p>

                        <p v-else>-</p>
                    </div>
                </div>

                <div class="modal-footer">
                    <button
                        class="tombol-batal"
                        @click="tutupDetail"
                    >
                        Tutup
                    </button>
                </div>
            </div>
        </div>
    </div>
</template>


<style scoped>
.halaman-pelatihan {
    padding: 28px;
    color: #243247;
}

.header-halaman {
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

.header-halaman h1 {
  margin: 0 0 7px;
  font-size: 24px;
}

.header-halaman p {
  margin: 0;
  color: #dce4ed;
  font-size: 14px;
}

.judul-konten p {
    margin: 0;
    color: #788397;
    font-size: 14px;
}

.ringkasan {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 18px;
    margin-bottom: 25px;
}

.kartu-ringkasan {
    background: #fff;
    border: 1px solid #e8eaf0;
    border-radius: 12px;
    padding: 20px;
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.kartu-ringkasan span {
    color: #788397;
    font-size: 14px;
}

.kartu-ringkasan strong {
    color: #172b4d;
    font-size: 27px;
}

.konten-tabel {
    background: #fff;
    border: 1px solid #e8eaf0;
    border-radius: 12px;
    padding: 22px;
}

.judul-konten {
    margin-bottom: 20px;
}

.judul-konten h2 {
    margin: 0 0 6px;
    color: #172b4d;
    font-size: 18px;
}

.tabel-wrapper {
    overflow-x: auto;
}

table {
    width: 100%;
    border-collapse: collapse;
    min-width: 850px;
}

th {
    background: #f7f8fa;
    color: #536176;
    font-size: 12px;
    font-weight: 600;
    text-align: left;
    padding: 13px 12px;
    white-space: nowrap;
}

td {
    padding: 15px 12px;
    border-bottom: 1px solid #edf0f4;
    color: #536176;
    font-size: 13px;
    vertical-align: top;
}

td strong {
    color: #243247;
}

.ringkasan-teks {
    max-width: 230px;
    margin: 5px 0 0;
    color: #8a94a5;
    line-height: 1.5;
}

.pemisah-tanggal {
    display: block;
    margin: 4px 0;
    color: #9aa3b2;
    font-size: 11px;
}

.status-label,
.status-publikasi {
    display: inline-block;
    padding: 5px 9px;
    border-radius: 6px;
    font-size: 11px;
    white-space: nowrap;
}

.status-label {
    background: #f5f0df;
    color: #8b6b26;
}

.status-publikasi.published {
    background: #e8f4ec;
    color: #287647;
}

.status-publikasi.draft {
    background: #f0f1f4;
    color: #667085;
}

.status-loading,
.data-kosong {
    padding: 35px 15px;
    text-align: center;
    color: #8993a3;
    font-size: 14px;
}

.pesan {
    padding: 12px 15px;
    border-radius: 8px;
    margin-bottom: 18px;
    font-size: 13px;
}

.pesan.error {
    background: #fff0f0;
    color: #b42318;
}

.pesan.sukses {
    background: #eaf6ee;
    color: #287647;
}

@media (max-width: 768px) {
    .halaman-pelatihan {
        padding: 18px;
    }

    .ringkasan {
        grid-template-columns: 1fr;
    }

    .header-halaman h1 {
        font-size: 21px;
    }
}


.judul-konten {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 15px;
}

.tombol-tambah,
.tombol-simpan {
    background: #263445;
    color: white;
    border: none;
    border-radius: 7px;
    padding: 11px 17px;
    cursor: pointer;
    font-weight: 600;
}

.tombol-tambah:hover,
.tombol-simpan:hover {
    background: #3b4c60;
}

.form-container {
    background: white;
    border: 1px solid #e8eaf0;
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 25px;
}

.form-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 22px;
}

.form-header h2 {
    color: #172b4d;
    font-size: 19px;
    margin: 0 0 6px;
}

.form-header p {
    color: #788397;
    font-size: 13px;
    margin: 0;
}

.tombol-tutup {
    border: none;
    background: #f1f2f5;
    color: #536176;
    border-radius: 6px;
    width: 32px;
    height: 32px;
    font-size: 22px;
    cursor: pointer;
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

.form-group.full {
    grid-column: 1 / -1;
}

.form-group label {
    color: #536176;
    font-size: 13px;
    font-weight: 600;
}

.form-group input,
.form-group textarea,
.form-group select {
    width: 100%;
    padding: 11px 12px;
    border: 1px solid #dce1e8;
    border-radius: 7px;
    font-family: inherit;
    font-size: 13px;
    color: #243247;
    background: white;
}

.form-group input:focus,
.form-group textarea:focus,
.form-group select:focus {
    outline: none;
    border-color: #c49a42;
}

.form-group textarea {
    resize: vertical;
}

.form-actions {
    display: flex;
    justify-content: flex-end;
    gap: 10px;
    margin-top: 25px;
}

.tombol-batal {
    background: #f1f2f5;
    color: #536176;
    border: none;
    border-radius: 7px;
    padding: 11px 17px;
    cursor: pointer;
}

.tombol-simpan:disabled {
    opacity: 0.6;
    cursor: not-allowed;
}

@media (max-width: 600px) {
    .form-grid {
        grid-template-columns: 1fr;
    }

    .form-group.full {
        grid-column: auto;
    }

    .judul-konten {
        align-items: flex-start;
        flex-direction: column;
    }
}

.aksi-tombol {
    display: flex;
    align-items: center;
    gap: 6px;
    white-space: nowrap;
}

.aksi-tombol button {
    border: none;
    padding: 7px 10px;
    border-radius: 6px;
    cursor: pointer;
    font-size: 12px;
    font-weight: 600;
}

.tombol-detail {
    background: #e9eef5;
    color: #263445;
}

.tombol-edit {
    background: #f5edda;
    color: #876b32;
}

.tombol-hapus {
    background: #fbe8e7;
    color: #b33a32;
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

.modal-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    border-bottom: 1px solid #e8e8e8;
    padding-bottom: 17px;
    margin-bottom: 20px;
}

.modal-header h2 {
    color: #263445;
    margin: 0 0 6px;
    font-size: 20px;
}

.modal-header p {
    color: #777;
    margin: 0;
    font-size: 13px;
}

.detail-konten {
    display: flex;
    flex-direction: column;
    gap: 18px;
}

.detail-item label {
    display: block;
    color: #7b7b7b;
    font-size: 12px;
    margin-bottom: 6px;
}

.detail-item p {
    color: #263445;
    font-size: 14px;
    line-height: 1.6;
    margin: 0;
    overflow-wrap: anywhere;
}

.teks-panjang {
    white-space: pre-line;
}

.detail-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 18px;
}

.detail-item a {
    color: #8b713c;
    text-decoration: none;
    font-weight: 600;
}

.detail-item a:hover {
    text-decoration: underline;
}

.modal-footer {
    display: flex;
    justify-content: flex-end;
    border-top: 1px solid #e8e8e8;
    margin-top: 22px;
    padding-top: 17px;
}

@media (max-width: 600px) {
    .detail-grid {
        grid-template-columns: 1fr;
    }

    .modal-detail {
        padding: 18px;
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


.form-kategori-container {
    display: flex !important;
    flex-direction: column !important;
    align-items: stretch;
    width: 100%;
    box-sizing: border-box;
    padding: 24px;
    margin-bottom: 24px;
    background: #fff;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
}

.form-kategori-container .form-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
    margin-bottom: 24px;
}

.form-kategori-container form {
    display: block;
    width: 100%;
}

.form-kategori-container .form-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 20px;
}

.form-kategori-container .form-actions {
    display: flex;
    justify-content: flex-end;
    gap: 10px;
    margin-top: 24px;
}


@media (max-width: 768px) {
    .form-kategori-container .form-grid {
        grid-template-columns: 1fr;
    }
}

</style>