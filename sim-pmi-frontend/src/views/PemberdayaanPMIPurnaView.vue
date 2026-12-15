<script setup>
import { ref, onMounted, computed } from 'vue'

import {
    MapPin,
    CalendarDays,
    Clock,
    Eye,
    ArrowUpRight,
    HandHeart,
    Layers,
    X,
    Search
} from '@lucide/vue'

import api from '../services/api'

const daftarProgram = ref([])
const loading = ref(false)
const pesanError = ref('')
const programDipilih = ref(null)

const filterProgram = ref({
    pencarian: '',
    kategori: '',
    status: '',
    tanggal: ''
})

const daftarStatus = computed(() => {
    return [...new Set(
        daftarProgram.value
            .map(program => program.status_pendaftaran)
            .filter(Boolean)
    )]
})

const programTersaring = computed(() => {
    return daftarProgram.value.filter(program => {
        const cocokNama = program.nama
            ?.toLowerCase()
            .includes(filterProgram.value.pencarian.toLowerCase())
        
        const cocokKategori = 
            !filterProgram.value.kategori ||
            String(program.kategori) === String(filterProgram.value.kategori)

        const cocokStatus = !filterProgram.value.status ||
            program.status_pendaftaran === filterProgram.value.status

        const cocokTanggal = !filterProgram.value.tanggal ||
            program.tanggal_mulai === filterProgram.value.tanggal

        return cocokNama && cocokKategori && cocokStatus && cocokTanggal
    })
})

const resetFilter = () => {
    filterProgram.value = {
        pencarian: '',
        kategori: '',
        status: '',
        tanggal: ''
    }
}

const ambilProgram = async () => {
    loading.value = true
    pesanError.value = ''

    try {
        const response = await api.get('pemberdayaan-pmi-purna/')
        daftarProgram.value = response.data.results ?? response.data
    } catch (error) {
        console.error('Gagal mengambil data pemberdayaan:', error)
        pesanError.value = 'Informasi program pemberdayaan belum dapat dimuat.'
    } finally {
        loading.value = false
    }
}

const daftarKategori = ref([])

const ambilKategori = async () => {
    try {
        const response = await api.get('admin/kategori-pemberdayaan-pmi-purna/')

        const data = response.data.results ?? response.data

        daftarKategori.value = data.filter(kategori => kategori.status_aktif)
    } catch (error) {
        console.error('Gagal mengambil kategori:', error)
    }
}

const formatTanggal = (tanggal) => {
    if (!tanggal) return 'Belum tersedia'

    return new Date(`${tanggal}T00:00:00`).toLocaleDateString('id-ID', {
        day: 'numeric',
        month: 'long',
        year: 'numeric'
    })
}

const lihatDetail = (program) => {
    programDipilih.value = program
}

const tutupDetail = () => {
    programDipilih.value = null
}

onMounted(() => {
    ambilProgram()
    ambilKategori()
})
</script>



