from rest_framework.permissions import BasePermission

class HasModelPermission(BasePermission):
    """
    Memeriksa hak akses berdasarkan permission Django
    sesuai jenis permintaan API.
    """

    message = 'Anda tidak memiliki hak akses untuk melakukan tindakan ini.'

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        # Superuser dan kelompok Superadmin memiliki akses penuh
        if user.is_superuser or user.groups.filter(
            name='Superadmin'
        ).exists():
            return True

        # Nama model ditentukan pada masing-masing API View
        model_name = getattr(view, 'permission_model', None)

        if not model_name:
            return False

        # Menentukan permission berdasarkan metode HTTP
        permission_actions = {
            'GET': 'view',
            'HEAD': 'view',
            'OPTIONS': 'view',
            'POST': 'add',
            'PUT': 'change',
            'PATCH': 'change',
            'DELETE': 'delete',
        }

        action = permission_actions.get(request.method)

        if not action:
            return False

        permission_codename = f'api.{action}_{model_name}'

        return user.has_perm(permission_codename)


class IsSuperadmin(BasePermission):
    """
    Hanya mengizinkan Superuser dan anggota grup Superadmin.
    """

    message = 'Akses hanya diperbolehkan untuk Superadmin.'

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        return (
            user.is_superuser
            or user.groups.filter(name='Superadmin').exists()
        )