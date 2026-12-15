from .storage import PrivateMediaStorage
from django.db import models


class DataPMI(models.Model):

    JENIS_KELAMIN_CHOICES = [
        ('L', 'Laki-laki'),
        ('P', 'Perempuan'),
    ]

    nama_lengkap = models.CharField(max_length=150)
    nik = models.CharField(
        max_length=20,
        blank=True,
        default=''
    )
    nomor_paspor = models.CharField(
        max_length=50,
        blank=True,
        default=''
    )

    nomor_hp = models.CharField(
        max_length=20,
        blank=True,
        default=''
    )
    
    jenis_kelamin = models.CharField(
        max_length=1,
        choices=JENIS_KELAMIN_CHOICES
    )
    tanggal_lahir = models.DateField(null=True, blank=True)
    kabupaten_kota = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'data_pmi'
        ordering = ['nama_lengkap']

    def __str__(self):
        return self.nama_lengkap


class PenempatanPMI(models.Model):

    pmi = models.ForeignKey(
        DataPMI,
        on_delete=models.PROTECT,
        related_name='riwayat_penempatan'
    )

    negara_penempatan = models.CharField(max_length=100)
    jabatan = models.CharField(max_length=150)
    tahun_penempatan = models.PositiveIntegerField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'penempatan_pmi'
        ordering = ['-tahun_penempatan', 'pmi__nama_lengkap']

    def __str__(self):
        return f"{self.pmi.nama_lengkap} - {self.negara_penempatan} ({self.tahun_penempatan})"


class PemulanganPMI(models.Model):

    penempatan = models.ForeignKey(
    PenempatanPMI,
    on_delete=models.PROTECT,
    related_name='riwayat_pemulangan'
    )

    tahun_pemulangan = models.PositiveIntegerField()
    keterangan = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'pemulangan_pmi'
        ordering = [
            '-tahun_pemulangan',
            'penempatan__pmi__nama_lengkap'
        ]

    def __str__(self):
        return (
            f"{self.penempatan.pmi.nama_lengkap} - "
            f"{self.tahun_pemulangan}"
        )


class PengaduanPMI(models.Model):
    STATUS_CHOICES = [
        ('Baru Masuk', 'Baru Masuk'),
        ('Dalam Proses', 'Dalam Proses'),
        ('Selesai', 'Selesai'),
        ('Ditolak', 'Ditolak'),
    ]

    pmi = models.ForeignKey(
        DataPMI,
        on_delete=models.PROTECT,
        related_name='riwayat_pengaduan',
        null=True,
        blank=True
    )

    penempatan = models.ForeignKey(
        PenempatanPMI,
        on_delete=models.PROTECT,
        related_name='riwayat_pengaduan',
        null=True,
        blank=True
    )

    # DATA PELAPOR
    nama_pelapor = models.CharField(max_length=150, blank=True)
    nik_pelapor = models.CharField(max_length=20, blank=True)
    nomor_hp_pelapor = models.CharField(max_length=20, blank=True)
    email_pelapor = models.EmailField(blank=True)
    alamat_pelapor = models.TextField(blank=True)
    hubungan_dengan_pmi = models.CharField(max_length=50, blank=True)

    # DATA PMI
    nama_pmi = models.CharField(max_length=150, blank=True)
    nik_pmi = models.CharField(max_length=20, blank=True)
    nomor_paspor = models.CharField(max_length=50, blank=True)
    tempat_lahir = models.CharField(max_length=100, blank=True)
    tanggal_lahir = models.DateField(null=True, blank=True)
    jenis_kelamin = models.CharField(max_length=20, blank=True)
    kabupaten_kota_asal = models.CharField(max_length=100, blank=True)
    nomor_hp_pmi = models.CharField(max_length=20, blank=True)

    # DATA PENEMPATAN
    STATUS_KEBERANGKATAN_CHOICES = [
        ('Belum Berangkat', 'Belum Berangkat/Pra-Penempatan'),
        ('Bekerja di Luar Negeri', 'Sedang Bekerja di Luar Negeri'),
        ('Sudah Pulang', 'Sudah Pulang/Purna'),
    ]

    status_keberangkatan = models.CharField(
        max_length=50,
        choices=STATUS_KEBERANGKATAN_CHOICES,
        blank=True
    )

    negara_penempatan = models.CharField(max_length=100, blank=True)
    alamat_penempatan = models.CharField(max_length=255, blank=True)
    nama_p3mi_sponsor = models.CharField(max_length=150, blank=True)
    nama_agensi = models.CharField(max_length=150, blank=True)
    nama_majikan = models.CharField(max_length=150, blank=True)
    pihak_terlapor = models.CharField(max_length=100, blank=True)

    # DETAIL PENGADUAN
    tanggal_kejadian = models.DateField(null=True, blank=True)
    harapan_penyelesaian = models.TextField(blank=True)

    # SUMBER PENGADUAN
    SUMBER_CHOICES = [
        ('Admin', 'Admin'),
        ('Website', 'Website'),
    ]

    sumber_pengaduan = models.CharField(
        max_length=20,
        choices=SUMBER_CHOICES,
        default='Admin'
    )

    tahun_pengaduan = models.PositiveIntegerField()
    jenis_pengaduan = models.CharField(max_length=150)
    uraian_pengaduan = models.TextField()

    status_penanganan = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Dalam Proses'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'pengaduan_pmi'
        ordering = ['-tahun_pengaduan', 'pmi__nama_lengkap']

    def __str__(self):
        nama = self.pmi.nama_lengkap if self.pmi else self.nama_pmi or 'Pengaduan'
        return f"{nama} - {self.jenis_pengaduan}"