<template>
    <div class="halaman-pelatihan">

        <!-- Hero -->
        <section class="hero-pelatihan">
            <div class="hero-content">
                <span class="label-hero">
                    PROGRAM BP3MI SULAWESI TENGGARA
                </span>

                <h1>Pemberdayaan PMI Purna</h1>

                <p>
                    Mendukung pekerja migran Indonesia purna melalui
                    pengembangan keterampilan, kemandirian, dan peluang usaha.
                </p>
            </div>
        </section>

        <!-- Konten Program -->
        <section class="konten-pelatihan">
            <div class="header-konten">
                <div>
                    <h2>Program Pemberdayaan</h2>
                    <p>
                        Temukan informasi kegiatan dan program pemberdayaan
                        bagi Pekerja Migran Indonesia Purna.
                    </p>
                </div>
            </div>

            <!-- Filter Program -->
            <div class="filter-program">
                <div class="kolom-pencarian">
                    <Search :size="18" />

                    <input
                        v-model="filterProgram.pencarian"
                        type="text"
                        placeholder="Cari nama program..."
                    />
                </div>

                <select v-model="filterProgram.kategori">
                    <option value="">Semua Kategori</option>

                    <option
                        v-for="kategori in daftarKategori"
                        :key="kategori.id"
                        :value="kategori.id"
                    >
                        {{ kategori.nama }}
                    </option>
                </select>

                <select v-model="filterProgram.status">
                    <option value="">Semua Status</option>

                    <option
                        v-for="status in daftarStatus"
                        :key="status"
                        :value="status"
                    >
                        {{ status }}
                    </option>
                </select>

                <input
                    v-model="filterProgram.tanggal"
                    type="date"
                    title="Filter berdasarkan tanggal mulai"
                />

                <button
                    type="button"
                    class="tombol-reset"
                    @click="resetFilter"
                >
                    Reset
                </button>
            </div>

            <!-- Status Data -->
            <div v-if="loading" class="status-data">
                Memuat informasi program...
            </div>

            <div v-else-if="pesanError" class="status-data error">
                {{ pesanError }}
            </div>

            <div
                v-else-if="daftarProgram.length === 0"
                class="status-data"
            >
                Belum ada program pemberdayaan yang tersedia.
            </div>

            <div
                v-else-if="programTersaring.length === 0"
                class="status-data"
            >
                Program yang sesuai dengan pencarian atau filter
                tidak ditemukan.
            </div>

            <!-- Daftar Program -->
            <div v-else class="grid-pelatihan">
                <article
                    v-for="program in programTersaring"
                    :key="program.id"
                    class="kartu-pelatihan"
                >
                    <div class="gambar-pelatihan">
                        <img
                            v-if="program.gambar"
                            :src="program.gambar"
                            :alt="program.nama"
                        />

                        <div v-else class="gambar-placeholder">
                            <HandHeart :size="42" />
                            <span>Program Pemberdayaan</span>
                        </div>
                    </div>

                    <div class="isi-kartu">

                        <!-- Kategori Program -->
                        <span
                            v-if="program.nama_kategori"
                            class="kategori-program"
                        >
                            {{ program.nama_kategori }}
                        </span>

                        <h3>{{ program.nama }}</h3>

                        <p class="ringkasan">
                            {{ program.ringkasan || 'Informasi program tersedia.' }}
                        </p>

                        <div class="info-program">
                            <span>
                                <MapPin :size="15" />
                                {{ program.lokasi || 'Lokasi belum tersedia' }}
                            </span>

                            <span>
                                <CalendarDays :size="15" />
                                {{ formatTanggal(program.tanggal_mulai) }}
                            </span>
                        </div>

                        <div class="aksi-program">
                            <div class="status-program">
                                <Clock :size="12" />
                                {{ program.status_pendaftaran }}
                            </div>

                            <button
                                type="button"
                                class="tombol-detail"
                                @click="lihatDetail(program)"
                            >
                                <Eye :size="14" />
                                Lihat Detail
                            </button>
                        </div>
                    </div>
                </article>
            </div>
        </section>

        <!-- Modal Detail -->
        <div
            v-if="programDipilih"
            class="overlay-modal"
            @click.self="tutupDetail"
        >
            <div class="modal-detail">

                <button
                    type="button"
                    class="tombol-tutup"
                    @click="tutupDetail"
                >
                    <X :size="20" />
                </button>

                <div class="modal-header">
                    <span class="label-modal">
                        PEMBERDAYAAN PMI PURNA
                    </span>

                    <!-- Kategori pada Detail -->
                    <span
                        v-if="programDipilih.nama_kategori"
                        class="kategori-program"
                    >
                        {{ programDipilih.nama_kategori }}
                    </span>

                    <h2>{{ programDipilih.nama }}</h2>
                </div>

                <div class="detail-info">
                    <div>
                        <MapPin :size="17" />
                        <span>
                            {{ programDipilih.lokasi || 'Lokasi belum tersedia' }}
                        </span>
                    </div>

                    <div>
                        <CalendarDays :size="17" />
                        <span>
                            {{ formatTanggal(programDipilih.tanggal_mulai) }}
                            -
                            {{ formatTanggal(programDipilih.tanggal_selesai) }}
                        </span>
                    </div>

                    <div>
                        <Clock :size="17" />
                        <span>
                            Pendaftaran:
                            {{ formatTanggal(programDipilih.tanggal_buka) }}
                            -
                            {{ formatTanggal(programDipilih.tanggal_tutup) }}
                        </span>
                    </div>
                </div>

                <div class="status-modal">
                    {{ programDipilih.status_pendaftaran }}
                </div>

                <div class="isi-detail">
                    <h3>Ringkasan Program</h3>
                    <p>{{ programDipilih.ringkasan || '-' }}</p>

                    <h3>Deskripsi Program</h3>
                    <p class="teks-deskripsi">
                        {{ programDipilih.deskripsi || '-' }}
                    </p>

                    <h3>Persyaratan</h3>
                    <p class="teks-deskripsi">
                        {{
                            programDipilih.persyaratan ||
                            'Tidak ada persyaratan khusus yang dicantumkan.'
                        }}
                    </p>
                </div>

                <a
                    v-if="
                        programDipilih.link_pendaftaran &&
                        programDipilih.status_pendaftaran === 'Pendaftaran Dibuka'
                    "
                    :href="programDipilih.link_pendaftaran"
                    target="_blank"
                    rel="noopener noreferrer"
                    class="tombol-daftar"
                >
                    Daftar Program
                    <ArrowUpRight :size="16" />
                </a>

            </div>
        </div>

    </div>
