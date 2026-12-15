from .views import lista_viagens, concluir_viagem, comecar_viagem, lista_alunos, lista_moderadores, definir_moderador, lista_linhas, index_aluno, alocar_aluno, cancelar_inscricao_na_viagem, alterar_presenca,lista_alunos_moderador, concluir_parada, cancelar_parada, iniciar_percurso_motorista, cancelar_viagem, pausar_viagem, send_driver_notification
from django.urls import path

urlpatterns = [
    path('viagens/', lista_viagens, name='lista_viagens'),
    path('viagens/<int:parada_id>/concluir', concluir_parada, name='concluir_parada'),
    path('viagens/<int:parada_id>/cancelar', cancelar_parada, name='cancelar_parada'),
    path('viagens/concluir/<int:viagem_id>', concluir_viagem, name='concluir_viagem'),
    path('viagens/cancelar/<int:viagem_id>', cancelar_viagem, name='cancelar_viagem'),
    path('viagens/pausar/<int:viagem_id>', pausar_viagem, name='pausar_viagem'),
    path('viagens/comecar/<int:viagem_id>', comecar_viagem, name='comecar_viagem'),
    path('viagem/<int:viagem_id>/alunos/', lista_alunos, name='lista_alunos'),
    path('viagem/<int:viagem_id>/moderadores/', lista_moderadores, name='lista_moderadores'),
    path('viagem/inciar_percurso/<int:route_id>', iniciar_percurso_motorista, name="iniciar_percurso_motorista"),
    path('usuario-viagem/<int:usuario_viagem_id>/definir-moderador/', definir_moderador, name='definir_moderador'),
    path('linhas/', lista_linhas, name='lista_linhas'),
    path('linhas/<int:indice>/', lista_linhas, name='lista_linhas_indice'),
    path('aluno/home', index_aluno, name='index_aluno'),
    path('aluno/home/alocar', alocar_aluno, name='alocar_aluno'),
    path('aluno/home/cancelar', cancelar_inscricao_na_viagem, name='cancelar_inscricao_na_viagem'),
    path('aluno/home/alterar', alterar_presenca, name='alterar_presenca'),
    path('aluno/home/<int:viagem_id>/alunos/', lista_alunos_moderador, name='lista_alunos_moderador'),
    path('send_not/<int:trip_id>/', send_driver_notification, name="notification_send")
]