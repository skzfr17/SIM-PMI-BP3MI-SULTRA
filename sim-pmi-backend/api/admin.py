from django.contrib import admin
from .models import (
    Berita,
    DataPMI,
    PenempatanPMI,
    PemulanganPMI,
    PengaduanPMI,
    SambutanPimpinan,
    VisiMisi,
    Misi,
    TugasFungsi,
    PengaturanKarir,
    ProgramSMKGoGlobal,
    PelatihanSMKGoGlobal,
    PesertaSMKGoGlobal,
    ProgressTerkiniSMKGoGlobal,
    RekapProgressBulananSMKGoGlobal,
    KategoriPemberdayaanPMIPurna,
    PemberdayaanPMIPurna,
    BagianTataCaraPMI,
    IsiTataCaraPMI,
    LogAktivitas,
)


@admin.register(Berita)
class BeritaAdmin(admin.ModelAdmin):
    list_display = (
        'judul',
        'kategori',
        'status',
        'tanggal_publikasi',
        'created_at',
    )

    list_filter = ('kategori', 'status')
    search_fields = ('judul', 'ringkasan', 'isi')
    prepopulated_fields = {'slug': ('judul',)}


@admin.register(DataPMI)
class DataPMIAdmin(admin.ModelAdmin):
    list_display = (
        'nama_lengkap',
        'jenis_kelamin',
        'kabupaten_kota',
        'tanggal_lahir',
    )

    list_filter = ('jenis_kelamin', 'kabupaten_kota')
    search_fields = ('nama_lengkap', 'kabupaten_kota')


@admin.register(PenempatanPMI)
class PenempatanPMIAdmin(admin.ModelAdmin):
    list_display = (
        'pmi',
        'negara_penempatan',
        'jabatan',
        'tahun_penempatan',
    )

    list_filter = ('tahun_penempatan', 'negara_penempatan')
    search_fields = (
        'pmi__nama_lengkap',
        'negara_penempatan',
        'jabatan',
    )

@admin.register(PemulanganPMI)
class PemulanganPMIAdmin(admin.ModelAdmin):
    list_display = [
        'get_nama_pmi',
        'get_negara_penempatan',
        'tahun_pemulangan',
        'keterangan',
    ]

    list_filter = [
        'tahun_pemulangan',
        'penempatan__negara_penempatan',
    ]

    search_fields = [
        'penempatan__pmi__nama_lengkap',
        'penempatan__negara_penempatan',
    ]

    @admin.display(description='Nama PMI')
    def get_nama_pmi(self, obj):
        return obj.penempatan.pmi.nama_lengkap

    @admin.display(description='Negara Penempatan')
    def get_negara_penempatan(self, obj):
        return obj.penempatan.negara_penempatan
    

@admin.register(PengaduanPMI)
class PengaduanPMIAdmin(admin.ModelAdmin):
    list_display = (
        'pmi',
        'tahun_pengaduan',
        'jenis_pengaduan',
        'status_penanganan',
    )

    list_filter = ('tahun_pengaduan', 'jenis_pengaduan', 'status_penanganan')
    search_fields = (
        'pmi__nama_lengkap',
        'jenis_pengaduan',
        'uraian_pengaduan',
    )

# ==========================================
# PROFIL BP3MI
# ==========================================

@admin.register(SambutanPimpinan)
class SambutanPimpinanAdmin(admin.ModelAdmin):
    list_display = (
        'nama_pimpinan',
        'jabatan',
        'updated_at',
    )

    search_fields = (
        'nama_pimpinan',
        'jabatan',
    )


class MisiInline(admin.TabularInline):
    model = Misi
    extra = 1


@admin.register(VisiMisi)
class VisiMisiAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'updated_at',
    )

    inlines = [MisiInline]


@admin.register(TugasFungsi)
class TugasFungsiAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'updated_at',
    )

# ==========================================
# PENGATURAN KARIER
# ==========================================

@admin.register(PengaturanKarir)
class PengaturanKarirAdmin(admin.ModelAdmin):
    list_display = (
        'judul',
        'tanggal_mulai',
        'tanggal_selesai',
        'status_aktif',
        'updated_at',
    )

    list_filter = ('status_aktif',)
    search_fields = ('judul',)


# ==========================================
# SMK GO GLOBAL
# ==========================================

