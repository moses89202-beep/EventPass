from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from .models import Organizer, Event
from django.utils import timezone
User = get_user_model()


class OrganizerSignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    organizer_name = forms.CharField(max_length=150, label="Organization / Brand Name")
    contact_email = forms.EmailField(label="Public Contact Email")
    bio = forms.CharField(
        required=False,
        label="Organization Bio",
        widget=forms.Textarea(attrs={"rows": 3}),
    )
    logo = forms.ImageField(required=False, label="Organization Logo")
    
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def clean_organizer_name(self):
        name = self.cleaned_data["organizer_name"].strip()
        if Organizer.objects.filter(name__iexact=name).exists():
            raise forms.ValidationError("An organizer with this name already exists.")
        return name

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
            Organizer.objects.get_or_create(
                user=user,
                defaults={
                    "name": self.cleaned_data["organizer_name"].strip(),
                    "contact_email": self.cleaned_data["contact_email"],
                    "bio": self.cleaned_data.get("bio", "").strip(),
                    "logo": self.cleaned_data.get("logo"),
                },
            )
        return user


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ("title", "description", "venue", "capacity", "start_at", "banner", "is_published")
        widgets = {
            "capacity": forms.NumberInput(attrs={"min": 1}),
            "start_at": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }
    def clean_start_at(self):
        start_at = self.cleaned_data.get("start_at")
        if not start_at:
            return start_at

        is_new = self.instance.pk is None
        changed = "start_at" in self.changed_data
        if (is_new or changed) and start_at <= timezone.now():
            raise forms.ValidationError("Event start time must be in the future.")

        return start_at    




class OrganizerProfileForm(forms.ModelForm):
    email = forms.EmailField(required=True, label="Account Email")

    class Meta:
        model = Organizer
        fields = ("name", "contact_email", "bio", "logo")

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user
        if user:
            self.fields["email"].initial = user.email

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        qs = Organizer.objects.filter(name__iexact=name)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("An organizer with this name already exists.")
        return name

    def save(self, commit=True):
        organizer = super().save(commit=commit)
        if self.user and commit:
            self.user.email = self.cleaned_data["email"]
            self.user.save(update_fields=["email"])
        return organizer