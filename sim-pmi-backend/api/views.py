from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate
from django.db.models import Count, Q
from django.db import transaction
import os
from django.http import FileResponse
from django.db.models.deletion import ProtectedError
from django.db.models.functions import TruncMonth
from django.utils import timezone


from rest_framework import viewsets
from rest_framework import status
from rest_framework.decorators import (
    api_view,
    permission_classes,
    authentication_classes,
)

from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
    IsAuthenticated,
)
from rest_framework.authentication import SessionAuthentication
from knox.auth import TokenAuthentication
from knox.models import AuthToken
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser


from .models import (
    Berita,
    SambutanPimpinan,
    VisiMisi,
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

    KlasifikasiArsip,
    ArsipItem,
    ArsipBerkas,
    SuratArsip,
)

from .serializers import (
    BeritaSerializer,
    AdminBeritaSerializer,
    SambutanPimpinanSerializer,
    VisiMisiSerializer,
    TugasFungsiSerializer,
    ProgramSMKGoGlobalSerializer,
    PelatihanSMKGoGlobalSerializer,
    PelatihanSMKGoGlobalPublicSerializer,
    PesertaSMKGoGlobalSerializer,
    DataPMISerializer,
    PenempatanPMISerializer,
    PemulanganPMISerializer,
    PengaduanPMISerializer,
    PelatihanCPMISerializer,
    KategoriPemberdayaanPMIPurnaSerializer,
    PemberdayaanPMIPurnaSerializer,
    DokumenPengaduanPMISerializer,
    ProgressTerkiniSMKGoGlobalSerializer,
    ProgressTerkiniSMKGoGlobalPublicSerializer,
    RekapProgressBulananSMKGoGlobalSerializer,
    SnapshotProgressSMKGoGlobalSerializer,
    PengaturanKarirSerializer,
    BagianTataCaraPMISerializer,
    IsiTataCaraPMISerializer,
    BagianTataCaraPMIPublicSerializer,
    LogAktivitasSerializer,

    AdminKlasifikasiArsipSerializer,
    AdminArsipItemSerializer,
    AdminArsipBerkasSerializer,
    
    )


from .permission import HasModelPermission, IsSuperadmin

# DOKUMEN
def validasi_dokumen_pengaduan(files):
    ekstensi_diizinkan = ['.jpg', '.jpeg', '.png', '.pdf']
    ukuran_maksimal = 2 * 1024 * 1024  # 2 MB

    for file in files:
        nama_file = file.name.lower()

        if not any(nama_file.endswith(ext) for ext in ekstensi_diizinkan):
            return f"Format file {file.name} tidak diizinkan."

        if file.size > ukuran_maksimal:
            return f"Ukuran file {file.name} melebihi 2 MB."

    return None


@api_view(['GET'])
@permission_classes([AllowAny])
def api_home(request):
    return Response({
        'status': 'success',
        'message': 'Selamat datang di API SIM PMI BP3MI Sulawesi Tenggara',
        'system': 'Sistem Informasi Manajemen PMI',
        'version': '1.0.0'
    })


# API untuk mengambil daftar berita
@api_view(['GET'])
@permission_classes([AllowAny])
def berita_list(request):
    berita = Berita.objects.filter(
        status='Published'
    ).order_by('-tanggal_publikasi')

    serializer = BeritaSerializer(
        berita,
        many=True,
        context={'request': request}
    )

    return Response(serializer.data)


# API untuk mengambil detail berita
@api_view(['GET'])
@permission_classes([AllowAny])
def berita_detail(request, slug):
    berita = get_object_or_404(
        Berita,
        slug=slug,
        status='Published'
    )

    serializer = BeritaSerializer(
        berita,
        context={'request': request}
    )

    return Response(serializer.data)

# API Publik: Tugas dan Fungsi
@api_view(['GET'])
@permission_classes([AllowAny])
def tugas_fungsi_public(request):
    tugas_fungsi = TugasFungsi.objects.first()

    if not tugas_fungsi:
        return Response(None)

    serializer = TugasFungsiSerializer(
        tugas_fungsi,
        context={'request': request}
    )

    return Response(serializer.data)

# API Publik: Sambutan Pimpinan
@api_view(['GET'])
@permission_classes([AllowAny])
def sambutan_pimpinan_public(request):
    pimpinan = SambutanPimpinan.objects.first()

    if not pimpinan:
        return Response(None)

    serializer = SambutanPimpinanSerializer(
        pimpinan,
        context={'request': request}
    )

    return Response(serializer.data)

# API Publik: Visi dan Misi
@api_view(['GET'])
@permission_classes([AllowAny])
def visi_misi_public(request):
    visi_misi = VisiMisi.objects.prefetch_related(
        'daftar_misi'
    ).first()

    if not visi_misi:
        return Response(None)

    serializer = VisiMisiSerializer(
        visi_misi,
        context={'request': request}
    )

    return Response(serializer.data)



# API Publik: Pengaturan Karir
@api_view(['GET'])
@permission_classes([AllowAny])
def karir_public(request):
    pengaturan = PengaturanKarir.objects.filter(
        status_aktif=True
    ).order_by('-updated_at')

    serializer = PengaturanKarirSerializer(
        pengaturan,
        many=True,
        context={'request': request}
    )

    return Response(serializer.data)


# API Admin: Melihat dan Menambah Pengaturan Karir

