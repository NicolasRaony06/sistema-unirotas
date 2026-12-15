from datetime import datetime

from django.db import models
from django.utils import timezone

from authentication.models import User

# ESTUDANTES
# chegada de onibus na instituição --> alert
# aviso de atraso --> notice
# inicio da viagem realizado pelo motorista --> notice
# login realizado em dispositivo novo (sendo bem sincero não vale a pena fazer isso agora) --> alert
# ADMIN
# solicitação de troca de senha pedida pelo gestor
# confirmação do cadastro de conta de um gestor
# GESTORES
# solicitação de troca de senha pedida pelo motorista e pelo aluno da cidade
# aviso criado pelo motorista
# 

class NotficationsType(models.TextChoices):
    PASSWORD_RESET = 'PASSWORD_RESET', 'Password_Reset' #precisa ser criado ainda, mas sendo bem sincero não vejo motivos pra ser criado nesse integrador
    TRIP_STARTED = "TRIP_STARTED", "Trip_Started"
    INVITE_CONSUMED = "INVITE_CONSUMED", "Invite_Consumed"
    DEFAULT = "DEFAULT", "Default"

# Create your models here.
class Notification(models.Model):
    title = models.CharField(max_length=120)
    body = models.TextField()
    notification_type = models.CharField(
            max_length=20,
            choices=NotficationsType.choices,
            default=NotficationsType.DEFAULT
        )
    created_at = models.DateTimeField(default=timezone.now)

    def sent_at(self):
        time:float = (timezone.now() - self.created_at).total_seconds()
        if (time*60) <= 10:
            return "agora"
        hour = time//60//60
        minutes = (time-(hour*60*60))//60
        return f"há {int(hour)}h e {int(minutes)}m atrás"

    def trip_user_seen(self):
        return self.notification_trip.all()

    def is_seen(self, recipient):
        not_trip = NotificationTrip.objects.filter(notification=self, user_seen__user__in=[recipient]).exists()
        not_user = NotificationUser.objects.filter(notification=self, seen__isnull=False).exists()
        return not_trip or not_user
    
class NotificationUser(models.Model):
    seen = models.DateTimeField(null=True, blank=True)
    sender = models.ForeignKey("authentication.User", related_name="notications_sent", on_delete=models.CASCADE)
    recipient = models.ForeignKey("authentication.User", related_name="notification_recieved", on_delete=models.CASCADE)
    notification = models.ForeignKey(Notification, related_name="notification_user", on_delete=models.CASCADE)

    def __str__(self):
        return f"de:{self.sender} para:{self.recipient} \n {self.notification} "
class NotificationTrip(models.Model): #possivel melhoria para caso sobre tempo melhorar o seen, neste models ele não marca visto por usuario e sim apenas um usuario marca visto para todos, melhorar caso sobre tempo
    sender = models.ForeignKey("authentication.User", related_name="notifications_sent", on_delete=models.CASCADE)
    trip = models.ForeignKey("operation.Viagem", related_name="notifications_recieved", on_delete=models.CASCADE)
    notification = models.ForeignKey(Notification, related_name="notification_trip", on_delete=models.CASCADE)
    def __str__(self):
        return f"de: {self.sender} para usuarios da viagem : {self.trip} \n {self.notification}"

class UserSeenNotification(models.Model):
    user = models.ForeignKey('authentication.User', related_name="seen_trip_notification", on_delete=models.CASCADE)
    notification = models.ForeignKey(NotificationTrip, related_name="user_seen", on_delete=models.CASCADE)
    date_seen = models.DateField(null=True, blank=True)
    class Meta:
        unique_together = ('user', 'notification')

    def __str__(self):
        return f"{self.user}, {self.notification}"