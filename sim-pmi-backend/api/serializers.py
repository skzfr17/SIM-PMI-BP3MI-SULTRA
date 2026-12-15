from django.db import transaction
from rest_framework import serializers
from django.utils import timezone

from .models import (
    Berita,
    SambutanPimpinan,
    VisiMisi,
    Misi,
    TugasFungsi,
    ProgramSMKGoGlobal,
    PelatihanSMKGoGlobal,
    PesertaSMKGoGlobal,
    DataPMI, 
    PenempatanPMI,
    PemulanganPMI,
    PengaduanPMI,
    PelatihanCPMI,
    KategoriPemberdayaanPMIPurna,
    PemberdayaanPMIPurna,
    DokumenPengaduanPMI,
    ProgressTerkiniSMKGoGlobal,
    RekapProgressBulananSMKGoGlobal,
    SnapshotProgressSMKGoGlobal,
    PengaturanKarir,
    IsiTataCaraPMI,
    BagianTataCaraPMI,
    LogAktivitas,

    ArsipBerkas,
    ArsipItem,
    KlasifikasiArsip,
    SuratArsip,
)


# Serializer untuk Berita Publik
class BeritaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Berita
        fields = [
            'id',
            'judul',
            'slug',
            'kategori',
            'gambar',
            'ringkasan',
            'isi',
            'sumber',
            'tanggal_publikasi',
            'created_at',
        ]


# Serializer untuk Admin Berita
class AdminBeritaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Berita
        fields = [
            'id',
            'judul',
            'slug',
            'kategori',
            'gambar',
            'ringkasan',
            'isi',
            'sumber',
            'tanggal_publikasi',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]

    def validate(self, data):
        # Ambil data lama jika sedang melakukan edit
        instance = getattr(self, 'instance', None)

        # Gabungkan data baru dengan data lama
        judul = data.get('judul', instance.judul if instance else '')
        slug = data.get('slug', instance.slug if instance else '')
        kategori = data.get('kategori', instance.kategori if instance else '')
        ringkasan = data.get('ringkasan', instance.ringkasan if instance else '')
        isi = data.get('isi', instance.isi if instance else '')
        sumber = data.get('sumber', instance.sumber if instance else '')
        status = data.get('status', instance.status if instance else 'Draft')
        tanggal = data.get(
            'tanggal_publikasi',
            instance.tanggal_publikasi if instance else None
        )

        # Validasi kolom wajib
        kolom_wajib = {
            'judul': judul,
            'slug': slug,
            'kategori': kategori,
            'ringkasan': ringkasan,
            'isi': isi,
            'sumber': sumber,
            'status': status,
        }

        for kolom, nilai in kolom_wajib.items():
            if not nilai or not str(nilai).strip():
                raise serializers.ValidationError({
                    kolom: 'Kolom ini wajib diisi.'
                })

        # Validasi tanggal publikasi
        if status == 'Published' and not tanggal:
            raise serializers.ValidationError({
                'tanggal_publikasi': 'Tanggal publikasi wajib diisi untuk berita Published.'
            })

        return data

# Serializer untuk Sambutan Pimpinan
class SambutanPimpinanSerializer(serializers.ModelSerializer):

    class Meta:
        model = SambutanPimpinan
        fields = [
            'id',
            'nama_pimpinan',
            'jabatan',
            'foto',
            'isi_sambutan',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'updated_at',
        ]

# Serializer untuk Misi
class MisiSerializer(serializers.ModelSerializer):

    class Meta:
        model = Misi
        fields = [
            'id',
            'isi_misi',
            'urutan',
        ]
        read_only_fields = ['id']



from django.db import transaction


class VisiMisiSerializer(serializers.ModelSerializer):

    daftar_misi = MisiSerializer(many=True)

    class Meta:
        model = VisiMisi
        fields = [
            'id',
            'visi',
            'daftar_misi',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'updated_at',
        ]

    @transaction.atomic
    def create(self, validated_data):
        daftar_misi_data = validated_data.pop('daftar_misi')

        visi_misi = VisiMisi.objects.create(**validated_data)

        for misi_data in daftar_misi_data:
            Misi.objects.create(
                visi_misi=visi_misi,
                **misi_data
            )

        return visi_misi

    @transaction.atomic
    def update(self, instance, validated_data):
        daftar_misi_data = validated_data.pop('daftar_misi', None)

        instance.visi = validated_data.get(
            'visi',
            instance.visi
        )
        instance.save()

        if daftar_misi_data is not None:
            instance.daftar_misi.all().delete()

            for misi_data in daftar_misi_data:
                Misi.objects.create(
                    visi_misi=instance,
                    **misi_data
                )

        return instance

    