@admin.register(ProgramSMKGoGlobal)
class ProgramSMKGoGlobalAdmin(admin.ModelAdmin):
    list_display = (
        'nama_program',
        'tahun',
        'status',
    )

    list_filter = ('tahun', 'status')
    search_fields = ('nama_program',)


@admin.register(PelatihanSMKGoGlobal)
class PelatihanSMKGoGlobalAdmin(admin.ModelAdmin):
    list_display = (
        'nama_pelatihan',
        'program',
        'nama_lembaga_penyelenggara',
        'negara_tujuan',
        'status',
    )

    list_filter = ('program', 'status')
    search_fields = ('nama_pelatihan', 'negara_tujuan')


@admin.register(PesertaSMKGoGlobal)
class PesertaSMKGoGlobalAdmin(admin.ModelAdmin):
    list_display = (
        'nama_lengkap',
        'pelatihan',
        'asal_kota',
        'jenis_kelamin',
        'status_peserta',
    )

    list_filter = ('jenis_kelamin', 'status_peserta')
    search_fields = ('nama_lengkap', 'asal_kota')


@admin.register(ProgressTerkiniSMKGoGlobal)
class ProgressTerkiniSMKGoGlobalAdmin(admin.ModelAdmin):
    list_display = (
        'pelatihan',
        'jumlah_peserta_awal',
        'jumlah_peserta_akhir',
        'jumlah_belum_ada_p3mi',
        'jumlah_siap_penempatan',
        'jumlah_proses_penempatan',
        'jumlah_penempatan',
        'status_pelatihan',
    )

    list_filter = ('status_pelatihan',)
    search_fields = ('pelatihan__nama_pelatihan',)


@admin.register(RekapProgressBulananSMKGoGlobal)
class RekapProgressBulananSMKGoGlobalAdmin(admin.ModelAdmin):
    list_display = (
        'pelatihan',
        'bulan',
        'tahun',
        'jumlah_masuk_siap_penempatan',
        'jumlah_masuk_proses_penempatan',
        'jumlah_sudah_ditempatkan',
    )

    list_filter = ('tahun', 'bulan')
    search_fields = ('pelatihan__nama_pelatihan',)


# ==========================================
# PEMBERDAYAAN PMI PURNA
# ==========================================

@admin.register(KategoriPemberdayaanPMIPurna)
class KategoriPemberdayaanPMIPurnaAdmin(admin.ModelAdmin):
    list_display = ('nama', 'status_aktif')
    list_filter = ('status_aktif',)
    search_fields = ('nama',)


@admin.register(PemberdayaanPMIPurna)
class PemberdayaanPMIPurnaAdmin(admin.ModelAdmin):
    list_display = (
        'nama',
        'kategori',
        'status_publikasi',
        'tanggal_mulai',
        'tanggal_selesai',
    )

    list_filter = ('status_publikasi', 'kategori')
    search_fields = ('nama',)


# ==========================================
# TATA CARA MENJADI PMI
# ==========================================

@admin.register(BagianTataCaraPMI)
class BagianTataCaraPMIAdmin(admin.ModelAdmin):
    list_display = (
        'judul',
        'urutan',
        'status_aktif',
    )

    list_filter = ('status_aktif',)
    search_fields = ('judul',)


@admin.register(IsiTataCaraPMI)
class IsiTataCaraPMIAdmin(admin.ModelAdmin):
    list_display = (
        'judul',
        'bagian',
        'urutan',
        'status_aktif',
    )

    list_filter = ('status_aktif', 'bagian')
    search_fields = ('judul', 'bagian__judul')



@admin.register(LogAktivitas)
class LogAktivitasAdmin(admin.ModelAdmin):

    list_display = (
        'username',
        'role',
        'jenis_aktivitas',
        'modul',
        'keterangan',
        'waktu',
    )

    list_filter = (
        'role',
        'jenis_aktivitas',
        'modul',
        'waktu',
    )

    search_fields = (
        'username',
        'modul',
        'keterangan',
    )

    readonly_fields = (
        'username',
        'role',
        'jenis_aktivitas',
        'modul',
        'keterangan',
        'waktu',
    )

    ordering = ('-waktu',)

    def is_superadmin(self, request):
        return (
            request.user.is_superuser
            or request.user.groups.filter(
                name='Superadmin'
            ).exists()
        )

    def has_module_permission(self, request):
        return self.is_superadmin(request)

    def has_view_permission(self, request, obj=None):
        return self.is_superadmin(request)

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
