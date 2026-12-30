from django.db import models

class SpaceIncident(models.Model):
    title = models.CharField(max_length=120, unique=True)
    date = models.DateField(db_index=True)
    agency = models.CharField(max_length=60)
    category = models.CharField(max_length=40)
    description = models.TextField()
    achievement = models.CharField(max_length=200, blank=True)
    source_title = models.CharField(max_length=160)
    source_url = models.URLField()

    class Meta:
        ordering = ["date"]

    def __str__(self):
        return self.title
