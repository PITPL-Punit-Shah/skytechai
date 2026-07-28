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

###############################################################
# Hero Feature Block
###############################################################

class HeroFeatureBlock(blocks.StructBlock):

    text = blocks.CharBlock(
        required=True,
        max_length=100,
        help_text="Example: Certified Developers",
    )

    class Meta:
        icon = "tick"
        label = "Hero Feature"


###############################################################
# Hero Slide Block
###############################################################

class HomeHeroSlideBlock(blocks.StructBlock):

    ###########################################################
    # Left Content
    ###########################################################

    badge = blocks.CharBlock(
        required=False,
        max_length=100,
        help_text="Small label above heading",
    )

    title = blocks.CharBlock(
        required=True,
        max_length=250,
        help_text="Main Hero Heading",
    )

    highlighted_text = blocks.CharBlock(
        required=False,
        max_length=120,
        help_text="Highlighted word in title",
    )

    description = blocks.RichTextBlock(
        required=False,
        features=[
            "bold",
            "italic",
            "link",
        ],
    )

    ###########################################################
    # Images
    ###########################################################

    hero_image = ImageChooserBlock(
        required=False,
        help_text="Hero illustration",
    )

    background_image = ImageChooserBlock(
        required=False,
        help_text="Optional background image",
    )

    ###########################################################
    # Styling
    ###########################################################

    background_class = blocks.CharBlock(
        required=False,
        default="hero-slide--1",
        max_length=50,
        help_text="Example: hero-slide--1",
    )

    ###########################################################
    # Buttons
    ###########################################################

    primary_button_text = blocks.CharBlock(
        required=False,
        default="Learn More",
    )

    primary_button_link = blocks.PageChooserBlock(
        required=False,
    )

    secondary_button_text = blocks.CharBlock(
        required=False,
        default="Contact Us",
    )

    secondary_button_link = blocks.PageChooserBlock(
        required=False,
    )

    ###########################################################
    # Right Side Feature List
    ###########################################################

    features = blocks.ListBlock(
        HeroFeatureBlock(),
        required=False,
        help_text="Right side bullet list",
    )

    ###########################################################
    # Technologies
    ###########################################################

    technologies = blocks.CharBlock(
        required=False,
        help_text="Python • OpenAI • LangChain • TensorFlow",
    )

    ###########################################################
    # Settings
    ###########################################################

    is_active = blocks.BooleanBlock(
        required=False,
        default=True,
        help_text="Show this slide",
    )

    class Meta:
        icon = "image"
        label = "Hero Slide"
        template = "blocks/home_hero_slide.html"


###############################################################
# Statistic Block (Trust Bar)
###############################################################

class StatisticBlock(blocks.StructBlock):

    number = blocks.CharBlock(
        required=True,
        max_length=20,
        help_text="Example: 15+",
    )

    title = blocks.CharBlock(
        required=True,
        max_length=120,
        help_text="Years of Experience",
    )

    icon = blocks.CharBlock(
        required=False,
        max_length=50,
        help_text="Bootstrap icon class (optional)",
    )

    class Meta:
        icon = "placeholder"
        label = "Statistic"

class WhyChooseCardBlock(blocks.StructBlock):
    icon = blocks.CharBlock(
        required=False,
        help_text="Bootstrap Icon (Example: bi-check-circle-fill)",
    )

    title = blocks.CharBlock(
        max_length=150,
    )

    description = blocks.TextBlock(
        required=False,
    )

    class Meta:
        icon = "tick"
        label = "Why Choose Card"


class IntroSectionBlock(blocks.StructBlock):

    # ------------------------------------------
    # Section Heading
    # ------------------------------------------

    label = blocks.CharBlock(
        default="Intelligent Solutions",
        required=False,
    )

    heading = blocks.CharBlock(
        max_length=255,
        default="We Are Sky Tech AI",
    )

    description = blocks.RichTextBlock(
        required=False,
        features=[
            "bold",
            "italic",
            "link",
            "ul",
            "ol",
        ],
    )

    # ------------------------------------------
    # Buttons
    # ------------------------------------------

    primary_button_text = blocks.CharBlock(
        required=False,
        default="About Us",
    )

    primary_button_link = blocks.PageChooserBlock(
        required=False,
    )

    secondary_button_text = blocks.CharBlock(
        required=False,
        default="Contact Us",
    )

    secondary_button_link = blocks.PageChooserBlock(
        required=False,
    )

    # ------------------------------------------
    # Image
    # ------------------------------------------

    image = ImageChooserBlock(
        required=False,
    )

    # ------------------------------------------
    # Why Choose Cards
    # ------------------------------------------

    cards = blocks.ListBlock(
        WhyChooseCardBlock(),
        required=False,
    )

    class Meta:
        icon = "placeholder"
        label = "Introduction Section"
        template = "blocks/home_intro_section.html"

