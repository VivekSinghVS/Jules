from django.db import models

class Hardware(models.Model):
    name = models.CharField(max_length=100)
    serial_number = models.CharField(max_length=100, unique=True)
    purchase_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=50, choices=[('Active', 'Active'), ('Retired', 'Retired')], default='Active')

    def __str__(self):
        return f"{self.name} ({self.serial_number})"

class Server(models.Model):
    hostname = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField()
    os = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.hostname} ({self.ip_address})"

class Backup(models.Model):
    server = models.ForeignKey(Server, on_delete=models.CASCADE)
    backup_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, choices=[('Success', 'Success'), ('Failed', 'Failed')])

    def __str__(self):
        return f"Backup for {self.server.hostname} on {self.backup_date}"

class Mobile(models.Model):
    model = models.CharField(max_length=100)
    imei = models.CharField(max_length=50, unique=True)
    assigned_to = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.model} ({self.imei})"

class SIM(models.Model):
    phone_number = models.CharField(max_length=20, unique=True)
    carrier = models.CharField(max_length=50)
    assigned_to = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.phone_number} - {self.carrier}"

class ServiceRequest(models.Model):
    requester = models.CharField(max_length=100)
    issue_description = models.TextField()
    status = models.CharField(max_length=20, choices=[('Open', 'Open'), ('In Progress', 'In Progress'), ('Closed', 'Closed')], default='Open')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request by {self.requester} - {self.status}"

class RemoteSupport(models.Model):
    session_id = models.CharField(max_length=100, unique=True)
    user = models.CharField(max_length=100)
    started_at = models.DateTimeField(auto_now_add=True)
    ended_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Session {self.session_id} for {self.user}"