class DokumenPengaduanPMI(models.Model):
    JENIS_DOKUMEN_CHOICES = [
        ('KTP Pelapor', 'KTP Pelapor'),
        ('Identitas PMI', 'Identitas PMI'),
        ('Paspor/Visa', 'Paspor/Visa'),
        ('Perjanjian Kerja', 'Perjanjian Kerja'),
        ('Bukti Pendukung', 'Bukti Pendukung'),
        ('Lainnya', 'Lainnya'),
    ]

    pengaduan = models.ForeignKey(
        PengaduanPMI,
        on_delete=models.CASCADE,
        related_name='dokumen_pendukung'
    )

    jenis_dokumen = models.CharField(
        max_length=50,
        choices=JENIS_DOKUMEN_CHOICES
    )

    file_dokumen = models.FileField(
        storage=PrivateMediaStorage(),
        upload_to='dokumen_pengaduan/'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'dokumen_pengaduan_pmi'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.jenis_dokumen} - {self.pengaduan}"

    

class Berita(models.Model):

    KATEGORI_CHOICES = [
        ('Berita', 'Berita'),
        ('Pengumuman', 'Pengumuman'),
        ('Kegiatan', 'Kegiatan'),
        ('Informasi PMI', 'Informasi PMI'),
    ]

    STATUS_CHOICES = [
        ('Draft', 'Draft'),
        ('Published', 'Published'),
    ]

    judul = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    kategori = models.CharField(
        max_length=50,
        choices=KATEGORI_CHOICES
    )
    gambar = models.ImageField(
        upload_to='berita/',
        blank=True,
        null=True
    )
    ringkasan = models.TextField()
    isi = models.TextField()
    sumber = models.CharField(max_length=255, blank=True)
    tanggal_publikasi = models.DateTimeField(
        blank=True,
        null=True
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Draft'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.judul

    class Meta:
        db_table = 'berita'
        ordering = ['-created_at']


class SambutanPimpinan(models.Model):
    nama_pimpinan = models.CharField(max_length=255)
    jabatan = models.CharField(max_length=255)
    foto = models.ImageField(
        upload_to='profil/pimpinan/',
        blank=True,
        null=True
    )
    isi_sambutan = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nama_pimpinan

    class Meta:
        db_table = 'sambutan_pimpinan'
        verbose_name = 'Sambutan Pimpinan'
        verbose_name_plural = 'Sambutan Pimpinan'


class VisiMisi(models.Model):
    visi = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Visi BP3MI Sulawesi Tenggara"

    class Meta:
        db_table = 'visi_misi'


class Misi(models.Model):
    visi_misi = models.ForeignKey(
        VisiMisi,
        on_delete=models.CASCADE,
        related_name='daftar_misi'
    )
    isi_misi = models.TextField()
    urutan = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"Misi {self.urutan}"

    class Meta:
        db_table = 'misi'
        ordering = ['urutan']


class TugasFungsi(models.Model):
    isi = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Tugas dan Fungsi BP3MI Sulawesi Tenggara"

    class Meta:
        db_table = 'tugas_fungsi'
        verbose_name = 'Tugas dan Fungsi'
        verbose_name_plural = 'Tugas dan Fungsi'




class PengaturanKarir(models.Model):
    judul = models.CharField(max_length=255)
    deskripsi = models.TextField()
    tanggal_mulai = models.DateField(null=True, blank=True)
    tanggal_selesai = models.DateField(null=True, blank=True)
    persyaratan = models.TextField(blank=True, default='')
    tautan_lowongan = models.URLField(max_length=500)
    status_aktif = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.judul

    class Meta:
        db_table = 'pengaturan_karir'
        verbose_name = 'Karir'
        verbose_name_plural = 'Data Karir'



#Program SMK Go Global
class ProgramSMKGoGlobal(models.Model):
    nama_program = models.CharField(max_length=255)
    tahun = models.PositiveIntegerField()
    deskripsi = models.TextField(blank=True)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.nama_program} {self.tahun}"

    class Meta:
        db_table = 'program_smk_go_global'
        ordering = ['-tahun']
        verbose_name = 'Program SMK Go Global'
        verbose_name_plural = 'Program SMK Go Global'