class MissionVisionCardBlock(blocks.StructBlock):
    icon = blocks.CharBlock(
        required=False,
        default="bi-bullseye",
        help_text="Bootstrap Icon (Example: bi-bullseye)",
    )

    title = blocks.CharBlock(
        max_length=150,
    )

    description = blocks.RichTextBlock(
        required=False,
        features=[
            "bold",
            "italic",
            "link",
            "ul",
            "ol",
        ],
    )

    class Meta:
        icon = "doc-full"
        label = "Mission / Vision Card"


class MissionVisionSectionBlock(blocks.StructBlock):

    # ===================================================
    # Section Heading
    # ===================================================

    label = blocks.CharBlock(
        required=False,
        default="Our Purpose",
    )

    heading = blocks.CharBlock(
        max_length=255,
        default="Mission & Vision",
    )

    description = blocks.RichTextBlock(
        required=False,
        features=[
            "bold",
            "italic",
            "link",
        ],
    )

    # ===================================================
    # Mission Card
    # ===================================================

    mission = MissionVisionCardBlock()

    # ===================================================
    # Vision Card
    # ===================================================

    vision = MissionVisionCardBlock()

    class Meta:
        icon = "placeholder"
        label = "Mission & Vision"
        template = "blocks/home_mission_vision.html"


class ProcessStepBlock(blocks.StructBlock):
    step_number = blocks.CharBlock(
        required=False,
        default="01",
        help_text="Example: 01, 02, 03",
    )

    icon = blocks.CharBlock(
        required=False,
        help_text="Bootstrap Icon (Example: bi-lightbulb)",
    )

    title = blocks.CharBlock(
        max_length=150,
    )

    description = blocks.RichTextBlock(
        required=False,
        features=[
            "bold",
            "italic",
            "link",
        ],
    )

    class Meta:
        icon = "list-ul"
        label = "Process Step"


class DevelopmentProcessBlock(blocks.StructBlock):

    ####################################################
    # Section Heading
    ####################################################

    label = blocks.CharBlock(
        required=False,
        default="Our Process",
    )

    heading = blocks.CharBlock(
        max_length=255,
        default="Our Development Process",
    )

    description = blocks.RichTextBlock(
        required=False,
        features=[
            "bold",
            "italic",
            "link",
        ],
    )

    ####################################################
    # CTA
    ####################################################

    button_text = blocks.CharBlock(
        required=False,
        default="Start Your Project",
    )

    button_link = blocks.PageChooserBlock(
        required=False,
    )

    ####################################################
    # Process Steps
    ####################################################

    steps = blocks.ListBlock(
        ProcessStepBlock(),
        required=False,
    )

    class Meta:
        icon = "tasks"
        label = "Development Process"
        template = "blocks/home_development_process.html"

class TechnologyItemBlock(blocks.StructBlock):

    title = blocks.CharBlock(
        max_length=100,
    )

    logo = ImageChooserBlock(
        required=False,
    )

    description = blocks.TextBlock(
        required=False,
    )

    class Meta:
        icon = "placeholder"
        label = "Technology"


class TechnologyTabBlock(blocks.StructBlock):

    tab_name = blocks.CharBlock(
        max_length=100,
        help_text="Example: AI, Frontend, Backend",
    )

    technologies = blocks.ListBlock(
        TechnologyItemBlock(),
        required=False,
    )

    class Meta:
        icon = "folder-open-1"
        label = "Technology Tab"


class TechnologyStackSectionBlock(blocks.StructBlock):

    ####################################################
    # Heading
    ####################################################

    label = blocks.CharBlock(
        required=False,
        default="Technology Stack",
    )

    heading = blocks.CharBlock(
        max_length=255,
        default="Technologies We Work With",
    )

    description = blocks.RichTextBlock(
        required=False,
    )

    ####################################################
    # Tabs
    ####################################################

    tabs = blocks.ListBlock(
        TechnologyTabBlock(),
        required=False,
    )

    class Meta:
        icon = "code"
        label = "Technology Stack"
        template = "blocks/home_technology_stack.html"

class AssuranceItemBlock(blocks.StructBlock):
    icon = blocks.CharBlock(
        required=False,
        default="bi-check-circle-fill",
        help_text="Bootstrap Icon class",
    )

    title = blocks.CharBlock(
        max_length=150,
    )

    description = blocks.TextBlock(
        required=False,
    )

    class Meta:
        icon = "tick"
        label = "Assurance Item"


class HiringStepBlock(blocks.StructBlock):
    step_number = blocks.CharBlock(
        required=False,
        default="01",
    )

    title = blocks.CharBlock(
        max_length=150,
    )

    description = blocks.TextBlock(
        required=False,
    )

    class Meta:
        icon = "list-ul"
        label = "Hiring Step"


