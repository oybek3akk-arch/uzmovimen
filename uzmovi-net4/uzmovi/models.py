from django.db import models

class Banner(models.Model):
    rasm = models.ImageField(upload_to="banner/")
    yozuv = models.CharField(max_length=255)

    def __str__(self):
        return self.yozuv
    
class Video(models.Model):
    nomi = models.CharField(max_length=255, null=True, blank=True)
    janr = models.CharField(max_length=255)
    davlati = models.CharField(max_length=255)
    yili = models.IntegerField()
    tili = models.CharField(max_length=255)
    davomiyligi = models.IntegerField()
    yosh = models.IntegerField()
    izoh = models.TextField()
    def __str__(self):  
        return self.nomi