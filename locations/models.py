from django.db import models

class State(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class LGA(models.Model):
    name = models.CharField(max_length=100)
    state = models.ForeignKey(State, on_delete=models.CASCADE, related_name='lgas')

    def __str__(self):
        return f"{self.name} - {self.state.name}"
    

class Ward(models.Model):
    name = models.CharField(max_length=255)

    lga = models.ForeignKey(
        LGA,
        on_delete=models.CASCADE,
        related_name='wards'
    )

    def __str__(self):
        return self.name

    @property
    def state(self):
        return self.lga.state    


class PollingUnit(models.Model):
    name = models.CharField(max_length=255)
    code = models.CharField(
    max_length=50,
    unique=True,
    db_index=True,
    help_text="Official INEC Polling Unit Code"
    )
    #lga = models.ForeignKey(LGA, on_delete=models.CASCADE, related_name='polling_units')
    ward = models.ForeignKey(
        'Ward',
        on_delete=models.CASCADE,
        related_name='polling_units',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name
    
    @property
    def lga(self):
        if self.ward:
            return self.ward.lga
        return None

    @property
    def state(self):
        if self.ward:
            return self.ward.lga.state
        return None