class PelatihanSMKGoGlobal(models.Model):
    program = models.ForeignKey(
        ProgramSMKGoGlobal,
        on_delete=models.PROTECT,
        related_name='daftar_pelatihan'
    )
    nama_pelatihan = models.CharField(max_length=255)
    nama_lembaga_penyelenggara = models.CharField(max_length=255, blank=True)
    negara_tujuan = models.CharField(max_length=100, blank=True)
    deskripsi = models.TextField(blank=True)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nama_pelatihan

    class Meta:
        db_table = 'pelatihan_smk_go_global'
        ordering = ['nama_pelatihan']
        verbose_name = 'Pelatihan SMK Go Global'
        verbose_name_plural = 'Pelatihan SMK Go Global'


class PesertaSMKGoGlobal(models.Model):
    JENIS_KELAMIN_CHOICES = [
        ('L', 'Laki-laki'),
        ('P', 'Perempuan'),
    ]

    STATUS_PESERTA_CHOICES = [
        ('Selesai Pelatihan', 'Selesai Pelatihan'),
        ('Mengundurkan Diri', 'Mengundurkan Diri'),
    ]

    pelatihan = models.ForeignKey(
        PelatihanSMKGoGlobal,
        on_delete=models.PROTECT,
        related_name='daftar_peserta'
    )
    
    nama_lengkap = models.CharField(max_length=255)
    asal_kota = models.CharField(max_length=100, blank=True)
    provinsi = models.CharField(max_length=100, blank=True)
    skema_penempatan = models.CharField(max_length=150, blank=True)


    jenis_kelamin = models.CharField(
        max_length=1,
        choices=JENIS_KELAMIN_CHOICES,
        blank=True
    )
    tanggal_lahir = models.DateField(blank=True, null=True)
    negara_tujuan = models.CharField(max_length=100, blank=True)
    status_peserta = models.CharField(
        max_length=30,
        choices=STATUS_PESERTA_CHOICES,
        default='Selesai Pelatihan'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nama_lengkap

    class Meta:
        db_table = 'peserta_smk_go_global'
        ordering = ['nama_lengkap']
        verbose_name = 'Peserta SMK Go Global'
        verbose_name_plural = 'Peserta SMK Go Global'


class ProgressTerkiniSMKGoGlobal(models.Model):
    STATUS_CHOICES = [
        ('Sedang Pelatihan', 'Sedang Pelatihan'),
        ('Selesai Pelatihan', 'Selesai Pelatihan'),
    ]

    pelatihan = models.OneToOneField(
        PelatihanSMKGoGlobal,
        on_delete=models.PROTECT,
        related_name='progress'
    )

    # Jumlah peserta pelatihan
    jumlah_peserta_awal = models.PositiveIntegerField(default=0)
    jumlah_peserta_akhir = models.PositiveIntegerField(default=0)

    # Kondisi peserta terkini
    jumlah_belum_ada_p3mi = models.PositiveIntegerField(default=0)
    jumlah_siap_penempatan = models.PositiveIntegerField(default=0)
    jumlah_proses_penempatan = models.PositiveIntegerField(default=0)
    jumlah_penempatan = models.PositiveIntegerField(default=0)

    negara_penempatan = models.CharField(
        max_length=255,
        blank=True
    )

    status_pelatihan = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Sedang Pelatihan'
    )

    class Meta:
        db_table = 'progress_terkini_smk_go_global'
        verbose_name = 'Progress Terkini SMK Go Global'
        verbose_name_plural = 'Progress Terkini SMK Go Global'

    def __str__(self):
        return f'Progress - {self.pelatihan.nama_pelatihan}'