# API Admin: Melihat dan Menambah Pengaturan Karir
class AdminPengaturanKarirListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pengaturankarir'

    def get(self, request):
        pengaturan = PengaturanKarir.objects.all().order_by('-updated_at')
        serializer = PengaturanKarirSerializer(pengaturan, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PengaturanKarirSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Pengaturan Karier',
                keterangan='Menambahkan pengaturan karier.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Edit dan Hapus Pengaturan Karir
class AdminPengaturanKarirDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pengaturankarir'

    def get_object(self, pk):
        return get_object_or_404(
            PengaturanKarir,
            pk=pk
        )

    def put(self, request, pk):
        pengaturan = self.get_object(pk)

        serializer = PengaturanKarirSerializer(
            pengaturan,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Pengaturan Karier',
                keterangan='Mengubah pengaturan karier.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        pengaturan = self.get_object(pk)

        serializer = PengaturanKarirSerializer(
            pengaturan,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Pengaturan Karier',
                keterangan='Mengubah pengaturan karier.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        pengaturan = self.get_object(pk)
        pengaturan.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Pengaturan Karier',
            keterangan='Menghapus pengaturan karier.'
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


# API Admin: Melihat dan Menambah Sambutan Pimpinan
class AdminSambutanPimpinanListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'sambutanpimpinan'

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]

    def get(self, request):
        pimpinan = SambutanPimpinan.objects.first()

        if not pimpinan:
            return Response(None)

        serializer = SambutanPimpinanSerializer(
            pimpinan,
            context={'request': request}
        )

        return Response(serializer.data)

    def post(self, request):
        if SambutanPimpinan.objects.exists():
            return Response(
                {
                    'message': 'Data Sambutan Pimpinan sudah tersedia. Silakan edit data yang ada.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = SambutanPimpinanSerializer(
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():
            pimpinan = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Sambutan Pimpinan',
                keterangan='Menambahkan data Sambutan Pimpinan.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

# API Admin: Edit dan Hapus Sambutan Pimpinan
class AdminSambutanPimpinanDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'sambutanpimpinan'

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]

    def get_object(self, pk):
        return get_object_or_404(
            SambutanPimpinan,
            pk=pk
        )

    def put(self, request, pk):
        pimpinan = self.get_object(pk)

        serializer = SambutanPimpinanSerializer(
            pimpinan,
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Sambutan Pimpinan',
                keterangan='Mengubah data Sambutan Pimpinan.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        pimpinan = self.get_object(pk)

        serializer = SambutanPimpinanSerializer(
            pimpinan,
            data=request.data,
            partial=True,
            context={'request': request}
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Sambutan Pimpinan',
                keterangan='Mengubah data Sambutan Pimpinan.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        pimpinan = self.get_object(pk)

        pimpinan.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Sambutan Pimpinan',
            keterangan='Menghapus data Sambutan Pimpinan.'
            )

        return Response(
            {'message': 'Data Sambutan Pimpinan berhasil dihapus.'},
            status=status.HTTP_200_OK
        )



# API Admin: Melihat dan Menambah Visi dan Misi
class AdminVisiMisiListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'visimisi'

    def get(self, request):
        visi_misi = VisiMisi.objects.prefetch_related(
            'daftar_misi'
        ).first()

        if not visi_misi:
            return Response(None)

        serializer = VisiMisiSerializer(visi_misi)

        return Response(serializer.data)

    def post(self, request):
        if VisiMisi.objects.exists():
            return Response(
                {
                    'message': 'Data Visi dan Misi sudah tersedia. Silakan edit data yang ada.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = VisiMisiSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Visi dan Misi',
                keterangan='Menambahkan data Visi dan Misi.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Edit dan Hapus Visi dan Misi
class AdminVisiMisiDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'visimisi'

    def get_object(self, pk):
        return get_object_or_404(
            VisiMisi.objects.prefetch_related('daftar_misi'),
            pk=pk
        )

    def put(self, request, pk):
        visi_misi = self.get_object(pk)

        serializer = VisiMisiSerializer(
            visi_misi,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Visi dan Misi',
                keterangan='Mengubah data Visi dan Misi.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        visi_misi = self.get_object(pk)

        serializer = VisiMisiSerializer(
            visi_misi,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Visi dan Misi',
                keterangan='Mengubah data Visi dan Misi.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        visi_misi = self.get_object(pk)
        visi_misi.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Visi dan Misi',
            keterangan='Menghapus data Visi dan Misi.'
        )

        return Response(
            {'message': 'Data Visi dan Misi berhasil dihapus.'},
            status=status.HTTP_200_OK
        )


# API Admin: Melihat dan Menambah Tugas dan Fungsi

# API Admin: Melihat dan Menambah Tugas dan Fungsi
class AdminTugasFungsiListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'tugasfungsi'

    def get(self, request):
        tugas_fungsi = TugasFungsi.objects.first()

        if not tugas_fungsi:
            return Response(None)

        serializer = TugasFungsiSerializer(tugas_fungsi)

        return Response(serializer.data)

    def post(self, request):
        if TugasFungsi.objects.exists():
            return Response(
                {
                    'message': 'Data Tugas dan Fungsi sudah tersedia. Silakan edit data yang ada.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = TugasFungsiSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Tugas dan Fungsi',
                keterangan='Menambahkan data Tugas dan Fungsi.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Edit dan Hapus Tugas dan Fungsi
class AdminTugasFungsiDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'tugasfungsi'

    def get_object(self, pk):
        return get_object_or_404(
            TugasFungsi,
            pk=pk
        )

    def put(self, request, pk):
        tugas_fungsi = self.get_object(pk)

        serializer = TugasFungsiSerializer(
            tugas_fungsi,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Tugas dan Fungsi',
                keterangan='Mengubah data Tugas dan Fungsi.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        tugas_fungsi = self.get_object(pk)

        serializer = TugasFungsiSerializer(
            tugas_fungsi,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Tugas dan Fungsi',
                keterangan='Mengubah data Tugas dan Fungsi.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        tugas_fungsi = self.get_object(pk)
        tugas_fungsi.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Tugas dan Fungsi',
            keterangan='Menghapus data Tugas dan Fungsi.'
        )

        return Response(
            {'message': 'Data Tugas dan Fungsi berhasil dihapus.'},
            status=status.HTTP_200_OK
        )


# API untuk Login
@api_view(['POST'])
@permission_classes([AllowAny])
def login_api(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({
            'status': 'error',
            'message': 'Username dan password wajib diisi.'
        }, status=status.HTTP_400_BAD_REQUEST)

    user = authenticate(
        request,
        username=username,
        password=password
    )

    if user is None:
        return Response({
            'status': 'error',
            'message': 'Username atau password salah.'
        }, status=status.HTTP_401_UNAUTHORIZED)

    instance, token = AuthToken.objects.create(user=user)

    roles = list(
        user.groups.values_list('name', flat=True)
    )

    # Mencatat aktivitas login
    LogAktivitas.objects.create(
        username=user.username,
        role=', '.join(roles),
        jenis_aktivitas='LOGIN',
        modul='Autentikasi',
        keterangan='Pengguna berhasil login.'
    )

    return Response({
        'status': 'success',
        'message': 'Login berhasil.',
        'token': token,
        'username': user.username,
        'roles': roles
    })



# API untuk Logout
@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def logout_api(request):

    # Menghapus hanya token pada sesi/perangkat ini
    request._auth.delete()

    # Mencatat aktivitas logout
    LogAktivitas.objects.create(
        username=request.user.username,
        role=', '.join(
            request.user.groups.values_list('name', flat=True)
        ),
        jenis_aktivitas='LOGOUT',
        modul='Autentikasi',
        keterangan='Pengguna berhasil logout.'
    )

    return Response({
        'status': 'success',
        'message': 'Logout berhasil.'
    })


# API untuk memeriksa sesi pengguna
@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def current_user(request):
    user = request.user

    return Response({
        'status': 'success',
        'username': user.username,
        'roles': list(
            user.groups.values_list('name', flat=True)
        ),
        'is_superuser': user.is_superuser
    })


# API Admin: Daftar dan Tambah Berita
class AdminBeritaListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'berita'

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]

    def get(self, request):
        berita = Berita.objects.all().order_by('-created_at')

        serializer = AdminBeritaSerializer(
            berita,
            many=True,
            context={'request': request}
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = AdminBeritaSerializer(
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():
            berita = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Berita',
                keterangan=f'Menambahkan berita: {berita.judul}'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Detail, Edit, dan Hapus Berita
class AdminBeritaDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'berita'

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]

    def get_object(self, pk):
        return get_object_or_404(Berita, pk=pk)

    def get(self, request, pk):
        berita = self.get_object(pk)

        serializer = AdminBeritaSerializer(
            berita,
            context={'request': request}
        )

        return Response(serializer.data)

    def put(self, request, pk):
        berita = self.get_object(pk)

        serializer = AdminBeritaSerializer(
            berita,
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():
            berita = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Berita',
                keterangan=f'Mengubah berita: {berita.judul}'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        berita = self.get_object(pk)

        serializer = AdminBeritaSerializer(
            berita,
            data=request.data,
            partial=True,
            context={'request': request}
        )

        if serializer.is_valid():
            berita = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Berita',
                keterangan=f'Mengubah berita: {berita.judul}'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        berita = self.get_object(pk)

        # Simpan judul sebelum data dihapus
        judul_berita = berita.judul

        berita.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Berita',
            keterangan=f'Menghapus berita: {judul_berita}'
        )

        return Response(
            {'message': 'Berita berhasil dihapus.'},
            status=status.HTTP_200_OK
        )

# API Admin: Daftar dan Tambah Program SMK Go Global

# API Admin: Daftar dan Tambah Program SMK Go Global
class AdminProgramSMKGoGlobalListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'programsmkgoglobal'

    def get(self, request):
        program = ProgramSMKGoGlobal.objects.all()

        serializer = ProgramSMKGoGlobalSerializer(
            program,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = ProgramSMKGoGlobalSerializer(
            data=request.data
        )

        if serializer.is_valid():
            program = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Program SMK Go Global',
                keterangan='Menambahkan program SMK Go Global.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Detail, Edit, dan Hapus Program SMK Go Global
class AdminProgramSMKGoGlobalDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'programsmkgoglobal'

    def get_object(self, pk):
        return get_object_or_404(
            ProgramSMKGoGlobal,
            pk=pk
        )

    def get(self, request, pk):
        program = self.get_object(pk)
        serializer = ProgramSMKGoGlobalSerializer(program)

        return Response(serializer.data)

    def put(self, request, pk):
        program = self.get_object(pk)

        serializer = ProgramSMKGoGlobalSerializer(
            program,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Program SMK Go Global',
                keterangan='Mengubah program SMK Go Global.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        program = self.get_object(pk)

        serializer = ProgramSMKGoGlobalSerializer(
            program,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Program SMK Go Global',
                keterangan='Mengubah program SMK Go Global.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        program = self.get_object(pk)

        program.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Program SMK Go Global',
            keterangan='Menghapus program SMK Go Global.'
        )

        return Response(
            {
                'message': 'Program berhasil dihapus.'
            },
            status=status.HTTP_200_OK
        )

# API Admin: Daftar dan Tambah Pelatihan SMK Go Global

# API Admin: Daftar dan Tambah Pelatihan SMK Go Global
class AdminPelatihanSMKGoGlobalListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pelatihansmkgoglobal'

    def get(self, request):
        pelatihan = PelatihanSMKGoGlobal.objects.select_related(
            'program'
        ).all()

        serializer = PelatihanSMKGoGlobalSerializer(
            pelatihan,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = PelatihanSMKGoGlobalSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Pelatihan SMK Go Global',
                keterangan='Menambahkan pelatihan SMK Go Global.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Detail, Edit, dan Hapus Pelatihan SMK Go Global
class AdminPelatihanSMKGoGlobalDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pelatihansmkgoglobal'

    def get_object(self, pk):
        return get_object_or_404(
            PelatihanSMKGoGlobal,
            pk=pk
        )

    def get(self, request, pk):
        pelatihan = self.get_object(pk)
        serializer = PelatihanSMKGoGlobalSerializer(pelatihan)

        return Response(serializer.data)

    def put(self, request, pk):
        pelatihan = self.get_object(pk)

        serializer = PelatihanSMKGoGlobalSerializer(
            pelatihan,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Pelatihan SMK Go Global',
                keterangan='Mengubah pelatihan SMK Go Global.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        pelatihan = self.get_object(pk)

        serializer = PelatihanSMKGoGlobalSerializer(
            pelatihan,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Pelatihan SMK Go Global',
                keterangan='Mengubah pelatihan SMK Go Global.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        pelatihan = self.get_object(pk)
        pelatihan.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Pelatihan SMK Go Global',
            keterangan='Menghapus pelatihan SMK Go Global.'
        )

        return Response(
            {
                'message': 'Pelatihan berhasil dihapus.'
            },
            status=status.HTTP_200_OK
        )



# API Admin: Daftar dan Tambah Peserta SMK Go Global
class AdminPesertaSMKGoGlobalListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pesertasmkgoglobal'

    def get(self, request):
        peserta = PesertaSMKGoGlobal.objects.select_related(
            'pelatihan',
            'pelatihan__program'
        ).all()

        serializer = PesertaSMKGoGlobalSerializer(
            peserta,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = PesertaSMKGoGlobalSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Peserta SMK Go Global',
                keterangan='Menambahkan data peserta SMK Go Global.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Detail, Edit, dan Hapus Peserta SMK Go Global
class AdminPesertaSMKGoGlobalDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pesertasmkgoglobal'

    def get_object(self, pk):
        return get_object_or_404(
            PesertaSMKGoGlobal,
            pk=pk
        )

    def get(self, request, pk):
        peserta = self.get_object(pk)
        serializer = PesertaSMKGoGlobalSerializer(peserta)

        return Response(serializer.data)

    def put(self, request, pk):
        peserta = self.get_object(pk)

        serializer = PesertaSMKGoGlobalSerializer(
            peserta,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Peserta SMK Go Global',
                keterangan='Mengubah data peserta SMK Go Global.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        peserta = self.get_object(pk)

        serializer = PesertaSMKGoGlobalSerializer(
            peserta,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Peserta SMK Go Global',
                keterangan='Mengubah data peserta SMK Go Global.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        peserta = self.get_object(pk)
        peserta.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Peserta SMK Go Global',
            keterangan='Menghapus data peserta SMK Go Global.'
        )

        return Response(
            {'message': 'Data Peserta berhasil dihapus.'},
            status=status.HTTP_200_OK
        )

# PROGRESS TERKINI SMK GO GLOBAL
class AdminProgressTerkiniSMKGoGlobalListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'progressterkinismkgoglobal'

    def get(self, request):
        progress = ProgressTerkiniSMKGoGlobal.objects.select_related(
            'pelatihan',
            'pelatihan__program'
        ).all()

        pelatihan_id = request.query_params.get('pelatihan')

        if pelatihan_id:
            progress = progress.filter(
                pelatihan_id=pelatihan_id
            )

        serializer = ProgressTerkiniSMKGoGlobalSerializer(
            progress,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = ProgressTerkiniSMKGoGlobalSerializer(
            data=request.data
        )

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        pelatihan = serializer.validated_data['pelatihan']

        progress, dibuat = ProgressTerkiniSMKGoGlobal.objects.get_or_create(
            pelatihan=pelatihan
        )

        if not dibuat:
            return Response(
                {
                    'error': 'Progress untuk pelatihan ini sudah tersedia.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = ProgressTerkiniSMKGoGlobalSerializer(
            progress,
            data=request.data,
            partial=True
        )

        if not serializer.is_valid():
            progress.delete()
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer.save()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='TAMBAH',
            modul='Progress Terkini SMK Go Global',
            keterangan='Menambahkan progress terkini SMK Go Global.'
        )

        return Response(
            ProgressTerkiniSMKGoGlobalSerializer(progress).data,
            status=status.HTTP_201_CREATED
        )


class AdminProgressTerkiniSMKGoGlobalDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'progressterkinismkgoglobal'

    def get_object(self, pk):
        return get_object_or_404(
            ProgressTerkiniSMKGoGlobal,
            pk=pk
        )

    def get(self, request, pk):
        progress = self.get_object(pk)

        serializer = ProgressTerkiniSMKGoGlobalSerializer(
            progress
        )

        return Response(serializer.data)

    def put(self, request, pk):
        return self.update_progress(request, pk)

    def patch(self, request, pk):
        return self.update_progress(request, pk)

    def delete(self, request, pk):
        progress = self.get_object(pk)

        progress.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Progress Terkini SMK Go Global',
            keterangan='Menghapus progress terkini SMK Go Global.'
        )

        return Response(
            {'message': 'Data progress berhasil dihapus.'},
            status=status.HTTP_200_OK
        )

    def update_progress(self, request, pk):
        with transaction.atomic():
            progress = self.get_object(pk)

            # Ambil bulan dan tahun kejadian perpindahan.
            bulan = request.data.get('bulan')
            tahun = request.data.get('tahun')

            field_perpindahan = [
                'pindah_ke_siap_penempatan',
                'pindah_ke_proses_penempatan',
                'pindah_ke_penempatan',
            ]

            jumlah_perpindahan = {}

            for field in field_perpindahan:
                try:
                    jumlah = int(request.data.get(field, 0))
                except (ValueError, TypeError):
                    return Response(
                        {field: 'Masukkan jumlah berupa angka.'},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                if jumlah < 0:
                    return Response(
                        {field: 'Jumlah tidak boleh negatif.'},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                jumlah_perpindahan[field] = jumlah

            ada_perpindahan = any(jumlah_perpindahan.values())

            # Bulan dan tahun wajib jika ada perpindahan peserta.
            if ada_perpindahan:
                try:
                    bulan = int(bulan)
                    tahun = int(tahun)
                except (ValueError, TypeError):
                    return Response(
                        {
                            'error': (
                                'Bulan dan tahun wajib diisi '
                                'jika ada perpindahan peserta.'
                            )
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

                if bulan < 1 or bulan > 12 or tahun < 2000:
                    return Response(
                        {'error': 'Bulan atau tahun tidak valid.'},
                        status=status.HTTP_400_BAD_REQUEST
                    )

            # Hitung kondisi peserta setelah perpindahan.
            jumlah_belum_p3mi = (
                progress.jumlah_belum_ada_p3mi
                - jumlah_perpindahan['pindah_ke_siap_penempatan']
            )

            jumlah_siap = (
                progress.jumlah_siap_penempatan
                + jumlah_perpindahan['pindah_ke_siap_penempatan']
                - jumlah_perpindahan['pindah_ke_proses_penempatan']
            )

            jumlah_proses = (
                progress.jumlah_proses_penempatan
                + jumlah_perpindahan['pindah_ke_proses_penempatan']
                - jumlah_perpindahan['pindah_ke_penempatan']
            )

            jumlah_penempatan = (
                progress.jumlah_penempatan
                + jumlah_perpindahan['pindah_ke_penempatan']
            )

            if min(
                jumlah_belum_p3mi,
                jumlah_siap,
                jumlah_proses,
                jumlah_penempatan
            ) < 0:
                return Response(
                    {
                        'error': (
                            'Jumlah perpindahan melebihi peserta '
                            'yang tersedia pada tahapan sebelumnya.'
                        )
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Siapkan data untuk serializer.
            field_dikecualikan = (
                field_perpindahan
                + ['bulan', 'tahun', 'pelatihan']
            )

            data = {
                key: request.data.get(key)
                for key in request.data
                if key not in field_dikecualikan
            }

            serializer = ProgressTerkiniSMKGoGlobalSerializer(
                progress,
                data=data,
                partial=True
            )

            if not serializer.is_valid():
                return Response(
                    serializer.errors,
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Simpan kondisi progress terkini.
            serializer.save(
                jumlah_belum_ada_p3mi=jumlah_belum_p3mi,
                jumlah_siap_penempatan=jumlah_siap,
                jumlah_proses_penempatan=jumlah_proses,
                jumlah_penempatan=jumlah_penempatan
            )

            # Tambahkan perpindahan ke statistik bulanan.
            if ada_perpindahan:
                rekap, dibuat = (
                    RekapProgressBulananSMKGoGlobal.objects.get_or_create(
                        pelatihan=progress.pelatihan,
                        bulan=bulan,
                        tahun=tahun
                    )
                )

                rekap = (
                    RekapProgressBulananSMKGoGlobal.objects
                    .select_for_update()
                    .get(pk=rekap.pk)
                )

                rekap.jumlah_masuk_siap_penempatan += (
                    jumlah_perpindahan['pindah_ke_siap_penempatan']
                )

                rekap.jumlah_masuk_proses_penempatan += (
                    jumlah_perpindahan['pindah_ke_proses_penempatan']
                )

                rekap.jumlah_sudah_ditempatkan += (
                    jumlah_perpindahan['pindah_ke_penempatan']
                )

                rekap.save()

            progress.refresh_from_db()

            # Simpan kondisi peserta pada akhir bulan.
            if ada_perpindahan:
                SnapshotProgressSMKGoGlobal.objects.update_or_create(
                    pelatihan=progress.pelatihan,
                    bulan=bulan,
                    tahun=tahun,
                    defaults={
                        'jumlah_belum_ada_p3mi': progress.jumlah_belum_ada_p3mi,
                        'jumlah_siap_penempatan': progress.jumlah_siap_penempatan,
                        'jumlah_proses_penempatan': progress.jumlah_proses_penempatan,
                        'jumlah_penempatan': progress.jumlah_penempatan,
                    }
                )

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Progress Terkini SMK Go Global',
                keterangan='Memperbarui progress terkini SMK Go Global.'
            )

            return Response(
                ProgressTerkiniSMKGoGlobalSerializer(progress).data
            )

# SNAPSHOT PROGRESS BULANAN SMK GO GLOBAL

# SNAPSHOT PROGRESS BULANAN SMK GO GLOBAL
class AdminSnapshotProgressSMKGoGlobalCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'snapshotprogresssmkgoglobal'

    def post(self, request):
        bulan = request.data.get('bulan')
        tahun = request.data.get('tahun')
        pelatihan_id = request.data.get('pelatihan')

        try:
            bulan = int(bulan)
            tahun = int(tahun)
            pelatihan_id = int(pelatihan_id)
        except (ValueError, TypeError):
            return Response(
                {
                    'error': (
                        'Bulan, tahun, dan pelatihan '
                        'wajib diisi dengan benar.'
                    )
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if bulan < 1 or bulan > 12 or tahun < 2000:
            return Response(
                {'error': 'Bulan atau tahun tidak valid.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        progress = get_object_or_404(
            ProgressTerkiniSMKGoGlobal,
            pelatihan_id=pelatihan_id
        )

        snapshot, dibuat = (
            SnapshotProgressSMKGoGlobal.objects.update_or_create(
                pelatihan=progress.pelatihan,
                bulan=bulan,
                tahun=tahun,
                defaults={
                    'jumlah_belum_ada_p3mi': progress.jumlah_belum_ada_p3mi,
                    'jumlah_siap_penempatan': progress.jumlah_siap_penempatan,
                    'jumlah_proses_penempatan': progress.jumlah_proses_penempatan,
                    'jumlah_penempatan': progress.jumlah_penempatan,
                }
            )
        )

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='TAMBAH' if dibuat else 'UBAH',
            modul='Snapshot Progress SMK Go Global',
            keterangan=(
                f'{"Membuat" if dibuat else "Memperbarui"} '
                f'snapshot progress bulan {bulan} tahun {tahun}.'
            )
        )

        return Response(
            SnapshotProgressSMKGoGlobalSerializer(snapshot).data,
            status=status.HTTP_201_CREATED if dibuat else status.HTTP_200_OK
        )


# REKAP STATISTIK BULANAN SMK GO GLOBAL
class AdminRekapProgressBulananSMKGoGlobalListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'rekapprogressbulanansmkgoglobal'

    def get(self, request):
        rekap = RekapProgressBulananSMKGoGlobal.objects.select_related(
            'pelatihan'
        ).all()

        pelatihan_id = request.query_params.get('pelatihan')
        bulan = request.query_params.get('bulan')
        tahun = request.query_params.get('tahun')

        if pelatihan_id:
            rekap = rekap.filter(pelatihan_id=pelatihan_id)

        if bulan:
            rekap = rekap.filter(bulan=bulan)

        if tahun:
            rekap = rekap.filter(tahun=tahun)

        serializer = RekapProgressBulananSMKGoGlobalSerializer(
            rekap,
            many=True
        )

        return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def smk_go_global_pelatihan_public(request):
    pelatihan = PelatihanSMKGoGlobal.objects.filter(
        status=True,
        program__status=True
    ).select_related('program').prefetch_related('daftar_peserta')

    serializer = PelatihanSMKGoGlobalPublicSerializer(
        pelatihan,
        many=True
    )

    return Response(serializer.data)

# API Publik: Progress Terkini SMK Go Global
@api_view(['GET'])
@permission_classes([AllowAny])
def progress_smk_go_global_public(request):
    tahun = request.query_params.get('tahun')

    progress = ProgressTerkiniSMKGoGlobal.objects.select_related(
        'pelatihan',
        'pelatihan__program'
    ).filter(
        pelatihan__status=True,
        pelatihan__program__status=True
    )

    if tahun:
        try:
            tahun = int(tahun)
        except (TypeError, ValueError):
            return Response(
                {'message': 'Tahun harus berupa angka.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        progress = progress.filter(
            pelatihan__program__tahun=tahun
        )

    serializer = ProgressTerkiniSMKGoGlobalPublicSerializer(
        progress,
        many=True
    )

    return Response(serializer.data)

# API Publik: Rekap dan Snapshot Progress SMK Go Global
@api_view(['GET'])
@permission_classes([AllowAny])
def progress_bulanan_smk_go_global_public(request):
    tahun = request.query_params.get('tahun')
    bulan = request.query_params.get('bulan')
    pelatihan = request.query_params.get('pelatihan')

    if not tahun or not bulan:
        return Response(
            {'error': 'Parameter tahun dan bulan wajib diisi.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        tahun = int(tahun)
        bulan = int(bulan)
    except (TypeError, ValueError):
        return Response(
            {'error': 'Tahun dan bulan harus berupa angka.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if tahun < 2000 or bulan < 1 or bulan > 12:
        return Response(
            {'error': 'Tahun atau bulan tidak valid.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    rekap = RekapProgressBulananSMKGoGlobal.objects.select_related(
        'pelatihan',
        'pelatihan__program'
    ).filter(
        tahun=tahun,
        bulan=bulan,
        pelatihan__program__tahun=tahun,
        pelatihan__status=True,
        pelatihan__program__status=True
    )

    snapshot = SnapshotProgressSMKGoGlobal.objects.select_related(
        'pelatihan',
        'pelatihan__program'
    ).filter(
        tahun=tahun,
        bulan=bulan,
        pelatihan__program__tahun=tahun,
        pelatihan__status=True,
        pelatihan__program__status=True
    )

    if pelatihan:
        try:
            pelatihan = int(pelatihan)
        except (TypeError, ValueError):
            return Response(
                {'error': 'ID pelatihan tidak valid.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        rekap = rekap.filter(pelatihan_id=pelatihan)
        snapshot = snapshot.filter(pelatihan_id=pelatihan)

    return Response({
        'tahun': tahun,
        'bulan': bulan,
        'rekap_bulanan': RekapProgressBulananSMKGoGlobalSerializer(
            rekap,
            many=True
        ).data,
        'snapshot_bulanan': SnapshotProgressSMKGoGlobalSerializer(
            snapshot,
            many=True
        ).data
    })

# API Publik: Statistik Jumlah PMI
@api_view(['GET'])
@permission_classes([AllowAny])
def statistik_pmi_public(request):
    return Response({
        'total_penempatan': PenempatanPMI.objects.count(),
        'total_pemulangan': PemulanganPMI.objects.count(),
        'total_pengaduan': PengaduanPMI.objects.count(),
    })

# API Publik: Daftar Tahun Informasi PMI
@api_view(['GET'])
@permission_classes([AllowAny])
def tahun_informasi_pmi_public(request):
    tahun_penempatan = PenempatanPMI.objects.values_list(
        'tahun_penempatan',
        flat=True
    ).distinct()

    tahun_pemulangan = PemulanganPMI.objects.values_list(
        'tahun_pemulangan',
        flat=True
    ).distinct()

    tahun_pengaduan = PengaduanPMI.objects.values_list(
        'tahun_pengaduan',
        flat=True
    ).distinct()

    semua_tahun = sorted(
        set(tahun_penempatan)
        | set(tahun_pemulangan)
        | set(tahun_pengaduan),
        reverse=True
    )

    return Response({
        'tahun': semua_tahun
    })


# API Publik: Informasi dan Diagram Alur PMI
@api_view(['GET'])
@permission_classes([AllowAny])
def informasi_pmi_public(request):
    jenis = request.query_params.get('jenis', 'penempatan')
    tahun = request.query_params.get('tahun')

    if jenis not in ['penempatan', 'pemulangan']:
        return Response(
            {'message': 'Jenis informasi tidak valid.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if not tahun:
        return Response(
            {'message': 'Parameter tahun wajib diisi.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        tahun = int(tahun)
    except (TypeError, ValueError):
        return Response(
            {'message': 'Tahun harus berupa angka.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if jenis == 'penempatan':
        data = PenempatanPMI.objects.filter(
            tahun_penempatan=tahun
        ).values(
            'pmi__kabupaten_kota',
            'negara_penempatan'
        ).annotate(
            total=Count('id')
        )

        field_asal = 'pmi__kabupaten_kota'
        field_negara = 'negara_penempatan'

    else:
        data = PemulanganPMI.objects.filter(
            tahun_pemulangan=tahun
        ).values(
            'penempatan__pmi__kabupaten_kota',
            'penempatan__negara_penempatan'
        ).annotate(
            total=Count('id')
        )

        field_asal = 'penempatan__pmi__kabupaten_kota'
        field_negara = 'penempatan__negara_penempatan'

    flow = []

    for item in data:
        flow.append({
            'source': item[field_asal],
            'target': item[field_negara],
            'value': item['total']
        })

    return Response({
        'jenis': jenis,
        'tahun': tahun,
        'total': sum(item['value'] for item in flow),
        'flow': flow
    })

# API Admin: Daftar dan Tambah Data PMI

# API Admin: Daftar dan Tambah Data PMI
class AdminDataPMIListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'datapmi'

    def get(self, request):
        data_pmi = DataPMI.objects.all()

        serializer = DataPMISerializer(
            data_pmi,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = DataPMISerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Data PMI',
                keterangan='Menambahkan data PMI.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Detail, Edit, dan Hapus Data PMI
class AdminDataPMIDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'datapmi'

    def get_object(self, pk):
        return get_object_or_404(
            DataPMI,
            pk=pk
        )

    def get(self, request, pk):
        data_pmi = self.get_object(pk)
        serializer = DataPMISerializer(data_pmi)

        return Response(serializer.data)

    def put(self, request, pk):
        data_pmi = self.get_object(pk)

        serializer = DataPMISerializer(
            data_pmi,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Data PMI',
                keterangan='Mengubah data PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        data_pmi = self.get_object(pk)

        serializer = DataPMISerializer(
            data_pmi,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Data PMI',
                keterangan='Mengubah data PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        data_pmi = self.get_object(pk)

        data_pmi.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Data PMI',
            keterangan='Menghapus data PMI.'
        )

        return Response(
            {'message': 'Data PMI berhasil dihapus.'},
            status=status.HTTP_200_OK
        )


# API Admin: Daftar dan Tambah Penempatan PMI

# API Admin: Daftar dan Tambah Penempatan PMI
class AdminPenempatanPMIListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'penempatanpmi'

    def get(self, request):
        penempatan = PenempatanPMI.objects.select_related(
            'pmi'
        ).all()

        serializer = PenempatanPMISerializer(
            penempatan,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = PenempatanPMISerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Penempatan PMI',
                keterangan='Menambahkan data penempatan PMI.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Detail, Edit, dan Hapus Penempatan PMI
class AdminPenempatanPMIDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'penempatanpmi'

    def get_object(self, pk):
        return get_object_or_404(
            PenempatanPMI.objects.select_related('pmi'),
            pk=pk
        )

    def get(self, request, pk):
        penempatan = self.get_object(pk)
        serializer = PenempatanPMISerializer(penempatan)

        return Response(serializer.data)

    def put(self, request, pk):
        penempatan = self.get_object(pk)

        serializer = PenempatanPMISerializer(
            penempatan,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Penempatan PMI',
                keterangan='Mengubah data penempatan PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        penempatan = self.get_object(pk)

        serializer = PenempatanPMISerializer(
            penempatan,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Penempatan PMI',
                keterangan='Mengubah data penempatan PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        penempatan = self.get_object(pk)
        penempatan.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Penempatan PMI',
            keterangan='Menghapus data penempatan PMI.'
        )

        return Response(
            {'message': 'Data Penempatan PMI berhasil dihapus.'},
            status=status.HTTP_200_OK
        )


# API Admin: Daftar dan Tambah Pemulangan PMI
class AdminPemulanganPMIListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pemulanganpmi'

    def get(self, request):
        pemulangan = PemulanganPMI.objects.select_related(
            'penempatan',
            'penempatan__pmi'
        ).all()

        serializer = PemulanganPMISerializer(
            pemulangan,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = PemulanganPMISerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Pemulangan PMI',
                keterangan='Menambahkan data pemulangan PMI.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Detail, Edit, dan Hapus Pemulangan PMI
class AdminPemulanganPMIDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pemulanganpmi'

    def get_object(self, pk):
        return get_object_or_404(
            PemulanganPMI.objects.select_related(
                'penempatan',
                'penempatan__pmi'
            ),
            pk=pk
        )

    def get(self, request, pk):
        pemulangan = self.get_object(pk)
        serializer = PemulanganPMISerializer(pemulangan)

        return Response(serializer.data)

    def put(self, request, pk):
        pemulangan = self.get_object(pk)

        serializer = PemulanganPMISerializer(
            pemulangan,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Pemulangan PMI',
                keterangan='Mengubah data pemulangan PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        pemulangan = self.get_object(pk)

        serializer = PemulanganPMISerializer(
            pemulangan,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Pemulangan PMI',
                keterangan='Mengubah data pemulangan PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        pemulangan = self.get_object(pk)
        pemulangan.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Pemulangan PMI',
            keterangan='Menghapus data pemulangan PMI.'
        )

        return Response(
            {'message': 'Data Pemulangan PMI berhasil dihapus.'},
            status=status.HTTP_200_OK
        )


# API Admin: Daftar dan Tambah Pengaduan PMI

# API Admin: Daftar dan Tambah Pengaduan PMI
class AdminPengaduanPMIListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pengaduanpmi'

    def get(self, request):
        pengaduan = PengaduanPMI.objects.select_related(
            'pmi',
            'penempatan'
        ).all()

        serializer = PengaduanPMISerializer(
            pengaduan,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = PengaduanPMISerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Pengaduan PMI',
                keterangan='Menambahkan data pengaduan PMI.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Detail, Edit, dan Hapus Pengaduan PMI
class AdminPengaduanPMIDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pengaduanpmi'

    def get_object(self, pk):
        return get_object_or_404(
            PengaduanPMI.objects.select_related(
                'pmi',
                'penempatan'
            ),
            pk=pk
        )

    def get(self, request, pk):
        pengaduan = self.get_object(pk)
        serializer = PengaduanPMISerializer(pengaduan)

        return Response(serializer.data)

    def put(self, request, pk):
        pengaduan = self.get_object(pk)

        serializer = PengaduanPMISerializer(
            pengaduan,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Pengaduan PMI',
                keterangan='Mengubah data pengaduan PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        pengaduan = self.get_object(pk)

        serializer = PengaduanPMISerializer(
            pengaduan,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Pengaduan PMI',
                keterangan='Mengubah data pengaduan PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        pengaduan = self.get_object(pk)
        pengaduan.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Pengaduan PMI',
            keterangan='Menghapus data pengaduan PMI.'
        )

        return Response(
            {'message': 'Data Pengaduan PMI berhasil dihapus.'},
            status=status.HTTP_200_OK
        )


# API Admin: Daftar Dokumen Pendukung Pengaduan PMI
class AdminDokumenPengaduanPMIListView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pengaduanpmi'

    def get(self, request, pengaduan_id):
        get_object_or_404(PengaduanPMI, pk=pengaduan_id)

        dokumen = DokumenPengaduanPMI.objects.filter(
            pengaduan_id=pengaduan_id
        )

        serializer = DokumenPengaduanPMISerializer(
            dokumen,
            many=True
        )

        return Response(serializer.data)


# API Admin: Unduh Dokumen Pendukung Pengaduan PMI
class AdminDokumenPengaduanPMIDownloadView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'pengaduanpmi'

    def get(self, request, pk):
        dokumen = get_object_or_404(
            DokumenPengaduanPMI,
            pk=pk
        )

        if not dokumen.file_dokumen:
            return Response(
                {'message': 'File dokumen tidak ditemukan.'},
                status=status.HTTP_404_NOT_FOUND
            )

        if not dokumen.file_dokumen.storage.exists(
            dokumen.file_dokumen.name
        ):
            return Response(
                {'message': 'File dokumen tidak tersedia.'},
                status=status.HTTP_404_NOT_FOUND
            )

        nama_file = dokumen.file_dokumen.name.split('/')[-1]

        return FileResponse(
            dokumen.file_dokumen.open('rb'),
            as_attachment=True,
            filename=nama_file
        )


class PelatihanCPMIViewSet(viewsets.ModelViewSet):
    queryset = PelatihanCPMI.objects.all().order_by('-created_at')
    serializer_class = PelatihanCPMISerializer

    permission_classes = [HasModelPermission]
    permission_model = 'pelatihancpmi'

    def perform_create(self, serializer):
        pelatihan = serializer.save()

        LogAktivitas.objects.create(
            username=self.request.user.username,
            role=', '.join(
                self.request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='TAMBAH',
            modul='Pelatihan CPMI',
            keterangan='Menambahkan data pelatihan CPMI.'
        )

    def perform_update(self, serializer):
        serializer.save()

        LogAktivitas.objects.create(
            username=self.request.user.username,
            role=', '.join(
                self.request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='UBAH',
            modul='Pelatihan CPMI',
            keterangan='Mengubah data pelatihan CPMI.'
        )

    def perform_destroy(self, instance):
        instance.delete()

        LogAktivitas.objects.create(
            username=self.request.user.username,
            role=', '.join(
                self.request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Pelatihan CPMI',
            keterangan='Menghapus data pelatihan CPMI.'
        )

class KategoriPemberdayaanPMIPurnaViewSet(viewsets.ModelViewSet):
    queryset = KategoriPemberdayaanPMIPurna.objects.all().order_by('nama')
    serializer_class = KategoriPemberdayaanPMIPurnaSerializer

    permission_model = 'kategoripemberdayaanpmipurna'

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]

        return [HasModelPermission()]

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.action in ['list', 'retrieve']:
            return queryset.filter(status_aktif=True)

        return queryset

    def perform_create(self, serializer):
        serializer.save()

        LogAktivitas.objects.create(
            username=self.request.user.username,
            role=', '.join(
                self.request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='TAMBAH',
            modul='Kategori Pemberdayaan PMI Purna',
            keterangan='Menambahkan kategori Pemberdayaan PMI Purna.'
        )

    def perform_update(self, serializer):
        serializer.save()

        LogAktivitas.objects.create(
            username=self.request.user.username,
            role=', '.join(
                self.request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='UBAH',
            modul='Kategori Pemberdayaan PMI Purna',
            keterangan='Mengubah kategori Pemberdayaan PMI Purna.'
        )

    def perform_destroy(self, instance):
        instance.delete()

        LogAktivitas.objects.create(
            username=self.request.user.username,
            role=', '.join(
                self.request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Kategori Pemberdayaan PMI Purna',
            keterangan='Menghapus kategori Pemberdayaan PMI Purna.'
        )


class PemberdayaanPMIPurnaViewSet(viewsets.ModelViewSet):
    queryset = PemberdayaanPMIPurna.objects.all().order_by('-created_at')
    serializer_class = PemberdayaanPMIPurnaSerializer

    permission_classes = [HasModelPermission]
    permission_model = 'pemberdayaanpmipurna'

    def perform_create(self, serializer):
        serializer.save()

        LogAktivitas.objects.create(
            username=self.request.user.username,
            role=', '.join(
                self.request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='TAMBAH',
            modul='Pemberdayaan PMI Purna',
            keterangan='Menambahkan data Pemberdayaan PMI Purna.'
        )

    def perform_update(self, serializer):
        serializer.save()

        LogAktivitas.objects.create(
            username=self.request.user.username,
            role=', '.join(
                self.request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='UBAH',
            modul='Pemberdayaan PMI Purna',
            keterangan='Mengubah data Pemberdayaan PMI Purna.'
        )

    def perform_destroy(self, instance):
        instance.delete()

        LogAktivitas.objects.create(
            username=self.request.user.username,
            role=', '.join(
                self.request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Pemberdayaan PMI Purna',
            keterangan='Menghapus data Pemberdayaan PMI Purna.'
        )


# API Publik Pelatihan dan Pemberdayaan

class PublikPelatihanCPMIViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PelatihanCPMI.objects.filter(
        status_publikasi='Published'
    ).order_by('-created_at')

    serializer_class = PelatihanCPMISerializer
    permission_classes = [AllowAny]

class PublikPemberdayaanPMIPurnaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PemberdayaanPMIPurna.objects.filter(
        status_publikasi='Published'
    ).order_by('-created_at')

    serializer_class = PemberdayaanPMIPurnaSerializer
    permission_classes = [AllowAny]

# ==========================================
# TATA CARA MENJADI PMI
# ==========================================


# BAGIAN TATA CARA PMI
class AdminBagianTataCaraPMIListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'bagiantatacarapmi'

    def get(self, request):
        bagian = BagianTataCaraPMI.objects.prefetch_related(
            'daftar_isi'
        ).all()

        serializer = BagianTataCaraPMISerializer(
            bagian,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = BagianTataCaraPMISerializer(
            data=request.data
        )

        if serializer.is_valid():
            bagian = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Bagian Tata Cara PMI',
                keterangan='Menambahkan bagian tata cara PMI.'
            )

            return Response(
                BagianTataCaraPMISerializer(bagian).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class AdminBagianTataCaraPMIDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'bagiantatacarapmi'

    def get_object(self, pk):
        return get_object_or_404(BagianTataCaraPMI, pk=pk)

    def get(self, request, pk):
        bagian = self.get_object(pk)
        serializer = BagianTataCaraPMISerializer(bagian)
        return Response(serializer.data)

    def put(self, request, pk):
        bagian = self.get_object(pk)
        serializer = BagianTataCaraPMISerializer(
            bagian,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Bagian Tata Cara PMI',
                keterangan='Mengubah bagian tata cara PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        bagian = self.get_object(pk)
        serializer = BagianTataCaraPMISerializer(
            bagian,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Bagian Tata Cara PMI',
                keterangan='Mengubah bagian tata cara PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        bagian = self.get_object(pk)
        bagian.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Bagian Tata Cara PMI',
            keterangan='Menghapus bagian tata cara PMI.'
        )

        return Response(
            {'message': 'Bagian tata cara berhasil dihapus.'},
            status=status.HTTP_200_OK
        )


# ISI TATA CARA PMI
class AdminIsiTataCaraPMIListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'isitatacarapmi'

    def get(self, request):
        isi = IsiTataCaraPMI.objects.select_related(
            'bagian'
        ).all()

        bagian_id = request.query_params.get('bagian')

        if bagian_id:
            isi = isi.filter(bagian_id=bagian_id)

        serializer = IsiTataCaraPMISerializer(
            isi,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = IsiTataCaraPMISerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Isi Tata Cara PMI',
                keterangan='Menambahkan isi tata cara PMI.'
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class AdminIsiTataCaraPMIDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'isitatacarapmi'

    def get_object(self, pk):
        return get_object_or_404(IsiTataCaraPMI, pk=pk)

    def get(self, request, pk):
        isi = self.get_object(pk)
        serializer = IsiTataCaraPMISerializer(isi)
        return Response(serializer.data)

    def put(self, request, pk):
        isi = self.get_object(pk)
        serializer = IsiTataCaraPMISerializer(
            isi,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Isi Tata Cara PMI',
                keterangan='Mengubah isi tata cara PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        isi = self.get_object(pk)
        serializer = IsiTataCaraPMISerializer(
            isi,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Isi Tata Cara PMI',
                keterangan='Mengubah isi tata cara PMI.'
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        isi = self.get_object(pk)
        isi.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Isi Tata Cara PMI',
            keterangan='Menghapus isi tata cara PMI.'
        )

        return Response(
            {'message': 'Isi tata cara berhasil dihapus.'},
            status=status.HTTP_200_OK
        )

# ==========================================
# TATA CARA MENJADI PMI - PUBLIC
# ==========================================

@api_view(['GET'])
@permission_classes([AllowAny])
def tata_cara_pmi_public(request):
    bagian = BagianTataCaraPMI.objects.filter(
        status_aktif=True
    ).prefetch_related('daftar_isi')

    serializer = BagianTataCaraPMIPublicSerializer(
        bagian,
        many=True
    )

    return Response(serializer.data)

# API Admin: Daftar Log Aktivitas (Khusus Superadmin)
class AdminLogAktivitasListView(APIView):
    authentication_classes = [
        SessionAuthentication,
        TokenAuthentication,
    ]

    permission_classes = [IsSuperadmin]

    def get(self, request):
        log_aktivitas = LogAktivitas.objects.all().order_by('-waktu')

        serializer = LogAktivitasSerializer(
            log_aktivitas,
            many=True
        )

        return Response(serializer.data)



# API Admin: Daftar dan Tambah Klasifikasi Arsip
class AdminKlasifikasiArsipListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'klasifikasiarsip'

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]

    def get(self, request):
        klasifikasi = KlasifikasiArsip.objects.all().order_by(
            'kode_klasifikasi'
        )

        serializer = AdminKlasifikasiArsipSerializer(
            klasifikasi,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = AdminKlasifikasiArsipSerializer(
            data=request.data
        )

        if serializer.is_valid():
            klasifikasi = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Klasifikasi Arsip',
                keterangan=(
                    f'Menambahkan klasifikasi: '
                    f'{klasifikasi.kode_klasifikasi} - '
                    f'{klasifikasi.jenis_arsip}'
                )
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
# ==========================================    
# ARSIP
# ==========================================

# API Admin: Detail, Edit, dan Hapus Klasifikasi Arsip
class AdminKlasifikasiArsipDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'klasifikasiarsip'

    def get_object(self, pk):
        return get_object_or_404(KlasifikasiArsip, pk=pk)

    def get(self, request, pk):
        klasifikasi = self.get_object(pk)

        serializer = AdminKlasifikasiArsipSerializer(klasifikasi)

        return Response(serializer.data)

    def put(self, request, pk):
        klasifikasi = self.get_object(pk)

        serializer = AdminKlasifikasiArsipSerializer(
            klasifikasi,
            data=request.data
        )

        if serializer.is_valid():
            klasifikasi = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Klasifikasi Arsip',
                keterangan=(
                    f'Mengubah klasifikasi: '
                    f'{klasifikasi.kode_klasifikasi} - '
                    f'{klasifikasi.jenis_arsip}'
                )
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        klasifikasi = self.get_object(pk)

        serializer = AdminKlasifikasiArsipSerializer(
            klasifikasi,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            klasifikasi = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Klasifikasi Arsip',
                keterangan=(
                    f'Mengubah klasifikasi: '
                    f'{klasifikasi.kode_klasifikasi} - '
                    f'{klasifikasi.jenis_arsip}'
                )
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    
    def delete(self, request, pk):
        klasifikasi = self.get_object(pk)

        kode = klasifikasi.kode_klasifikasi
        jenis = klasifikasi.jenis_arsip

        try:
            klasifikasi.delete()

        except ProtectedError:
            return Response(
                {
                    'message': (
                        'Klasifikasi tidak dapat dihapus karena masih '
                        'memiliki subklasifikasi atau berkas arsip.'
                    )
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Klasifikasi Arsip',
            keterangan=f'Menghapus klasifikasi: {kode} - {jenis}'
        )

        return Response(
            {'message': 'Klasifikasi arsip berhasil dihapus.'},
            status=status.HTTP_200_OK
        )

# API Admin: Daftar dan Tambah Arsip Berkas
class AdminArsipBerkasListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'arsipberkas'

    def get(self, request):
        berkas = ArsipBerkas.objects.select_related(
            'klasifikasi'
        ).annotate(
            total_item=Count('daftar_item')
        ).order_by(
            'klasifikasi__kode_klasifikasi',
            'judul_berkas'
        )

        serializer = AdminArsipBerkasSerializer(
            berkas,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = AdminArsipBerkasSerializer(
            data=request.data
        )

        if serializer.is_valid():
            berkas = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Daftar Arsip',
                keterangan=(
                    f'Menambahkan berkas arsip: '
                    f'{berkas.judul_berkas}'
                )
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Detail, Edit, dan Hapus Arsip Berkas
class AdminArsipBerkasDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'arsipberkas'

    def get_object(self, pk):
        return get_object_or_404(
            ArsipBerkas.objects.select_related('klasifikasi'),
            pk=pk
        )

    def get(self, request, pk):
        berkas = self.get_object(pk)

        serializer = AdminArsipBerkasSerializer(berkas)

        return Response(serializer.data)

    def put(self, request, pk):
        berkas = self.get_object(pk)

        serializer = AdminArsipBerkasSerializer(
            berkas,
            data=request.data
        )

        if serializer.is_valid():
            berkas = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Daftar Arsip',
                keterangan=(
                    f'Mengubah berkas arsip: '
                    f'{berkas.judul_berkas}'
                )
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        berkas = self.get_object(pk)

        serializer = AdminArsipBerkasSerializer(
            berkas,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            berkas = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Daftar Arsip',
                keterangan=(
                    f'Mengubah berkas arsip: '
                    f'{berkas.judul_berkas}'
                )
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        berkas = self.get_object(pk)

        judul = berkas.judul_berkas
        berkas.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Daftar Arsip',
            keterangan=f'Menghapus berkas arsip: {judul}'
        )

        return Response(
            {'message': 'Berkas arsip berhasil dihapus.'},
            status=status.HTTP_200_OK
        )



# API Admin: Daftar dan Tambah Item Arsip
class AdminArsipItemListCreateView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'arsipitem'

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]

    def get(self, request):
        item = ArsipItem.objects.select_related(
            'berkas',
            'berkas__klasifikasi'
        ).order_by(
            'berkas__klasifikasi__kode_klasifikasi',
            'berkas_id',
            'tanggal_dokumen',
            'id'
        )

        # Filter berdasarkan berkas
        berkas_id = request.query_params.get('berkas')
        if berkas_id:
            item = item.filter(berkas_id=berkas_id)

        # Filter berdasarkan klasifikasi
        klasifikasi_id = request.query_params.get('klasifikasi')
        if klasifikasi_id:
            item = item.filter(
                berkas__klasifikasi_id=klasifikasi_id
            )

        serializer = AdminArsipItemSerializer(
            item,
            many=True,
            context={'request': request}
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = AdminArsipItemSerializer(
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():
            item = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='TAMBAH',
                modul='Item Arsip',
                keterangan=(
                    f'Menambahkan item arsip pada berkas: '
                    f'{item.berkas.judul_berkas}'
                )
            )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# API Admin: Detail, Edit, dan Hapus Item Arsip
class AdminArsipItemDetailView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'arsipitem'

    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]

    def get_object(self, pk):
        return get_object_or_404(
            ArsipItem.objects.select_related(
                'berkas',
                'berkas__klasifikasi'
            ),
            pk=pk
        )

    def get(self, request, pk):
        item = self.get_object(pk)

        serializer = AdminArsipItemSerializer(
            item,
            context={'request': request}
        )

        return Response(serializer.data)

    def put(self, request, pk):
        item = self.get_object(pk)

        serializer = AdminArsipItemSerializer(
            item,
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():
            item = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Item Arsip',
                keterangan=(
                    f'Mengubah item arsip pada berkas: '
                    f'{item.berkas.judul_berkas}'
                )
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        item = self.get_object(pk)

        serializer = AdminArsipItemSerializer(
            item,
            data=request.data,
            partial=True,
            context={'request': request}
        )

        if serializer.is_valid():
            item = serializer.save()

            LogAktivitas.objects.create(
                username=request.user.username,
                role=', '.join(
                    request.user.groups.values_list('name', flat=True)
                ),
                jenis_aktivitas='UBAH',
                modul='Item Arsip',
                keterangan=(
                    f'Mengubah item arsip pada berkas: '
                    f'{item.berkas.judul_berkas}'
                )
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        item = self.get_object(pk)

        judul = item.berkas.judul_berkas
        nomor = item.nomor_item

        item.delete()

        LogAktivitas.objects.create(
            username=request.user.username,
            role=', '.join(
                request.user.groups.values_list('name', flat=True)
            ),
            jenis_aktivitas='HAPUS',
            modul='Item Arsip',
            keterangan=(
                f'Menghapus item nomor {nomor} '
                f'dari berkas: {judul}'
            )
        )

        return Response(
            {'message': 'Item arsip berhasil dihapus.'},
            status=status.HTTP_200_OK
        )


# API Admin: Unduh File Arsip
class AdminArsipItemDownloadView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'arsipitem'

    def get(self, request, pk):
        item = get_object_or_404(ArsipItem, pk=pk)

        if not item.file_arsip:
            return Response(
                {'message': 'File arsip tidak tersedia.'},
                status=status.HTTP_404_NOT_FOUND
            )

        try:
            file = item.file_arsip.open('rb')

            return FileResponse(
                file,
                as_attachment=True,
                filename=os.path.basename(item.file_arsip.name)
            )

        except (FileNotFoundError, OSError):
            return Response(
                {'message': 'File arsip tidak ditemukan.'},
                status=status.HTTP_404_NOT_FOUND
            )



class AdminStatistikArsipView(APIView):
    permission_classes = [HasModelPermission]
    permission_model = 'arsipitem'

    def get(self, request):
        sekarang = timezone.localtime()
        tahun_sekarang = sekarang.year
        bulan_sekarang = sekarang.month

        # Ambil filter dari frontend
        try:
            tahun = int(request.query_params.get('tahun', tahun_sekarang))
        except (TypeError, ValueError):
            tahun = tahun_sekarang

        bulan_param = request.query_params.get('bulan', '')

        try:
            bulan = int(bulan_param) if bulan_param else None
            if bulan is not None and not 1 <= bulan <= 12:
                bulan = None
        except (TypeError, ValueError):
            bulan = None

        nama_bulan = [
            'Januari', 'Februari', 'Maret', 'April',
            'Mei', 'Juni', 'Juli', 'Agustus',
            'September', 'Oktober', 'November', 'Desember'
        ]

        # Daftar tahun yang memiliki data arsip
        tahun_tersedia = sorted(
            set(
                ArsipItem.objects.dates(
                    'created_at', 'year', order='DESC'
                )[i].year
                for i in range(
                    len(ArsipItem.objects.dates(
                        'created_at', 'year', order='DESC'
                    ))
                )
            ),
            reverse=True
        )

        if tahun_sekarang not in tahun_tersedia:
            tahun_tersedia.insert(0, tahun_sekarang)

        # Statistik keseluruhan
        total_berkas = ArsipBerkas.objects.count()
        total_item = ArsipItem.objects.count()
        total_klasifikasi = KlasifikasiArsip.objects.count()

        total_dokumen_terunggah = (
            ArsipItem.objects
            .filter(file_arsip__isnull=False)
            .exclude(file_arsip='')
            .count()
        )

        # Jumlah item pada bulan kalender saat ini
        jumlah_bulan_ini = ArsipItem.objects.filter(
            created_at__year=tahun_sekarang,
            created_at__month=bulan_sekarang
        ).count()

        # Data grafik berdasarkan tahun pilihan
        queryset = ArsipItem.objects.filter(
            created_at__year=tahun
        )

        if bulan:
            queryset = queryset.filter(
                created_at__month=bulan
            )

        rekap_bulanan = (
            queryset
            .annotate(bulan_data=TruncMonth('created_at'))
            .values('bulan_data')
            .annotate(total=Count('id'))
            .order_by('bulan_data')
        )

        data_bulanan = {
            data['bulan_data'].month: data['total']
            for data in rekap_bulanan
        }

        nomor_bulan = [bulan] if bulan else range(1, 13)

        grafik_bulanan = [
            {
                'bulan': nama_bulan[nomor - 1],
                'jumlah': data_bulanan.get(nomor, 0)
            }
            for nomor in nomor_bulan
        ]

        return Response({
            'tahun': tahun,
            'bulan': bulan,
            'tahun_tersedia': tahun_tersedia,
            'total_berkas': total_berkas,
            'total_item': total_item,
            'total_klasifikasi': total_klasifikasi,
            'total_dokumen_terunggah': total_dokumen_terunggah,
            'jumlah_bulan_ini': jumlah_bulan_ini,
            'grafik_bulanan': grafik_bulanan,
        })



