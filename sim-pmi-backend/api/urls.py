from django.urls import path
from . import views

urlpatterns = [
    path('', views.api_home, name='api-home'),

    # API Berita
    path('berita/', views.berita_list, name='berita-list'),
    path('berita/<slug:slug>/', views.berita_detail, name='berita-detail'),


    # API Publik Karir
    path(
        'karir/',
        views.karir_public,
        name='karir-public'
    ),


    # API Profil
    path(
        'profil/sambutan-pimpinan/',
        views.sambutan_pimpinan_public,
        name='sambutan-pimpinan-public'
    ),

    path(
        'profil/visi-misi/',
        views.visi_misi_public,
        name='visi-misi-public'

    ),

        path(
        'profil/tugas-fungsi/',
        views.tugas_fungsi_public,
        name='tugas-fungsi-public'
    ),

    # API Admin: Sambutan Pimpinan
    path(
        'admin/profil/sambutan-pimpinan/',
        views.AdminSambutanPimpinanListCreateView.as_view(),
        name='admin-sambutan-pimpinan-list-create'
    ),

    path(
        'admin/profil/sambutan-pimpinan/<int:pk>/',
        views.AdminSambutanPimpinanDetailView.as_view(),
        name='admin-sambutan-pimpinan-detail'
    ),

    # API Admin: Visi dan Misi
    path(
        'admin/profil/visi-misi/',
        views.AdminVisiMisiListCreateView.as_view(),
        name='admin-visi-misi-list-create'
    ),

    path(
        'admin/profil/visi-misi/<int:pk>/',
        views.AdminVisiMisiDetailView.as_view(),
        name='admin-visi-misi-detail'
    ),

    # API Admin: Tugas dan Fungsi
    path(
        'admin/profil/tugas-fungsi/',
        views.AdminTugasFungsiListCreateView.as_view(),
        name='admin-tugas-fungsi-list-create'
    ),

    path(
        'admin/profil/tugas-fungsi/<int:pk>/',
        views.AdminTugasFungsiDetailView.as_view(),
        name='admin-tugas-fungsi-detail'
    ),

    # API Admin Berita
    path('admin/berita/', views.AdminBeritaListCreateView.as_view(), name='admin-berita-list-create'),
    path('admin/berita/<int:pk>/', views.AdminBeritaDetailView.as_view(), name='admin-berita-detail'),

    # API Admin: Log Aktivitas (Khusus Superadmin)
    path(
        'admin/log-aktivitas/',
        views.AdminLogAktivitasListView.as_view(),
        name='admin-log-aktivitas-list'
    ),

    # API Admin: Pengaturan Karir
    path(
        'admin/karir/',
        views.AdminPengaturanKarirListCreateView.as_view(),
        name='admin-karir-list-create'
    ),
    path(
        'admin/karir/<int:pk>/',
        views.AdminPengaturanKarirDetailView.as_view(),
        name='admin-karir-detail'
    ),


    # API Authentication
    path('login/', views.login_api, name='login-api'),
    path('logout/', views.logout_api, name='logout-api'),
    path('me/', views.current_user, name='current-user'),

        # API Admin: Program SMK Go Global
    path(
        'admin/smk-go-global/program/',
        views.AdminProgramSMKGoGlobalListCreateView.as_view(),
        name='admin-program-smk-list-create'
    ),
    path(
        'admin/smk-go-global/program/<int:pk>/',
        views.AdminProgramSMKGoGlobalDetailView.as_view(),
        name='admin-program-smk-detail'
    ),

    # API Admin: Pelatihan SMK Go Global
    path(
        'admin/smk-go-global/pelatihan/',
        views.AdminPelatihanSMKGoGlobalListCreateView.as_view(),
        name='admin-pelatihan-smk-list-create'
    ),

    path(
        'admin/smk-go-global/pelatihan/<int:pk>/',
        views.AdminPelatihanSMKGoGlobalDetailView.as_view(),
        name='admin-pelatihan-smk-detail'
    ),

    # API Admin: Peserta SMK Go Global
    path(
        'admin/smk-go-global/peserta/',
        views.AdminPesertaSMKGoGlobalListCreateView.as_view(),
        name='admin-peserta-smk-list-create'
    ),
    path(
        'admin/smk-go-global/peserta/<int:pk>/',
        views.AdminPesertaSMKGoGlobalDetailView.as_view(),
        name='admin-peserta-smk-detail'
    ),



        # API Admin: Progress Terkini SMK Go Global
    path(
        'admin/smk-go-global/progress/',
        views.AdminProgressTerkiniSMKGoGlobalListCreateView.as_view(),
        name='admin-progress-smk-list-create'
    ),
    path(
        'admin/smk-go-global/progress/<int:pk>/',
        views.AdminProgressTerkiniSMKGoGlobalDetailView.as_view(),
        name='admin-progress-smk-detail'
    ),

    # API Admin: Rekap Progress Bulanan SMK Go Global
    path(
        'admin/smk-go-global/rekap-progress/',
        views.AdminRekapProgressBulananSMKGoGlobalListCreateView.as_view(),
        name='admin-rekap-progress-smk-list-create'
    ),

    # API Publik SMK Go Global
    path(
        'smk-go-global/pelatihan/',
        views.smk_go_global_pelatihan_public,
        name='smk-go-global-pelatihan-public'
    ),

    path(
        'smk-go-global/progress-public/',
        views.progress_smk_go_global_public,
        name='progress-smk-go-global-public'
    ),

    path(
        'smk-go-global/progress-bulanan-public/',
        views.progress_bulanan_smk_go_global_public,
        name='progress-bulanan-smk-go-global-public'
    ),


    # SNAPSHOT Progress
    path(
        'admin/smk-go-global/snapshot-progress/',
        views.AdminSnapshotProgressSMKGoGlobalCreateView.as_view(),
        name='admin-snapshot-progress-smk-go-global'
    ),

    # API Publik Statistik PMI
    path(
        'pmi/statistik/',
        views.statistik_pmi_public,
        name='statistik-pmi-public'
    ),

    # API Publik Daftar Tahun Informasi PMI
    path(
        'pmi/tahun/',
        views.tahun_informasi_pmi_public,
        name='tahun-informasi-pmi-public'
    ),

    # API Publik Informasi PMI
    path(
        'pmi/informasi/',
        views.informasi_pmi_public,
        name='informasi-pmi-public'
    ),

        # API Admin: Data PMI
    path(
        'admin/data-pmi/',
        views.AdminDataPMIListCreateView.as_view(),
        name='admin-data-pmi-list-create'
    ),
    path(
        'admin/data-pmi/<int:pk>/',
        views.AdminDataPMIDetailView.as_view(),
        name='admin-data-pmi-detail'
    ),

    # API Admin: Penempatan PMI
    path(
        'admin/penempatan-pmi/',
        views.AdminPenempatanPMIListCreateView.as_view(),
        name='admin-penempatan-pmi-list-create'
    ),
       path(
        'admin/penempatan-pmi/<int:pk>/',
        views.AdminPenempatanPMIDetailView.as_view(),
        name='admin-penempatan-pmi-detail'
    ),

    # API Admin: Pemulangan PMI
    path(
        'admin/pemulangan-pmi/',
        views.AdminPemulanganPMIListCreateView.as_view(),
        name='admin-pemulangan-pmi-list-create'
    ),
    path(
        'admin/pemulangan-pmi/<int:pk>/',
        views.AdminPemulanganPMIDetailView.as_view(),
        name='admin-pemulangan-pmi-detail'
    ),

    # API Admin: Pengaduan PMI
    path(
        'admin/pengaduan-pmi/',
        views.AdminPengaduanPMIListCreateView.as_view(),
        name='admin-pengaduan-pmi-list-create'
    ),
    path(
        'admin/pengaduan-pmi/<int:pk>/',
        views.AdminPengaduanPMIDetailView.as_view(),
        name='admin-pengaduan-pmi-detail'
    ),

    # API Admin: Dokumen Pendukung Pengaduan PMI
    path(
        'admin/pengaduan-pmi/<int:pengaduan_id>/dokumen/',
        views.AdminDokumenPengaduanPMIListView.as_view(),
        name='admin-dokumen-pengaduan-list'
    ),

    path(
        'admin/dokumen-pengaduan-pmi/<int:pk>/unduh/',
        views.AdminDokumenPengaduanPMIDownloadView.as_view(),
        name='admin-dokumen-pengaduan-download'
    ),

    # ==========================================
    # API ADMIN: PELATIHAN CPMI
    # ==========================================

    path(
        'admin/pelatihan-cpmi/',
        views.PelatihanCPMIViewSet.as_view({
            'get': 'list',
            'post': 'create'
        }),
        name='admin-pelatihan-cpmi-list-create'
    ),

    path(
        'admin/pelatihan-cpmi/<int:pk>/',
        views.PelatihanCPMIViewSet.as_view({
            'get': 'retrieve',
            'put': 'update',
            'patch': 'partial_update',
            'delete': 'destroy'
        }),
        name='admin-pelatihan-cpmi-detail'
    ),



    # API ADMIN: KATEGORI PEMBERDAYAAN PMI PURNA
    path(
        'admin/kategori-pemberdayaan-pmi-purna/',
        views.KategoriPemberdayaanPMIPurnaViewSet.as_view({
            'get': 'list',
            'post': 'create'
        }),
        name='admin-kategori-pemberdayaan-pmi-purna-list-create'
    ),

    path(
        'admin/kategori-pemberdayaan-pmi-purna/<int:pk>/',
        views.KategoriPemberdayaanPMIPurnaViewSet.as_view({
            'get': 'retrieve',
            'put': 'update',
            'patch': 'partial_update',
            'delete': 'destroy'
        }),
        name='admin-kategori-pemberdayaan-pmi-purna-detail'
    ),


    # ==========================================
    # API ADMIN: PEMBERDAYAAN PMI PURNA
    # ==========================================

    path(
        'admin/pemberdayaan-pmi-purna/',
        views.PemberdayaanPMIPurnaViewSet.as_view({
            'get': 'list',
            'post': 'create'
        }),
        name='admin-pemberdayaan-pmi-purna-list-create'
    ),

    path(
        'admin/pemberdayaan-pmi-purna/<int:pk>/',
        views.PemberdayaanPMIPurnaViewSet.as_view({
            'get': 'retrieve',
            'put': 'update',
            'patch': 'partial_update',
            'delete': 'destroy'
        }),
        name='admin-pemberdayaan-pmi-purna-detail'
    ),

     path(
        'pelatihan-cpmi/',
        views.PublikPelatihanCPMIViewSet.as_view({
            'get': 'list'
        }),
        name='publik-pelatihan-cpmi-list'
    ),

    path(
        'pelatihan-cpmi/<int:pk>/',
        views.PublikPelatihanCPMIViewSet.as_view({
            'get': 'retrieve'
        }),
        name='publik-pelatihan-cpmi-detail'
    ),

    path(
        'pemberdayaan-pmi-purna/',
        views.PublikPemberdayaanPMIPurnaViewSet.as_view({
            'get': 'list'
        }),
        name='publik-pemberdayaan-pmi-purna-list'
    ),

    path(
        'pemberdayaan-pmi-purna/<int:pk>/',
        views.PublikPemberdayaanPMIPurnaViewSet.as_view({
            'get': 'retrieve'
        }),
        name='publik-pemberdayaan-pmi-purna-detail'
    ),

    # ==========================================
    # API TATA CARA MENJADI PMI
    # ==========================================

    # API Publik Tata Cara PMI
    path(
        'tata-cara-pmi/',
        views.tata_cara_pmi_public,
        name='tata-cara-pmi-public'
    ),

    # API Admin: Bagian Tata Cara PMI
    path(
        'admin/tata-cara-pmi/bagian/',
        views.AdminBagianTataCaraPMIListCreateView.as_view(),
        name='admin-bagian-tata-cara-pmi-list-create'
    ),
    path(
        'admin/tata-cara-pmi/bagian/<int:pk>/',
        views.AdminBagianTataCaraPMIDetailView.as_view(),
        name='admin-bagian-tata-cara-pmi-detail'
    ),

    # API Admin: Isi Tata Cara PMI
    path(
        'admin/tata-cara-pmi/isi/',
        views.AdminIsiTataCaraPMIListCreateView.as_view(),
        name='admin-isi-tata-cara-pmi-list-create'
    ),
    path(
        'admin/tata-cara-pmi/isi/<int:pk>/',
        views.AdminIsiTataCaraPMIDetailView.as_view(),
        name='admin-isi-tata-cara-pmi-detail'
    ),


    # ==========================================
    # API ADMIN: ARSIP
    # ==========================================

    # API Admin: Klasifikasi Arsip
    path(
        'admin/arsip/klasifikasi/',
        views.AdminKlasifikasiArsipListCreateView.as_view(),
        name='admin-klasifikasi-arsip-list-create'
    ),
    path(
        'admin/arsip/klasifikasi/<int:pk>/',
        views.AdminKlasifikasiArsipDetailView.as_view(),
        name='admin-klasifikasi-arsip-detail'
    ),

    # API Admin: Daftar Arsip Aktif (Berkas)
    path(
        'admin/arsip/berkas/',
        views.AdminArsipBerkasListCreateView.as_view(),
        name='admin-arsip-berkas-list-create'
    ),
    path(
        'admin/arsip/berkas/<int:pk>/',
        views.AdminArsipBerkasDetailView.as_view(),
        name='admin-arsip-berkas-detail'
    ),

    # API Admin: Item Arsip
    path(
        'admin/arsip/item/',
        views.AdminArsipItemListCreateView.as_view(),
        name='admin-arsip-item-list-create'
    ),
    path(
        'admin/arsip/item/<int:pk>/',
        views.AdminArsipItemDetailView.as_view(),
        name='admin-arsip-item-detail'
    ),

    # API Admin: Unduh File Arsip
    path(
        'admin/arsip/item/<int:pk>/download/',
        views.AdminArsipItemDownloadView.as_view(),
        name='admin-arsip-item-download'
    ),

    path(
    'admin/arsip/statistik/',
    views.AdminStatistikArsipView.as_view(),
    name='admin-statistik-arsip'
    ),
    
]