# Serializer untuk Tugas dan Fungsi
class TugasFungsiSerializer(serializers.ModelSerializer):

    class Meta:
        model = TugasFungsi
        fields = [
            'id',
            'isi',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'updated_at',
        ]




# Serializer untuk Pengaturan Karir

# Serializer untuk Pengaturan Karir
class PengaturanKarirSerializer(serializers.ModelSerializer):
    status_pendaftaran = serializers.SerializerMethodField()

    def get_status_pendaftaran(self, obj):
        if not obj.tanggal_mulai or not obj.tanggal_selesai:
            return 'Informasi Belum Tersedia'

        tanggal_sekarang = timezone.localdate()

        if tanggal_sekarang < obj.tanggal_mulai:
            return 'Belum Dibuka'

        if tanggal_sekarang <= obj.tanggal_selesai:
            return 'Pendaftaran Dibuka'

        return 'Pendaftaran Ditutup'

    class Meta:
        model = PengaturanKarir
        fields = [
            'id',
            'judul',
            'deskripsi',
            'tanggal_mulai',
            'tanggal_selesai',
            'persyaratan',
            'tautan_lowongan',
            'status_aktif',
            'status_pendaftaran',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'status_pendaftaran',
            'updated_at',
        ]


# Serializer untuk Program SMK Go Global
class ProgramSMKGoGlobalSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProgramSMKGoGlobal
        fields = [
            'id',
            'nama_program',
            'tahun',
            'deskripsi',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]

# Serializer untuk Pelatihan SMK Go Global
class PelatihanSMKGoGlobalSerializer(serializers.ModelSerializer):

    nama_program = serializers.CharField(
        source='program.nama_program',
        read_only=True
    )

    tahun_program = serializers.IntegerField(
        source='program.tahun',
        read_only=True
    )

    class Meta:
        model = PelatihanSMKGoGlobal
        fields = [
            'id',
            'program',
            'nama_program',
            'tahun_program',
            'nama_pelatihan',
            'nama_lembaga_penyelenggara',
            'negara_tujuan',
            'deskripsi',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'nama_program',
            'tahun_program',
            'created_at',
            'updated_at',
        ]

class PesertaSMKGoGlobalPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = PesertaSMKGoGlobal
        fields = [
            'id',
            'nama_lengkap',
            'asal_kota',
            'provinsi',
            'negara_tujuan',
            'skema_penempatan',
        ]

class PelatihanSMKGoGlobalPublicSerializer(serializers.ModelSerializer):
    daftar_peserta = PesertaSMKGoGlobalPublicSerializer(
        many=True,
        read_only=True
    )
    nama_program = serializers.CharField(
        source='program.nama_program',
        read_only=True
    )

    tahun_program = serializers.IntegerField(
        source='program.tahun',
        read_only=True
    )

    jumlah_peserta = serializers.SerializerMethodField()

    class Meta:
        model = PelatihanSMKGoGlobal
        fields = [
            'id',
            'nama_pelatihan',
            'nama_lembaga_penyelenggara',
            'nama_program',
            'tahun_program',
            'negara_tujuan',
            'jumlah_peserta',
            'daftar_peserta',
        ]

    def get_jumlah_peserta(self, obj):
        return obj.daftar_peserta.count()

# Serializer untuk Peserta SMK Go Global
class PesertaSMKGoGlobalSerializer(serializers.ModelSerializer):

    nama_pelatihan = serializers.CharField(
        source='pelatihan.nama_pelatihan',
        read_only=True
    )

    tahun_program = serializers.IntegerField(
        source='pelatihan.program.tahun',
        read_only=True
    )

    class Meta:
        model = PesertaSMKGoGlobal
        fields = [
            'id',
            'pelatihan',
            'nama_pelatihan',
            'tahun_program',
            'nama_lengkap',
            'asal_kota',
            'provinsi',
            'jenis_kelamin',
            'tanggal_lahir',
            'negara_tujuan',
            'status_peserta',
            'skema_penempatan',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'nama_pelatihan',
            'tahun_program',
            'created_at',
            'updated_at',
        ]



class ProgressTerkiniSMKGoGlobalSerializer(serializers.ModelSerializer):
    tahun_program = serializers.IntegerField(
        source='pelatihan.program.tahun',
        read_only=True
    )
    nama_pelatihan = serializers.CharField(
        source='pelatihan.nama_pelatihan',
        read_only=True
    )

    nama_lembaga_penyelenggara = serializers.CharField(
        source='pelatihan.nama_lembaga_penyelenggara',
        read_only=True
    )

    negara_tujuan_pelatihan = serializers.CharField(
        source='pelatihan.negara_tujuan',
        read_only=True
    )

    class Meta:
        model = ProgressTerkiniSMKGoGlobal
        fields = '__all__'