class HireDevelopersBlock(blocks.StructBlock):

    ####################################################
    # Section
    ####################################################

    label = blocks.CharBlock(
        required=False,
        default="Hire Developers",
    )

    heading = blocks.CharBlock(
        max_length=255,
        default="Hire Dedicated Developers",
    )

    description = blocks.RichTextBlock(
        required=False,
    )

    ####################################################
    # Assurance
    ####################################################

    assurance_items = blocks.ListBlock(
        AssuranceItemBlock(),
        required=False,
    )

    ####################################################
    # Hiring Steps
    ####################################################

    hiring_steps = blocks.ListBlock(
        HiringStepBlock(),
        required=False,
    )

    ####################################################
    # CTA
    ####################################################

    button_text = blocks.CharBlock(
        required=False,
        default="Hire Developers",
    )

    button_link = blocks.PageChooserBlock(
        required=False,
    )

    class Meta:
        icon = "user"
        label = "Hire Developers"
        template = "blocks/home_hire_developers.html"

class IndustryCardBlock(blocks.StructBlock):

    image = ImageChooserBlock(
        required=False,
    )

    icon = blocks.CharBlock(
        required=False,
        help_text="Bootstrap Icon (Optional)",
    )

    title = blocks.CharBlock(
        max_length=150,
    )

    description = blocks.TextBlock(
        required=False,
    )

    button_text = blocks.CharBlock(
        required=False,
        default="Learn More",
    )

    button_page = blocks.PageChooserBlock(
        required=False,
    )

    class Meta:
        icon = "site"
        label = "Industry Card"


class IndustriesSectionBlock(blocks.StructBlock):

    ####################################################
    # Section Heading
    ####################################################

    label = blocks.CharBlock(
        required=False,
        default="Industries We Serve",
    )

    heading = blocks.CharBlock(
        max_length=255,
        default="Solutions Across Industries",
    )

    description = blocks.RichTextBlock(
        required=False,
    )

    ####################################################
    # Industry Cards
    ####################################################

    industries = blocks.ListBlock(
        IndustryCardBlock(),
        required=False,
    )

    class Meta:
        icon = "site"
        label = "Industries Section"
        template = "blocks/home_industries_section.html"

class ClientLogoBlock(blocks.StructBlock):

    company_name = blocks.CharBlock(
        max_length=150,
        required=False,
        help_text="Used as fallback alt text.",
    )

    logo = ImageChooserBlock(
        required=True,
    )

    website_url = blocks.URLBlock(
        required=False,
    )

    alt_text = blocks.CharBlock(
        required=False,
        max_length=255,
        help_text="Accessibility image alt text.",
    )

    open_in_new_tab = blocks.BooleanBlock(
        required=False,
        default=True,
    )

    class Meta:
        icon = "image"
        label = "Client Logo"


class ClientsSectionBlock(blocks.StructBlock):

    ####################################################
    # Section Heading
    ####################################################

    label = blocks.CharBlock(
        required=False,
        default="Trusted By",
    )

    heading = blocks.CharBlock(
        max_length=255,
        default="Our Clients",
    )

    description = blocks.RichTextBlock(
        required=False,
    )

    ####################################################
    # Logos
    ####################################################

    clients = blocks.ListBlock(
        ClientLogoBlock(),
        required=False,
    )

    class Meta:
        icon = "group"
        label = "Clients"
        template = "blocks/home_clients_section.html"

class TestimonialBlock(blocks.StructBlock):

    photo = ImageChooserBlock(
        required=False,
    )

    name = blocks.CharBlock(
        max_length=150,
    )

    designation = blocks.CharBlock(
        max_length=150,
        required=False,
    )

    company = blocks.CharBlock(
        max_length=150,
        required=False,
    )

    rating = blocks.IntegerBlock(
        default=5,
        min_value=1,
        max_value=5,
    )

    testimonial = blocks.RichTextBlock(
        required=True,
        features=[
            "bold",
            "italic",
            "link",
        ],
    )

    class Meta:
        icon = "user"
        label = "Testimonial"


class TestimonialsSectionBlock(blocks.StructBlock):

    ####################################################
    # Section Heading
    ####################################################

    label = blocks.CharBlock(
        required=False,
        default="Testimonials",
    )

    heading = blocks.CharBlock(
        max_length=255,
        default="What Our Clients Say",
    )

    description = blocks.RichTextBlock(
        required=False,
    )

    ####################################################
    # Testimonials
    ####################################################

    testimonials = blocks.ListBlock(
        TestimonialBlock(),
        required=False,
    )

    class Meta:
        icon = "group"
        label = "Testimonials"
        template = "blocks/home_testimonials_section.html"

class FAQItemBlock(blocks.StructBlock):

    question = blocks.CharBlock(
        max_length=255,
    )

    answer = blocks.RichTextBlock(
        required=True,
    )
    class Meta:
        icon = "help"
        label = "FAQ"
class FAQSectionBlock(blocks.StructBlock):

    ####################################################
    # Section Heading
    ####################################################

    label = blocks.CharBlock(
        required=False,
        default="Frequently Asked Questions",
    )

    heading = blocks.CharBlock(
        max_length=255,
        default="Got Questions? We've Got Answers",
    )

    description = blocks.RichTextBlock(
        required=False,
    )

    ####################################################
    # FAQs
    ####################################################

    faqs = blocks.ListBlock(
        FAQItemBlock(),
        required=False,
    )

    class Meta:
        icon = "help"
        label = "FAQ Section"
        template = "blocks/home_faq_section.html"