class RekapProgressBulananSMKGoGlobal(models.Model):
    BULAN_CHOICES = [
        (1, 'Januari'),
        (2, 'Februari'),
        (3, 'Maret'),
        (4, 'April'),
        (5, 'Mei'),
        (6, 'Juni'),
        (7, 'Juli'),
        (8, 'Agustus'),
        (9, 'September'),
        (10, 'Oktober'),
        (11, 'November'),
        (12, 'Desember'),
    ]

    pelatihan = models.ForeignKey(
        PelatihanSMKGoGlobal,
        on_delete=models.PROTECT,
        related_name='rekap_progress_bulanan'
    )

    bulan = models.PositiveSmallIntegerField(
        choices=BULAN_CHOICES
    )
    tahun = models.PositiveIntegerField()

    # Jumlah peserta yang masuk ke setiap tahapan
    jumlah_masuk_siap_penempatan = models.PositiveIntegerField(default=0)
    jumlah_masuk_proses_penempatan = models.PositiveIntegerField(default=0)
    jumlah_sudah_ditempatkan = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'rekap_progress_bulanan_smk_go_global'
        ordering = ['-tahun', '-bulan']
        constraints = [
            models.UniqueConstraint(
                fields=['pelatihan', 'bulan', 'tahun'],
                name='unique_rekap_progress_pelatihan_bulanan'
            )
        ]
        verbose_name = 'Rekap Progress Bulanan SMK Go Global'
        verbose_name_plural = 'Rekap Progress Bulanan SMK Go Global'

    def __str__(self):
        return (
            f'{self.pelatihan.nama_pelatihan} '
            f'- {self.bulan}/{self.tahun}'
        )