class ProgressTerkiniSMKGoGlobalPublicSerializer(serializers.ModelSerializer):
    tahun_program = serializers.IntegerField(
        source='pelatihan.program.tahun',
        read_only=True
    )
    nama_pelatihan = serializers.CharField(
        source='pelatihan.nama_pelatihan',
        read_only=True
    )
    nama_lembaga_penyelenggara = serializers.CharField(
        source='pelatihan.nama_lembaga_penyelenggara',
        read_only=True
    )
    negara_tujuan_pelatihan = serializers.CharField(
        source='pelatihan.negara_tujuan',
        read_only=True
    )

    class Meta:
        model = ProgressTerkiniSMKGoGlobal
        fields = [
            'id',
            'pelatihan',
            'tahun_program',
            'nama_pelatihan',
            'nama_lembaga_penyelenggara',
            'negara_tujuan_pelatihan',
            'jumlah_belum_ada_p3mi',
            'jumlah_siap_penempatan',
            'jumlah_proses_penempatan',
            'jumlah_penempatan',
            'negara_penempatan',
            'status_pelatihan',
        ]

class RekapProgressBulananSMKGoGlobalSerializer(serializers.ModelSerializer):
    nama_pelatihan = serializers.CharField(
        source='pelatihan.nama_pelatihan',
        read_only=True
    )

    class Meta:
        model = RekapProgressBulananSMKGoGlobal
        fields = '__all__'


class SnapshotProgressSMKGoGlobalSerializer(serializers.ModelSerializer):
    nama_pelatihan = serializers.CharField(
        source='pelatihan.nama_pelatihan',
        read_only=True
    )

    tahun_program = serializers.IntegerField(
        source='pelatihan.program.tahun',
        read_only=True
    )

    negara_tujuan_pelatihan = serializers.CharField(
        source='pelatihan.negara_tujuan',
        read_only=True
    )

    class Meta:
        model = SnapshotProgressSMKGoGlobal
        fields = '__all__'


# Serializer untuk Data PMI
class DataPMISerializer(serializers.ModelSerializer):

    class Meta:
        model = DataPMI
        fields = [
            'id',
            'nama_lengkap',
            'nik',
            'nomor_paspor',
            'jenis_kelamin',
            'tanggal_lahir',
            'nomor_hp',
            'kabupaten_kota',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]


# Serializer untuk Penempatan PMI
class PenempatanPMISerializer(serializers.ModelSerializer):

    nama_pmi = serializers.CharField(
        source='pmi.nama_lengkap',
        read_only=True
    )

    class Meta:
        model = PenempatanPMI
        fields = [
            'id',
            'pmi',
            'nama_pmi',
            'negara_penempatan',
            'jabatan',
            'tahun_penempatan',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'nama_pmi',
            'created_at',
            'updated_at',
        ]

# Serializer untuk Pemulangan PMI

class PemulanganPMISerializer(serializers.ModelSerializer):

    nama_pmi = serializers.CharField(
        source='penempatan.pmi.nama_lengkap',
        read_only=True
    )

    negara_penempatan = serializers.CharField(
        source='penempatan.negara_penempatan',
        read_only=True
    )

    jabatan = serializers.CharField(
        source='penempatan.jabatan',
        read_only=True
    )

    tahun_penempatan = serializers.IntegerField(
        source='penempatan.tahun_penempatan',
        read_only=True
    )

    class Meta:
        model = PemulanganPMI
        fields = [
            'id',
            'penempatan',
            'nama_pmi',
            'negara_penempatan',
            'jabatan',
            'tahun_penempatan',
            'tahun_pemulangan',
            'keterangan',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'nama_pmi',
            'negara_penempatan',
            'jabatan',
            'tahun_penempatan',
            'created_at',
            'updated_at',
        ]



