
import csv
import re
from io import BytesIO

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.utils import timezone

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from .forms import CSVUploadForm, RegistrationForm
from .models import UploadedFile, ValidationResult


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Registration successful. Please log in.'
            )
            return redirect('login')
    else:
        form = RegistrationForm()

    return render(
        request,
        'validator/register.html',
        {'form': form}
    )


@login_required(login_url='login')
def dashboard(request):

    uploaded_files = UploadedFile.objects.filter(
        uploaded_by=request.user
    )

    total_files = uploaded_files.count()

    valid_records = sum(
        file.valid_records for file in uploaded_files
    )

    invalid_records = sum(
        file.invalid_records for file in uploaded_files
    )

    total_records = valid_records + invalid_records

    if total_records > 0:
        quality_score = round(
            (valid_records / total_records) * 100, 2
        )
    else:
        quality_score = 0

    recent_files = uploaded_files.order_by('-uploaded_at')[:10]

    context = {
        'total_files': total_files,
        'valid_records': valid_records,
        'invalid_records': invalid_records,
        'quality_score': quality_score,
        'recent_files': recent_files,
    }

    return render(
        request,
        'validator/dashboard.html',
        context
    )


@login_required(login_url='login')
def upload_csv(request):

    if request.method == 'POST':

        form = CSVUploadForm(request.POST, request.FILES)

        if form.is_valid():

            uploaded_csv = request.FILES['file']

            try:
                decoded_file = uploaded_csv.read().decode(
                    'utf-8-sig'
                ).splitlines()

                reader = csv.DictReader(decoded_file)

                required_columns = {'name', 'email', 'phone'}

                if not reader.fieldnames:
                    messages.error(
                        request,
                        'The CSV file is empty.'
                    )
                    return redirect('dashboard')

                actual_columns = {
                    column.strip().lower()
                    for column in reader.fieldnames
                    if column
                }

                if not required_columns.issubset(actual_columns):
                    messages.error(
                        request,
                        'CSV must contain name, email and phone columns.'
                    )
                    return redirect('dashboard')

                column_mapping = {
                    column.strip().lower(): column
                    for column in reader.fieldnames
                    if column
                }

                rows = list(reader)

                # Reset file pointer before saving the uploaded file.
                uploaded_csv.seek(0)

                uploaded_file = UploadedFile.objects.create(
                    uploaded_by=request.user,
                    file=uploaded_csv,
                    file_name=uploaded_csv.name,
                    total_records=0,
                    valid_records=0,
                    invalid_records=0,
                    quality_score=0
                )

                validation_results = []
                seen_records = set()

                valid_count = 0
                invalid_count = 0

                for row_number, row in enumerate(rows, start=1):

                    name = (
                        row.get(column_mapping['name']) or ''
                    ).strip()

                    email = (
                        row.get(column_mapping['email']) or ''
                    ).strip()

                    phone = (
                        row.get(column_mapping['phone']) or ''
                    ).strip()

                    errors = []

                    if not name:
                        errors.append('Missing name')

                    if not email:
                        errors.append('Missing email')
                    elif not re.match(
                        r'^[\w\.-]+@[\w\.-]+\.\w+$',
                        email
                    ):
                        errors.append('Invalid email format')

                    if not phone:
                        errors.append('Missing phone')
                    elif not re.match(
                        r'^\+?[\d\s-]{7,15}$',
                        phone
                    ):
                        errors.append('Invalid phone format')

                    record_key = (
                        name.lower(),
                        email.lower(),
                        phone
                    )

                    if record_key in seen_records:
                        errors.append('Duplicate record')
                    else:
                        seen_records.add(record_key)

                    if errors:
                        status = 'Invalid'
                        invalid_count += 1
                    else:
                        status = 'Valid'
                        valid_count += 1

                    validation_results.append(
                        ValidationResult(
                            uploaded_file=uploaded_file,
                            row_number=row_number,
                            name=name,
                            email=email,
                            phone=phone,
                            status=status,
                            errors=', '.join(errors)
                        )
                    )

                ValidationResult.objects.bulk_create(
                    validation_results
                )

                total_count = len(rows)

                if total_count > 0:
                    score = round(
                        (valid_count / total_count) * 100, 2
                    )
                else:
                    score = 0

                uploaded_file.total_records = total_count
                uploaded_file.valid_records = valid_count
                uploaded_file.invalid_records = invalid_count
                uploaded_file.quality_score = score

                uploaded_file.save()

                messages.success(
                    request,
                    'CSV uploaded and validated successfully!'
                )

                return redirect(
                    'validation_results',
                    file_id=uploaded_file.id
                )

            except UnicodeDecodeError:
                messages.error(
                    request,
                    'Unable to read the CSV. Please use UTF-8 encoding.'
                )

            except Exception:
                messages.error(
                    request,
                    'An error occurred while processing the CSV file.'
                )

        else:
            for field_errors in form.errors.values():
                for error in field_errors:
                    messages.error(request, error)

    return redirect('dashboard')


