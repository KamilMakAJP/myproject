from django.db import models

class Photo(models.Model):
    title = models.CharField(max_length=100)          # krótki tekst
    location = models.CharField(max_length=100)       # dodatkowe pole tematyczne
    camera = models.CharField(max_length=100)         # dodatkowe pole tematyczne
    description = models.TextField()                  # dłuższy tekst
    date_taken = models.DateField()                   # data
    is_favorite = models.BooleanField(default=False)  # pole logiczne (tak/nie)

    def __str__(self):
        return f"{self.title} ({self.date_taken})"