# Serializer untuk Pengaduan PMI
class PengaduanPMISerializer(serializers.ModelSerializer):

    nama_pmi = serializers.SerializerMethodField()
    negara_penempatan = serializers.SerializerMethodField()
    jabatan = serializers.CharField(
        source='penempatan.jabatan',
        read_only=True,
        allow_null=True
    )

    data_pmi = serializers.SerializerMethodField()
    informasi_penempatan = serializers.SerializerMethodField()

    class Meta:
        model = PengaduanPMI
        fields = [
            # INFORMASI UTAMA
            'id',
            'sumber_pengaduan',
            'tahun_pengaduan',
            'jenis_pengaduan',
            'tanggal_kejadian',
            'uraian_pengaduan',
            'harapan_penyelesaian',
            'status_penanganan',

            # RELASI PMI
            'pmi',
            'nama_pmi',
            'data_pmi',

            # RELASI PENEMPATAN
            'penempatan',
            'negara_penempatan',
            'jabatan',
            'informasi_penempatan',

            # WAKTU
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'sumber_pengaduan',
            'nama_pmi',
            'data_pmi',
            'negara_penempatan',
            'jabatan',
            'informasi_penempatan',
            'tanggal_kejadian',
            'harapan_penyelesaian',
            'created_at',
            'updated_at',
        ]

    def get_nama_pmi(self, obj):
        if obj.pmi:
            return obj.pmi.nama_lengkap

        return obj.nama_pmi or None

    def get_negara_penempatan(self, obj):
        if obj.penempatan:
            return obj.penempatan.negara_penempatan

        return obj.negara_penempatan or None

    def get_data_pmi(self, obj):
        if not obj.pmi:
            return None

        return {
            'id': obj.pmi.id,
            'nama_lengkap': obj.pmi.nama_lengkap,
            'nik': obj.pmi.nik,
            'nomor_paspor': obj.pmi.nomor_paspor,
            'jenis_kelamin': obj.pmi.jenis_kelamin,
            'tanggal_lahir': obj.pmi.tanggal_lahir,
            'nomor_hp': obj.pmi.nomor_hp,
            'kabupaten_kota': obj.pmi.kabupaten_kota,
        }

    def get_informasi_penempatan(self, obj):
        if not obj.penempatan:
            return None

        return {
            'id': obj.penempatan.id,
            'negara_penempatan': obj.penempatan.negara_penempatan,
            'jabatan': obj.penempatan.jabatan,
            'tahun_penempatan': obj.penempatan.tahun_penempatan,
        }

    def validate(self, attrs):
        pmi = attrs.get(
            'pmi',
            getattr(self.instance, 'pmi', None)
        )

        penempatan = attrs.get(
            'penempatan',
            getattr(self.instance, 'penempatan', None)
        )

        if penempatan and pmi and penempatan.pmi_id != pmi.id:
            raise serializers.ValidationError({
                'penempatan': 'Riwayat penempatan tersebut bukan milik PMI yang dipilih.'
            })

        return attrs



class DokumenPengaduanPMISerializer(serializers.ModelSerializer):
    nama_file = serializers.SerializerMethodField()
    url_unduh = serializers.SerializerMethodField()

    class Meta:
        model = DokumenPengaduanPMI
        fields = [
            'id',
            'jenis_dokumen',
            'nama_file',
            'url_unduh',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'nama_file',
            'url_unduh',
            'created_at',
        ]

    def get_nama_file(self, obj):
        return obj.file_dokumen.name.split('/')[-1]

    def get_url_unduh(self, obj):
        return f'/api/admin/dokumen-pengaduan-pmi/{obj.id}/unduh/'


# ==========================================
# PELATIHAN CPMI
# ==========================================

class PelatihanCPMISerializer(serializers.ModelSerializer):
    status_pendaftaran = serializers.ReadOnlyField()
    status_kegiatan = serializers.ReadOnlyField()

    class Meta:
        model = PelatihanCPMI
        fields = '__all__'
        read_only_fields = [
            'id',
            'status_pendaftaran',
            'status_kegiatan',
            'created_at',
            'updated_at',
        ]


# ==========================================
# PEMBERDAYAAN PMI PURNA
# ==========================================


class KategoriPemberdayaanPMIPurnaSerializer(serializers.ModelSerializer):

    class Meta:
        model = KategoriPemberdayaanPMIPurna
        fields = [
            'id',
            'nama',
            'deskripsi',
            'status_aktif',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]


class PemberdayaanPMIPurnaSerializer(serializers.ModelSerializer):
    nama_kategori = serializers.CharField(
        source='kategori.nama',
        read_only=True,
        allow_null=True
    )
    status_pendaftaran = serializers.ReadOnlyField()
    status_kegiatan = serializers.ReadOnlyField()

    class Meta:
        model = PemberdayaanPMIPurna
        fields = '__all__'
        read_only_fields = [
            'id',
            'status_pendaftaran',
            'status_kegiatan',
            'created_at',
            'updated_at',
        ]


# ==========================================
# TATA CARA MENJADI PMI
# ==========================================

class IsiTataCaraPMISerializer(serializers.ModelSerializer):

    class Meta:
        model = IsiTataCaraPMI
        fields = [
            'id',
            'bagian',
            'judul',
            'deskripsi',
            'urutan',
            'status_aktif',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]


