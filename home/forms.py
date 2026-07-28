from django import forms


class ContactForm(forms.Form):

    HELP_CHOICES = [

        ("Consultation", "Consultation"),

        ("Development", "Development"),

        ("Hire Dedicated Developers", "Hire Dedicated Developers"),

        ("Support", "Support"),

        ("Partnership", "Partnership"),

    ]

    SERVICE_CHOICES = [

        ("AI/ML Development", "AI/ML Development"),

        ("Web Development", "Web Development"),

        ("Mobile App Development", "Mobile App Development"),

        ("Liferay Development", "Liferay Development"),

        ("Portal / CMS Development", "Portal / CMS Development"),

        ("Cloud Services", "Cloud Services"),

        ("SaaS Development", "SaaS Development"),

        ("UI/UX Design", "UI/UX Design"),

        ("QA & Testing", "QA & Testing"),

        ("Other", "Other"),

    ]

    full_name = forms.CharField(

        max_length=150,

        widget=forms.TextInput(

            attrs={

                "class": "form-control",

                "placeholder": "John Doe",

            }

        ),

    )

    email = forms.EmailField(

        widget=forms.EmailInput(

            attrs={

                "class": "form-control",

                "placeholder": "you@company.com",

            }

        ),

    )

    phone = forms.CharField(

        max_length=30,

        required=True,

        widget=forms.TextInput(

            attrs={

                "class": "form-control",

                "placeholder": "+91 XXXXX XXXXX",

            }

        ),

    )

    company = forms.CharField(

        max_length=150,

        required=False,

        widget=forms.TextInput(

            attrs={

                "class": "form-control",

                "placeholder": "Your company name",

            }

        ),

    )

    help_type = forms.ChoiceField(

        choices=HELP_CHOICES,

        widget=forms.Select(

            attrs={

                "class": "form-select",

            }

        ),

    )

    service = forms.ChoiceField(

        choices=SERVICE_CHOICES,

        widget=forms.Select(

            attrs={

                "class": "form-select",

            }

        ),

    )

    project_details = forms.CharField(

        required=False,

        widget=forms.Textarea(

            attrs={

                "class": "form-control",

                "rows": 5,

                "placeholder": "Tell us about your goals, timeline and budget range",

            }

        ),

    )

    nda = forms.BooleanField(

        required=False,

    )