@login_required(login_url='login')
def validation_results(request, file_id):

    uploaded_file = get_object_or_404(
        UploadedFile,
        id=file_id,
        uploaded_by=request.user
    )

    results = uploaded_file.results.all().order_by('row_number')

    context = {
        'uploaded_file': uploaded_file,
        'results': results,
    }

    return render(
        request,
        'validator/results.html',
        context
    )


@login_required(login_url='login')
def download_invalid_records(request, file_id):

    uploaded_file = get_object_or_404(
        UploadedFile,
        id=file_id,
        uploaded_by=request.user
    )

    results = uploaded_file.results.filter(
        status='Invalid'
    ).order_by('row_number')

    response = HttpResponse(content_type='text/csv')

    response['Content-Disposition'] = (
        f'attachment; filename="{uploaded_file.file_name}_invalid.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        'Row Number',
        'Name',
        'Email',
        'Phone',
        'Status',
        'Errors'
    ])

    for result in results:
        writer.writerow([
            result.row_number,
            result.name,
            result.email,
            result.phone,
            result.status,
            result.errors
        ])

    return response


@login_required(login_url='login')
def download_complete_report(request, file_id):

    uploaded_file = get_object_or_404(
        UploadedFile,
        id=file_id,
        uploaded_by=request.user
    )

    results = uploaded_file.results.all().order_by('row_number')

    response = HttpResponse(content_type='text/csv')

    response['Content-Disposition'] = (
        f'attachment; filename="{uploaded_file.file_name}_complete_report.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        'Row Number',
        'Name',
        'Email',
        'Phone',
        'Status',
        'Errors'
    ])

    for result in results:
        writer.writerow([
            result.row_number,
            result.name,
            result.email,
            result.phone,
            result.status,
            result.errors
        ])

    return response


@login_required(login_url='login')
@require_POST
def delete_upload(request, file_id):

    uploaded_file = get_object_or_404(
        UploadedFile,
        id=file_id,
        uploaded_by=request.user
    )

    file_name = uploaded_file.file_name

    if uploaded_file.file:
        uploaded_file.file.delete(save=False)

    uploaded_file.delete()

    messages.success(
        request,
        f"File '{file_name}' deleted successfully."
    )

    return redirect('dashboard')


# DOWNLOAD DASHBOARD PDF REPORT

@login_required(login_url='login')
def download_dashboard_pdf(request):

    uploaded_files = UploadedFile.objects.filter(
        uploaded_by=request.user
    ).order_by('-uploaded_at')

    total_files = uploaded_files.count()

    valid_records = sum(
        file.valid_records for file in uploaded_files
    )

    invalid_records = sum(
        file.invalid_records for file in uploaded_files
    )

    total_records = valid_records + invalid_records

    if total_records > 0:
        quality_score = round(
            (valid_records / total_records) * 100, 2
        )
    else:
        quality_score = 0

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    elements = []

    elements.append(
        Paragraph(
            "Smart CSV Data Quality Checker",
            styles['Title']
        )
    )

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(
            f"User: {request.user.username}",
            styles['Normal']
        )
    )

    elements.append(
        Paragraph(
            f"Report Generated: {timezone.localtime().strftime('%d-%m-%Y %H:%M')}",
            styles['Normal']
        )
    )

    elements.append(Spacer(1, 25))

    elements.append(
        Paragraph(
            "Dashboard Summary",
            styles['Heading2']
        )
    )

    summary_data = [
        ['Metric', 'Value'],
        ['Total Uploaded Files', str(total_files)],
        ['Total Records', str(total_records)],
        ['Valid Records', str(valid_records)],
        ['Invalid Records', str(invalid_records)],
        ['Overall Quality Score', f'{quality_score}%']
    ]

    summary_table = Table(
        summary_data,
        colWidths=[3 * inch, 2 * inch]
    )

    summary_table.setStyle(
        TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#172554')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('PADDING', (0, 0), (-1, -1), 9),
            ('BACKGROUND', (0, 1), (-1, -1), colors.whitesmoke),
        ])
    )

    elements.append(summary_table)
    elements.append(Spacer(1, 25))

    elements.append(
        Paragraph(
            "Uploaded File Details",
            styles['Heading2']
        )
    )

    file_data = [
        ['File Name', 'Total', 'Valid', 'Invalid', 'Score']
    ]

    for file in uploaded_files[:15]:
        file_data.append([
            Paragraph(str(file.file_name), styles['Normal']),
            str(file.total_records),
            str(file.valid_records),
            str(file.invalid_records),
            f'{file.quality_score}%'
        ])

    file_table = Table(
        file_data,
        repeatRows=1,
        colWidths=[
            2.1 * inch,
            0.7 * inch,
            0.7 * inch,
            0.7 * inch,
            0.7 * inch
        ]
    )

    file_table.setStyle(
        TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#172554')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('PADDING', (0, 0), (-1, -1), 6),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ])
    )

    elements.append(file_table)

    document.build(elements)

    pdf = buffer.getvalue()
    buffer.close()

    response = HttpResponse(
        pdf,
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename="dashboard_report.pdf"'
    )

    return response
