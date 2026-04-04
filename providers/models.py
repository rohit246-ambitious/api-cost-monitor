from django.db import models
from django.conf import settings
from common.utils.encryption import encrypt_text, decrypt_text

class Provider(models.Model):
    PROVIDER_CHOICES = (
        ("openai", "OpenAI"),
        ("stripe", "Stripe"),
        ("aws", "AWS"),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=50, choices=PROVIDER_CHOICES)
    api_key = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.api_key.startswith("gAAAA"):  # already encrypted check
            self.api_key = encrypt_text(self.api_key)
        super().save(*args, **kwargs)

    def get_api_key(self):
        return decrypt_text(self.api_key)

    def __str__(self):
        return f"{self.user.email} for {self.name}"

class UsageRecord(models.Model):
    provider = models.ForeignKey(Provider, on_delete=models.CASCADE)
    date = models.DateField()
    usage = models.FloatField()  # tokens, calls, etc.
    cost = models.FloatField()

    def __str__(self):
        return f"{self.provider.name} - {self.date}"
