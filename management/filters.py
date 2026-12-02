import django_filters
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

class BaseNameActiveFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains', label='Nome')
    is_active = django_filters.ChoiceFilter(
        choices = ACTIVE_STATUS_CHOICES,
        label='Status',
        empty_label ='Todos'
    )

class CityFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(
        field_name='nome',
        lookup_expr='icontains',
        label='Nome'
    )
    ibge_code = django_filters.CharFilter(
        field_name='codigo_ibge',
        lookup_expr='icontains',
        label='Código ibge'
    )
    oferted_by_system = django_filters.ChoiceFilter(
        field_name='ofertado_pelo_sistema',
        choices = CITY_STATUS_CHOICES,
        label='Ofertado pelo sistema',
        empty_label = 'Todos'
    )
    manager = django_filters.ModelChoiceFilter(
        field_name='gestor',
        queryset=User.objects.filter(role=UserRole.MANAGER),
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
    license_plate = django_filters.CharFilter(lookup_expr='icontains', label='Placa')
    min_capacity = django_filters.NumberFilter(
        field_name='capacity',
        lookup_expr='gte',
        label='Capacidade mínima'
    )
    
    class Meta:
        model = Bus
        fields = []

class BusStopFilter(BaseNameActiveFilter, django_filters.FilterSet):
    city = django_filters.ModelChoiceFilter(
        queryset=Municipio.objects.none(),
        label='Município',
        empty_label='Todos'
    )

    class Meta:
        model = BusStop
        fields = []

class InstitutionFilter(BaseNameActiveFilter, django_filters.FilterSet):
    city = django_filters.ModelChoiceFilter(
        queryset=Municipio.objects.none(),
        label="Município",
        empty_label = "Todos"
    )

    class Meta:
        model = Institution
        fields = []

class BaseUserFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(
        field_name='user__full_name',
        lookup_expr='icontains', 
        label='Nome'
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
        label='Email'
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

class LineFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(field_name='nome', lookup_expr='icontains', label='Nome')
    is_active = django_filters.ChoiceFilter(
        choices = ACTIVE_STATUS_CHOICES,
        label='Status',
        empty_label ='Todos'
    )
    city = django_filters.ModelChoiceFilter(
        queryset=Municipio.objects.none(),
        label='Município',
        empty_label='Todos'
    )
    driver = django_filters.ModelChoiceFilter(
        field_name='motorista',
        queryset=User.objects.none(),
        label='Motorista',
        empty_label='Todos'
    )
    oferted_institutions = django_filters.ModelMultipleChoiceFilter(
        field_name='instituicoes_ofertadas',
        queryset=Institution.objects.none(),
        label='Instituições Ofertadas',
        conjoined=True
    )

    class Meta:
        model = Linha
        fields = []

