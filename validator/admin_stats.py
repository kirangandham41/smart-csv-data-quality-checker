
from django.contrib.auth import get_user_model
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum
from django.shortcuts import render

from .models import UploadedFile


@staff_member_required
def admin_dashboard(request):

    User = get_user_model()

    total_users = User.objects.count()

    total_files = UploadedFile.objects.count()

    statistics = UploadedFile.objects.aggregate(
        total_valid=Sum('valid_records'),
        total_invalid=Sum('invalid_records'),
        total_records=Sum('total_records')
    )

    valid_records = statistics['total_valid'] or 0
    invalid_records = statistics['total_invalid'] or 0
    total_records = statistics['total_records'] or 0

    if total_records > 0:
        quality_score = round(
            (valid_records / total_records) * 100, 2
        )
    else:
        quality_score = 0

    recent_files = UploadedFile.objects.select_related(
        'uploaded_by'
    ).order_by('-uploaded_at')[:10]

    context = {
        'total_users': total_users,
        'total_files': total_files,
        'valid_records': valid_records,
        'invalid_records': invalid_records,
        'total_records': total_records,
        'quality_score': quality_score,
        'recent_files': recent_files,
    }

    return render(
        request,
        'validator/admin_dashboard.html',
        context
    )