class BagianTataCaraPMISerializer(serializers.ModelSerializer):

    daftar_isi = IsiTataCaraPMISerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = BagianTataCaraPMI
        fields = [
            'id',
            'judul',
            'deskripsi',
            'urutan',
            'status_aktif',
            'daftar_isi',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'daftar_isi',
            'created_at',
            'updated_at',
        ]

class BagianTataCaraPMIPublicSerializer(serializers.ModelSerializer):
    daftar_isi = serializers.SerializerMethodField()

    class Meta:
        model = BagianTataCaraPMI
        fields = [
            'id',
            'judul',
            'deskripsi',
            'urutan',
            'daftar_isi',
        ]

    def get_daftar_isi(self, obj):
        isi = obj.daftar_isi.filter(
            status_aktif=True
        ).order_by('urutan')

        return IsiTataCaraPMISerializer(
            isi,
            many=True
        ).data

class LogAktivitasSerializer(serializers.ModelSerializer):

    class Meta:
        model = LogAktivitas
        fields = [
            'id',
            'username',
            'role',
            'jenis_aktivitas',
            'modul',
            'keterangan',
            'waktu',
        ]
        read_only_fields = fields

# ==========================================
# ADMIN ARSIP SERIALIZERS
# ==========================================

class AdminKlasifikasiArsipSerializer(serializers.ModelSerializer):
    nama_klasifikasi_induk = serializers.SerializerMethodField()

    def get_nama_klasifikasi_induk(self, obj):
        if obj.klasifikasi_induk:
            return (
                f'{obj.klasifikasi_induk.kode_klasifikasi} - '
                f'{obj.klasifikasi_induk.jenis_arsip}'
            )

        return None

    class Meta:
        model = KlasifikasiArsip
        fields = [
            'id',
            'kode_klasifikasi',
            'jenis_arsip',
            'klasifikasi_induk',
            'nama_klasifikasi_induk',
            'klasifikasi_keamanan',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class AdminArsipBerkasSerializer(serializers.ModelSerializer):
    kode_klasifikasi = serializers.CharField(
        source='klasifikasi.kode_klasifikasi',
        read_only=True
    )

    jenis_arsip = serializers.CharField(
        source='klasifikasi.jenis_arsip',
        read_only=True
    )

    jumlah_item = serializers.IntegerField(
        source='total_item',
        read_only=True
    )

    class Meta:
        model = ArsipBerkas
        fields = [
            'id',
            'judul_berkas',
            'klasifikasi',
            'kode_klasifikasi',
            'jenis_arsip',
            'jumlah_item',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'jumlah_item',
            'created_at',
            'updated_at',
        ]

class AdminArsipItemSerializer(serializers.ModelSerializer):
    nomor_item = serializers.IntegerField(read_only=True)

    judul_berkas = serializers.CharField(
        source='berkas.judul_berkas',
        read_only=True
    )

    kode_klasifikasi = serializers.CharField(
        source='berkas.klasifikasi.kode_klasifikasi',
        read_only=True
    )

    file_arsip = serializers.FileField(
        use_url=False,
        required=False,
        allow_null=True
    )

    class Meta:
        model = ArsipItem
        fields = [
            'id',
            'berkas',
            'judul_berkas',
            'kode_klasifikasi',
            'nomor_item',
            'uraian_informasi',
            'tanggal_dokumen',
            'jumlah',
            'satuan',
            'sifat_arsip',
            'tingkat_perkembangan',
            'keterangan',
            'file_arsip',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'nomor_item',
            'created_at',
            'updated_at',
        ]

class AdminSuratArsipSerializer(serializers.ModelSerializer):
    nomor_item = serializers.IntegerField(
        source='item_arsip.nomor_item',
        read_only=True
    )
    nomor_berkas = serializers.CharField(
        source='item_arsip.berkas.nomor_berkas',
        read_only=True
    )
    judul_berkas = serializers.CharField(
        source='item_arsip.berkas.judul_berkas',
        read_only=True
    )
    kode_klasifikasi = serializers.CharField(
        source='item_arsip.berkas.klasifikasi.kode_klasifikasi',
        read_only=True
    )

    class Meta:
        model = SuratArsip
        fields = [
            'id',
            'item_arsip',
            'nomor_item',
            'nomor_berkas',
            'judul_berkas',
            'kode_klasifikasi',
            'jenis_surat',
            'nomor_surat',
            'tanggal_surat',
            'tanggal_diterima_dikirim',
            'asal_surat',
            'tujuan_surat',
            'perihal',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']