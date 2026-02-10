from django.db import models

class AnalysisRecord(models.Model):
    file = models.FileField(upload_to='csvs/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    summary_data = models.JSONField(default=dict) 

    def __str__(self):
        return f"Upload {self.id} at {self.uploaded_at}"