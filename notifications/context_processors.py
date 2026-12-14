from . import service as notifications_service


def unseen_notifications(request):
    if not request.user.is_authenticated:
        return {'has_unseen_notifications': False}

    if request.user.role not in ('STUDENT', 'DRIVER'):
        return {'has_unseen_notifications': False}

    _, nao_vistas = notifications_service.fetch_notifications(request.user)

    return {'has_unseen_notifications': nao_vistas > 0}