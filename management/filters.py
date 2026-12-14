import datetime
import django_filters
from django import forms
from django.db.models import Q
from .models import Bus, BusStop, Municipio, Institution, Linha
from authentication.models import User, UserRole, PersonelProfile, StudentProfile

ACTIVE_STATUS_CHOICES = (
    (True, 'Ativo'),
    (False, 'Inativo')
)

CITY_STATUS_CHOICES = (
    (True, 'Ofertado'),
    (False, 'Não ofertado')
)

PERIOD_CHOICES = (
    ('MANHA', 'Manhã'),
    ('TARDE', 'Tarde'),
    ('NOITE', 'Noite')
)

class BaseNameActiveFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(
        lookup_expr='icontains', 
        label='Nome',
    )
    is_active = django_filters.ChoiceFilter(
        choices = ACTIVE_STATUS_CHOICES,
        label='Status',
        empty_label ='Todos'
    )

class CityFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(
        field_name='nome',
        lookup_expr='icontains',
        label='Nome',
        widget=forms.TextInput(attrs={'placeholder': 'Ex: São Miguel'})
    )
    ibge_code = django_filters.CharFilter(
        field_name='codigo_ibge',
        lookup_expr='icontains',
        label='Código ibge',
        widget=forms.TextInput(attrs={'placeholder': 'Ex: 2409407'})
    )
    oferted_by_system = django_filters.ChoiceFilter(
        field_name='ofertado_pelo_sistema',
        choices = CITY_STATUS_CHOICES,
        label='Ofertado pelo sistema',
        empty_label = 'Todos'
    )
    manager = django_filters.ModelChoiceFilter(
        field_name='gestor',
        queryset=PersonelProfile.objects.filter(user__role=UserRole.MANAGER),
        label='Gestor',
        empty_label='Todos'
    )

    class Meta:
        model = Municipio
        fields = []

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if not user or user.role != UserRole.ADMIN:
            self.filters.pop('manager', None)

class BusFilter(BaseNameActiveFilter, django_filters.FilterSet):
    license_plate = django_filters.CharFilter(
        lookup_expr='icontains', 
        label='Placa',
        widget=forms.TextInput(attrs={'placeholder': 'Ex: ABC-1234'})
    )
    min_capacity = django_filters.NumberFilter(
        field_name='capacity',
        lookup_expr='gte',
        label='Capacidade mínima',
        widget=forms.NumberInput(attrs={'placeholder': 'Ex: 36'})
    )
    
    class Meta:
        model = Bus
        fields = []

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        name_filter = self.filters.get('name')
        name_filter.extra['widget'] = forms.TextInput(attrs={'placeholder': 'Ex: Ônibus 001'})

class BusStopFilter(BaseNameActiveFilter, django_filters.FilterSet):
    city = django_filters.ModelChoiceFilter(
        queryset=Municipio.objects.none(),
        label='Município',
        empty_label='Todos'
    )

    class Meta:
        model = BusStop
        fields = []

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        name_filter = self.filters.get('name')
        name_filter.extra['widget'] = forms.TextInput(attrs={'placeholder': 'Ex: Biblioteca'})

class InstitutionFilter(BaseNameActiveFilter, django_filters.FilterSet):
    city = django_filters.ModelChoiceFilter(
        queryset=Municipio.objects.none(),
        label="Município",
        empty_label = "Todos"
    )

    class Meta:
        model = Institution
        fields = []

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        name_filter = self.filters.get('name')
        name_filter.extra['widget'] = forms.TextInput(attrs={'placeholder': 'Ex: IFRN'})

class BaseUserFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(
        field_name='user__full_name',
        lookup_expr='icontains', 
        label='Nome',
        widget=forms.TextInput(attrs={'placeholder': 'Ex: Emilly'})
    )
    is_active = django_filters.ChoiceFilter(
        field_name='user__is_active',
        choices = ACTIVE_STATUS_CHOICES,
        label='Status',
        empty_label ='Todos'
    )
    email = django_filters.CharFilter(
        field_name='user__email',
        lookup_expr='icontains',
        label='Email',
        widget=forms.TextInput(attrs={'placeholder': 'Ex: email@dominio.com'})
    )

class PersonnelFilter(BaseUserFilter, django_filters.FilterSet):
    city = django_filters.ModelChoiceFilter(
        queryset=Municipio.objects.all(),
        label='Município',
        empty_label ='Todos'
    )

    class Meta:
        model = PersonelProfile
        fields = []

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if not user or user.role != UserRole.ADMIN:
            self.filters.pop('city', None)

class StudentFilter(BaseUserFilter, django_filters.FilterSet):
    institution = django_filters.ModelChoiceFilter(
        queryset=Institution.objects.none(),
        label="Instituição",
        empty_label="Todas"
    )

    class Meta:
        model = StudentProfile
        fields = []

class LineFilter(BaseNameActiveFilter, django_filters.FilterSet):
    city = django_filters.ModelChoiceFilter(
        queryset=Municipio.objects.none(),
        label='Município',
        empty_label='Todos'
    )
    period = django_filters.ChoiceFilter(
        choices=PERIOD_CHOICES,
        method='filter_by_period',
        label='Turno',
        empty_label='Todos'
    )
    offered_institutions = django_filters.ModelMultipleChoiceFilter(
        field_name='instituicoes_ofertadas',
        queryset=Institution.objects.none(),
        label='Instituições Ofertadas',
        conjoined=True,
        widget=forms.CheckboxSelectMultiple
    )
    driver = django_filters.ModelChoiceFilter(
        field_name='motorista',
        queryset=User.objects.none(),
        label='Motorista',
        empty_label='Todos'
    )

    class Meta:
        model = Linha
        fields = []

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        name_filter = self.filters.get('name')
        name_filter.field_name = 'nome'
        name_filter.extra['widget'] = forms.TextInput(attrs={'placeholder': 'Ex: Linha 001'})
        
    def filter_by_period(self, queryset, name, value):
        morning = datetime.time(6, 0)
        afternoon = datetime.time(12, 0)
        evening = datetime.time(18, 0)

        if value == 'MANHA':
            return queryset.filter(horario_inicio__gte=morning, horario_inicio__lt=afternoon)
        elif value == 'TARDE':
            return queryset.filter(horario_inicio__gte=afternoon, horario_inicio__lt=evening)
        elif value == 'NOITE':
            return queryset.filter(Q(horario_inicio__gte=evening) | Q(horario_inicio__lt=morning))
        return queryset

