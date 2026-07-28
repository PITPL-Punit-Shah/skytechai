from wagtail import blocks
from wagtail.images.blocks import ImageChooserBlock


class StatisticBlock(blocks.StructBlock):
    value = blocks.CharBlock(required=True)
    label = blocks.CharBlock(required=True)

    class Meta:
        icon = "pick"
        label = "Statistic"


class ServiceCardBlock(blocks.StructBlock):
    icon = blocks.CharBlock(
        required=False,
        help_text="Bootstrap icon (Example: bi-diagram-3)"
    )
    title = blocks.CharBlock(required=True)
    description = blocks.TextBlock(required=True)

    class Meta:
        icon = "list-ul"
        label = "Service Card"


class ConsultationFormBlock(blocks.StructBlock):
    title = blocks.CharBlock(
        default="Get 30-Min Free Expert Consultation"
    )

    button_text = blocks.CharBlock(
        default="Kickstart Your Project"
    )

    service_name = blocks.CharBlock()

    class Meta:
        icon = "form"
        label = "Consultation Form"

class IntroSectionBlock(blocks.StructBlock):

    heading = blocks.CharBlock()

    highlighted_text = blocks.CharBlock(
        required=False
    )

    description = blocks.RichTextBlock()

    description_two = blocks.RichTextBlock(
        required=False
    )

    button_text = blocks.CharBlock(
        default="Request a Call"
    )

    button_link = blocks.PageChooserBlock(
        required=False
    )

    class Meta:
        icon = "doc-full"
        label = "Intro Section"

class HeroSectionBlock(blocks.StructBlock):

    title = blocks.CharBlock()

    subtitle = blocks.TextBlock()

    button_text = blocks.CharBlock(
        default="Let's Talk"
    )

    button_link = blocks.PageChooserBlock(
        required=False
    )

    hero_image = ImageChooserBlock(
        required=False
    )

    class Meta:
        icon = "image"
        label = "Hero Section"

class TechnologyBlock(blocks.StructBlock):
    name = blocks.CharBlock()

    class Meta:
        icon = "code"
        label = "Technology"


class BenefitBlock(blocks.StructBlock):
    icon = blocks.CharBlock(
        required=False,
        help_text="Bootstrap Icon (Example: bi-award)"
    )

    title = blocks.CharBlock()

    description = blocks.TextBlock()

    class Meta:
        icon = "success"
        label = "Benefit"


class IndustryBlock(blocks.StructBlock):
    icon = blocks.CharBlock(
        required=False,
        help_text="Bootstrap Icon (Example: bi-bank)"
    )

    title = blocks.CharBlock()

    class Meta:
        icon = "group"
        label = "Industry"


class WhyChooseBlock(blocks.StructBlock):
    title = blocks.CharBlock()

    description = blocks.TextBlock()

    class Meta:
        icon = "pick"
        label = "Why Choose Item"


class FAQBlock(blocks.StructBlock):
    question = blocks.CharBlock()

    answer = blocks.RichTextBlock()

    class Meta:
        icon = "help"
        label = "FAQ"


class CTASectionBlock(blocks.StructBlock):
    small_text = blocks.CharBlock(
        default="Got a project or partnership in mind?"
    )

    heading = blocks.CharBlock(
        default="Let's Talk"
    )

    button_text = blocks.CharBlock(
        default="Contact Us"
    )

    button_link = blocks.PageChooserBlock(
        required=False
    )

    class Meta:
        icon = "placeholder"
        label = "CTA Section"

class ContactSectionBlock(blocks.StructBlock):

    heading = blocks.CharBlock(
        default="Contact Info"
    )

    description = blocks.TextBlock()

    email = blocks.EmailBlock()

    phone = blocks.CharBlock()

    address_india = blocks.TextBlock()

    address_usa = blocks.TextBlock(
        required=False
    )

    form_heading = blocks.CharBlock(
        default="Get in Touch"
    )

    button_text = blocks.CharBlock(
        default="Kickstart Your Project"
    )

    class Meta:
        icon = "mail"
        label = "Contact Section"

############################################################
# Hero Statistics
############################################################

class StatisticBlock(blocks.StructBlock):

    value = blocks.CharBlock(
        required=True,
        help_text="Example: 100+, 15+, 500+"
    )

    label = blocks.CharBlock(
        required=True,
        help_text="Example: Projects, Clients, Years"
    )

    class Meta:
        icon = "pick"
        label = "Statistic"


############################################################
# Hero Section
############################################################

class ServicesHeroBlock(blocks.StructBlock):

    breadcrumb_title = blocks.CharBlock(
        default="Services"
    )

    title = blocks.CharBlock(
        default="Our Services"
    )

    description = blocks.RichTextBlock()

    class Meta:
        icon = "home"
        label = "Hero Section"


############################################################
# Category Filter
############################################################

class CategoryBlock(blocks.StructBlock):

    title = blocks.CharBlock(
        required=True,
        max_length=100,
        help_text="Category name",
    )

    slug = blocks.CharBlock(
        required=True,
        max_length=100,
        help_text="Unique slug (example: web-development)",
    )

    class Meta:
        icon = "tag"
        label = "Category"

############################################################
# Engagement Model
############################################################

class EngagementModelBlock(blocks.StructBlock):

    icon = blocks.CharBlock(
        required=False,
        default="bi-people",
        help_text="Bootstrap Icon (Example: bi-people)"
    )

    title = blocks.CharBlock(
        required=True
    )

    description = blocks.TextBlock(
        required=True
    )

    class Meta:
        icon = "group"
        label = "Engagement Model"