class SnapshotProgressSMKGoGlobal(models.Model):
    BULAN_CHOICES = [
        (1, 'Januari'),
        (2, 'Februari'),
        (3, 'Maret'),
        (4, 'April'),
        (5, 'Mei'),
        (6, 'Juni'),
        (7, 'Juli'),
        (8, 'Agustus'),
        (9, 'September'),
        (10, 'Oktober'),
        (11, 'November'),
        (12, 'Desember'),
    ]

    pelatihan = models.ForeignKey(
        PelatihanSMKGoGlobal,
        on_delete=models.PROTECT,
        related_name='snapshot_progress'
    )

    bulan = models.PositiveSmallIntegerField(
        choices=BULAN_CHOICES
    )
    tahun = models.PositiveIntegerField()

    jumlah_belum_ada_p3mi = models.PositiveIntegerField(default=0)
    jumlah_siap_penempatan = models.PositiveIntegerField(default=0)
    jumlah_proses_penempatan = models.PositiveIntegerField(default=0)
    jumlah_penempatan = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'snapshot_progress_smk_go_global'
        ordering = ['-tahun', '-bulan']
        constraints = [
            models.UniqueConstraint(
                fields=['pelatihan', 'bulan', 'tahun'],
                name='unique_snapshot_progress_pelatihan_bulanan'
            )
        ]
        verbose_name = 'Snapshot Progress SMK Go Global'
        verbose_name_plural = 'Snapshot Progress SMK Go Global'

    def __str__(self):
        return (
            f'{self.pelatihan.nama_pelatihan} '
            f'- {self.bulan}/{self.tahun}'
        )


# ==========================================
# PELATIHAN CPMI
# ==========================================

from django.utils import timezone