</template>


<style scoped>
.halaman-pelatihan {
    background: #f8f7f3;
    min-height: 100vh;
    color: #263449;
}

.hero-pelatihan {
    background: linear-gradient(120deg, #142b49, #243e5e);
    padding: 75px 8%;
    color: #fff;
}

.hero-content {
    max-width: 850px;
    margin: auto;
}

.label-hero,
.label-modal {
    color: #d9bd83;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
}

.hero-pelatihan h1 {
    font-size: 34px;
    line-height: 1.3;
    margin: 15px 0;
}

.hero-pelatihan p {
    color: #e0e5eb;
    line-height: 1.8;
    font-size: 15px;
    max-width: 650px;
}

.konten-pelatihan {
    max-width: 1150px;
    margin: auto;
    padding: 55px 25px 75px;
}

.header-konten {
    margin-bottom: 28px;
}

.header-konten h2 {
    font-size: 24px;
    margin: 0 0 8px;
}

.header-konten p {
    color: #77808c;
    font-size: 14px;
    margin: 0;
}

.grid-pelatihan {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 24px;
}

.kartu-pelatihan {
    background: #fff;
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 4px 18px rgba(28, 43, 62, 0.06);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.kartu-pelatihan:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 22px rgba(28, 43, 62, 0.1);
}

.gambar-pelatihan {
    height: 185px;
    background: #e9e6dc;
    overflow: hidden;
}

.gambar-pelatihan img {
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.gambar-placeholder {
    height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 9px;
    color: #243e5e;
}

.gambar-placeholder span {
    font-size: 13px;
    font-weight: 600;
}

.isi-kartu {
    padding: 19px;
}

.isi-kartu h3 {
    font-size: 17px;
    line-height: 1.5;
    margin: 0 0 9px;
}

.ringkasan {
    font-size: 13px;
    color: #77808c;
    line-height: 1.7;
    margin: 0 0 17px;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.info-program {
    display: flex;
    flex-direction: column;
    gap: 9px;
    margin-bottom: 17px;
}

.info-program span {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 12px;
    color: #697586;
}

.info-program svg {
    flex-shrink: 0;
    color: #b18d50;
}

.aksi-program {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
}

.status-program {
    display: flex;
    align-items: center;
    gap: 5px;
    background: #f3eee2;
    color: #806537;
    border-radius: 20px;
    padding: 7px 10px;
    font-size: 11px;
    font-weight: 600;
}

.tombol-detail {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    border: none;
    background: #1d3553;
    color: #fff;
    border-radius: 7px;
    padding: 9px 12px;
    font-size: 12px;
    cursor: pointer;
    transition: background 0.2s;
}

.tombol-detail:hover {
    background: #304d70;
}

.status-data {
    background: #fff;
    padding: 35px 20px;
    border-radius: 10px;
    text-align: center;
    color: #77808c;
    font-size: 14px;
}

.status-data.error {
    color: #b54747;
}

.overlay-modal {
    position: fixed;
    inset: 0;
    z-index: 1000;
    background: rgba(12, 25, 42, 0.65);
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 20px;
}

.modal-detail {
    position: relative;
    width: 100%;
    max-width: 650px;
    max-height: 90vh;
    overflow-y: auto;
    background: #fff;
    border-radius: 13px;
    padding: 30px;
}

.tombol-tutup {
    position: absolute;
    top: 18px;
    right: 18px;
    border: none;
    background: #f2f2f2;
    color: #263449;
    width: 34px;
    height: 34px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
}

.modal-header {
    padding-right: 35px;
    margin-bottom: 20px;
}

.modal-header h2 {
    font-size: 22px;
    line-height: 1.4;
    margin: 9px 0 0;
}

.detail-info {
    display: flex;
    flex-direction: column;
    gap: 12px;
    padding: 17px;
    background: #f8f7f3;
    border-radius: 9px;
}

.detail-info div {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    color: #657184;
    font-size: 13px;
    line-height: 1.6;
}

.detail-info svg {
    flex-shrink: 0;
    color: #b18d50;
    margin-top: 2px;
}

.status-modal {
    display: inline-block;
    margin-top: 16px;
    padding: 7px 12px;
    background: #f3eee2;
    color: #806537;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}

.isi-detail {
    margin-top: 22px;
}

.isi-detail h3 {
    font-size: 15px;
    margin: 18px 0 8px;
}

.isi-detail p {
    font-size: 13px;
    line-height: 1.8;
    color: #687386;
    margin: 0;
}

.teks-deskripsi {
    white-space: pre-line;
}

.tombol-daftar {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    margin-top: 24px;
    padding: 11px 17px;
    background: #1d3553;
    color: #fff;
    border-radius: 7px;
    font-size: 13px;
    font-weight: 600;
    text-decoration: none;
}

.tombol-daftar:hover {
    background: #304d70;
}

@media (max-width: 600px) {
    .hero-pelatihan {
        padding: 55px 25px;
    }

    .hero-pelatihan h1 {
        font-size: 27px;
    }

    .konten-pelatihan {
        padding: 40px 18px 55px;
    }

    .modal-detail {
        padding: 24px 20px;
    }
}


/* Filter Program */
.filter-program {
    display: grid;
    grid-template-columns: 1.5fr 1fr 1fr 1fr auto;
    gap: 12px;
    margin: 28px 0;
    align-items: center;
}

.kolom-pencarian {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 0 14px;
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    color: #64748b;
}

.kolom-pencarian input {
    width: 100%;
    border: none;
    outline: none;
    padding: 12px 0;
    background: transparent;
    font-size: 14px;
}

.filter-program select,
.filter-program > input {
    width: 100%;
    padding: 12px 14px;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    background: #ffffff;
    color: #334155;
    font-size: 14px;
    outline: none;
}

.filter-program input:focus,
.filter-program select:focus,
.kolom-pencarian:focus-within {
    border-color: #1e3a5f;
}

.tombol-reset {
    padding: 12px 22px;
    border: none;
    border-radius: 8px;
    background: #e2e8f0;
    color: #334155;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    white-space: nowrap;
    transition: 0.2s;
}

.tombol-reset:hover {
    background: #cbd5e1;
}

/* Responsif */
@media (max-width: 768px) {
    .filter-program {
        grid-template-columns: 1fr 1fr;
    }

    .kolom-pencarian {
        grid-column: 1 / -1;
    }
}

@media (max-width: 480px) {
    .filter-program {
        grid-template-columns: 1fr;
    }

    .kolom-pencarian {
        grid-column: auto;
    }

    .tombol-reset {
        width: 100%;
    }
}


.kategori-program {
    display: inline-flex;
    align-items: center;
    width: fit-content;
    padding: 5px 11px;
    margin-bottom: 10px;
    border-radius: 20px;
    background: #f1f5f9;
    color: #29466b;
    font-size: 11px;
    font-weight: 600;
}

.modal-header .kategori-program {
    margin-top: 12px;
    margin-bottom: 0;
}


</style>