class PelatihanCPMI(models.Model):

    STATUS_PUBLIKASI_CHOICES = [
        ('Draft', 'Draft'),
        ('Published', 'Published'),
    ]

    nama = models.CharField(max_length=255)
    ringkasan = models.TextField()
    deskripsi = models.TextField()

    persyaratan = models.TextField(blank=True)

    tanggal_buka = models.DateField(null=True, blank=True)
    tanggal_tutup = models.DateField(null=True, blank=True)

    tanggal_mulai = models.DateField(null=True, blank=True)
    tanggal_selesai = models.DateField(null=True, blank=True)

    lokasi = models.CharField(max_length=255, blank=True)

    gambar = models.ImageField(
        upload_to='pelatihan_cpmi/',
        blank=True,
        null=True
    )

    link_pendaftaran = models.URLField(blank=True)
    link_informasi = models.URLField(blank=True)

    status_publikasi = models.CharField(
        max_length=20,
        choices=STATUS_PUBLIKASI_CHOICES,
        default='Draft'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def status_pendaftaran(self):
        hari_ini = timezone.localdate()

        if not self.tanggal_buka or not self.tanggal_tutup:
            return 'Informasi Belum Tersedia'

        if hari_ini < self.tanggal_buka:
            return 'Belum Dibuka'
        elif hari_ini <= self.tanggal_tutup:
            return 'Pendaftaran Dibuka'
        else:
            return 'Pendaftaran Ditutup'

    @property
    def status_kegiatan(self):
        hari_ini = timezone.localdate()

        if not self.tanggal_mulai or not self.tanggal_selesai:
            return 'Informasi Belum Tersedia'

        if hari_ini < self.tanggal_mulai:
            return 'Akan Datang'
        elif hari_ini <= self.tanggal_selesai:
            return 'Berlangsung'
        else:
            return 'Selesai'

    def __str__(self):
        return self.nama

    class Meta:
        db_table = 'pelatihan_cpmi'
        ordering = ['-created_at']
        verbose_name = 'Pelatihan CPMI'
        verbose_name_plural = 'Pelatihan CPMI'

# ==========================================
# PEMBERDAYAAN PMI PURNA
# ==========================================

class KategoriPemberdayaanPMIPurna(models.Model):
    nama = models.CharField(max_length=100, unique=True)
    deskripsi = models.TextField(blank=True)
    status_aktif = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nama

    class Meta:
        db_table = 'kategori_pemberdayaan_pmi_purna'
        ordering = ['nama']
        verbose_name = 'Kategori Pemberdayaan PMI Purna'
        verbose_name_plural = 'Kategori Pemberdayaan PMI Purna'


class PemberdayaanPMIPurna(models.Model):

    STATUS_PUBLIKASI_CHOICES = [
        ('Draft', 'Draft'),
        ('Published', 'Published'),
    ]

    nama = models.CharField(max_length=255)

    kategori = models.ForeignKey(
        KategoriPemberdayaanPMIPurna,
        on_delete=models.PROTECT,
        related_name='daftar_program',
        null=True,
        blank=True
    )

    ringkasan = models.TextField()
    deskripsi = models.TextField()

    persyaratan = models.TextField(blank=True)

    tanggal_buka = models.DateField(null=True, blank=True)
    tanggal_tutup = models.DateField(null=True, blank=True)

    tanggal_mulai = models.DateField(null=True, blank=True)
    tanggal_selesai = models.DateField(null=True, blank=True)

    lokasi = models.CharField(max_length=255, blank=True)

    gambar = models.ImageField(
        upload_to='pemberdayaan_pmi_purna/',
        blank=True,
        null=True
    )

    link_pendaftaran = models.URLField(blank=True)

    status_publikasi = models.CharField(
        max_length=20,
        choices=STATUS_PUBLIKASI_CHOICES,
        default='Draft'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def status_pendaftaran(self):
        hari_ini = timezone.localdate()

        if not self.tanggal_buka or not self.tanggal_tutup:
            return 'Informasi Belum Tersedia'

        if hari_ini < self.tanggal_buka:
            return 'Belum Dibuka'
        elif hari_ini <= self.tanggal_tutup:
            return 'Pendaftaran Dibuka'
        else:
            return 'Pendaftaran Ditutup'

    @property
    def status_kegiatan(self):
        hari_ini = timezone.localdate()

        if not self.tanggal_mulai or not self.tanggal_selesai:
            return 'Informasi Belum Tersedia'

        if hari_ini < self.tanggal_mulai:
            return 'Akan Datang'
        elif hari_ini <= self.tanggal_selesai:
            return 'Berlangsung'
        else:
            return 'Selesai'

    def __str__(self):
        return self.nama

    class Meta:
        db_table = 'pemberdayaan_pmi_purna'
        ordering = ['-created_at']
        verbose_name = 'Pemberdayaan PMI Purna'
        verbose_name_plural = 'Pemberdayaan PMI Purna'




# ==========================================
# TATA CARA MENJADI PMI
# ==========================================

class BagianTataCaraPMI(models.Model):
    judul = models.CharField(max_length=255)
    deskripsi = models.TextField(blank=True)

    urutan = models.PositiveIntegerField(default=1)
    status_aktif = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.judul

    class Meta:
        db_table = 'bagian_tata_cara_pmi'
        ordering = ['urutan']
        verbose_name = 'Bagian Tata Cara PMI'
        verbose_name_plural = 'Bagian Tata Cara PMI'


class IsiTataCaraPMI(models.Model):
    bagian = models.ForeignKey(
        BagianTataCaraPMI,
        on_delete=models.CASCADE,
        related_name='daftar_isi'
    )

    judul = models.CharField(max_length=255)
    deskripsi = models.TextField(blank=True)

    urutan = models.PositiveIntegerField(default=1)
    status_aktif = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.bagian.judul} - {self.judul}'

    class Meta:
        db_table = 'isi_tata_cara_pmi'
        ordering = ['urutan']
        verbose_name = 'Isi Tata Cara PMI'
        verbose_name_plural = 'Isi Tata Cara PMI'

#LOG AKTIVITAS ADMIN

class LogAktivitas(models.Model):

    JENIS_AKTIVITAS_CHOICES = [
        ('LOGIN', 'Login'),
        ('LOGOUT', 'Logout'),
        ('TAMBAH', 'Menambahkan Data'),
        ('UBAH', 'Mengubah Data'),
        ('HAPUS', 'Menghapus Data'),
    ]

    username = models.CharField(max_length=150)
    role = models.CharField(max_length=100, blank=True)

    jenis_aktivitas = models.CharField(
        max_length=20,
        choices=JENIS_AKTIVITAS_CHOICES
    )

    modul = models.CharField(max_length=100)
    keterangan = models.TextField(blank=True)

    waktu = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'log_aktivitas'
        ordering = ['-waktu']
        verbose_name = 'Log Aktivitas'
        verbose_name_plural = 'Log Aktivitas'

    def __str__(self):
        return f'{self.username} - {self.jenis_aktivitas} - {self.modul}'



# ==========================================
# ADMIN ARSIP
# ==========================================

class KlasifikasiArsip(models.Model):
    kode_klasifikasi = models.CharField(max_length=50, unique=True)
    jenis_arsip = models.CharField(max_length=255)

    klasifikasi_induk = models.ForeignKey(
        'self',
        on_delete=models.PROTECT,
        related_name='sub_klasifikasi',
        null=True,
        blank=True
    )

    klasifikasi_keamanan = models.CharField(
        max_length=100,
        default='Biasa/Terbuka'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'klasifikasi_arsip'
        ordering = ['kode_klasifikasi']

    def __str__(self):
        return f'{self.kode_klasifikasi} - {self.jenis_arsip}'


class ArsipBerkas(models.Model):
    judul_berkas = models.CharField(max_length=255)

    klasifikasi = models.ForeignKey(
        KlasifikasiArsip,
        on_delete=models.PROTECT,
        related_name='daftar_berkas'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'arsip_berkas'
        ordering = ['judul_berkas']

    def __str__(self):
        return self.judul_berkas

    @property
    def jumlah_item(self):
        return self.daftar_item.count()
    

class ArsipItem(models.Model):
    TINGKAT_PERKEMBANGAN_CHOICES = [
        ('Asli', 'Asli'),
        ('Copy', 'Copy'),
        ('Asli dan Copy', 'Asli dan Copy'),
    ]

    berkas = models.ForeignKey(
        ArsipBerkas,
        on_delete=models.PROTECT,
        related_name='daftar_item'
    )

    uraian_informasi = models.TextField()
    tanggal_dokumen = models.DateField()

    jumlah = models.PositiveIntegerField(default=1)

    satuan = models.CharField(
        max_length=50,
        default='Lembar'
    )

    sifat_arsip = models.CharField(
        max_length=100,
        default='Biasa/Terbuka'
    )

    tingkat_perkembangan = models.CharField(
        max_length=30,
        choices=TINGKAT_PERKEMBANGAN_CHOICES,
        default='Asli'
    )

    keterangan = models.TextField(blank=True)

    file_arsip = models.FileField(
        storage=PrivateMediaStorage(),
        upload_to='arsip/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'arsip_item'
        ordering = ['tanggal_dokumen', 'id']

    def __str__(self):
        return f'{self.berkas.judul_berkas} - Item {self.nomor_item}'

    @property
    def nomor_item(self):
        from django.db.models import Q

        return self.berkas.daftar_item.filter(
            Q(tanggal_dokumen__lt=self.tanggal_dokumen)
            | Q(
                tanggal_dokumen=self.tanggal_dokumen,
                id__lte=self.id
            )
        ).count()


class SuratArsip(models.Model):

    JENIS_SURAT_CHOICES = [
        ('Masuk', 'Surat Masuk'),
        ('Keluar', 'Surat Keluar'),
    ]

    item_arsip = models.OneToOneField(
        ArsipItem,
        on_delete=models.PROTECT,
        related_name='data_surat'
    )

    jenis_surat = models.CharField(
        max_length=10,
        choices=JENIS_SURAT_CHOICES
    )

    nomor_surat = models.CharField(max_length=150)
    tanggal_surat = models.DateField()

    tanggal_diterima_dikirim = models.DateField(
        null=True,
        blank=True
    )

    asal_surat = models.CharField(max_length=255, blank=True)
    tujuan_surat = models.CharField(max_length=255, blank=True)

    perihal = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'surat_arsip'
        ordering = ['-tanggal_surat']
        verbose_name = 'Surat Arsip'
        verbose_name_plural = 'Surat Arsip'

    def __str__(self):
        return f'{self.jenis_surat} - {self.nomor_surat}'


