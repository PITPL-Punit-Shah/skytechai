# ==========================================================
# Django Imports
# ==========================================================

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.core.paginator import Paginator
from django.db import models
from django.db.models import Q
from django.shortcuts import redirect
from django.template.response import TemplateResponse
from django.utils.html import strip_tags
from django.utils.text import Truncator

# ==========================================================
# ModelCluster
# ==========================================================

from modelcluster.fields import ParentalKey

# ==========================================================
# Wagtail Imports
# ==========================================================

from wagtail.search import index
from wagtail.models import Page, Orderable
from wagtail.fields import RichTextField, StreamField
from wagtail.images import get_image_model_string
from wagtail.images.models import Image
from wagtail.documents import get_document_model

from wagtail.admin.panels import (
    FieldPanel,
    InlinePanel,
    MultiFieldPanel,
)

from wagtail.snippets.models import register_snippet

# ==========================================================
# Local Imports
# ==========================================================

from .forms import ContactForm

from .blocks import (
    HeroSectionBlock,
    HomeHeroSlideBlock,
    ServicesHeroBlock,

    StatisticBlock,
    IntroSectionBlock,
    MissionVisionSectionBlock,
    DevelopmentProcessBlock,
    TechnologyStackSectionBlock,
    HireDevelopersBlock,
    IndustriesSectionBlock,
    ClientsSectionBlock,
    TestimonialsSectionBlock,
    FAQSectionBlock,

    ConsultationFormBlock,
    ServiceCardBlock,
    TechnologyBlock,
    BenefitBlock,
    IndustryBlock,
    WhyChooseBlock,
    FAQBlock,
    CTASectionBlock,
    ContactSectionBlock,
    CategoryBlock,
    EngagementModelBlock,
)

# ==========================================================
# Blog Category Snippet
# ==========================================================


@register_snippet
class BlogCategory(models.Model):
    """
    Blog Categories
    """

    name = models.CharField(
        max_length=150,
        unique=True,
    )

    slug = models.SlugField(
        unique=True,
    )

    panels = [
        FieldPanel("name"),
        FieldPanel("slug"),
    ]

    class Meta:
        ordering = ["name"]
        verbose_name = "Blog Category"
        verbose_name_plural = "Blog Categories"

    def __str__(self):
        return self.name


# ==========================================================
# Service Category Snippet
# ==========================================================


@register_snippet
class ServiceCategory(models.Model):
    """
    Reusable Service Categories.
    """

    title = models.CharField(
        max_length=100,
        unique=True,
    )

    slug = models.SlugField(
        unique=True,
    )

    sort_order = models.PositiveIntegerField(
        default=0,
    )

    panels = [
        FieldPanel("title"),
        FieldPanel("slug"),
        FieldPanel("sort_order"),
    ]

    class Meta:
        ordering = [
            "sort_order",
            "title",
        ]
        verbose_name = "Service Category"
        verbose_name_plural = "Service Categories"

    def __str__(self):
        return self.title

# ==========================================================
# Home Page
# ==========================================================

class HomePage(Page):
    """
    Homepage of the website.
    """

    template = "home/home_page.html"

    parent_page_types = []

    subpage_types = [
        "home.AboutPage",
        "home.ServicesIndexPage",
        "home.BlogIndexPage",
        "home.ContactPage",
        # "home.TeamPage",
        # "home.PortfolioPage",
    ]

    # ==========================================================
    # Hero Slider
    # ==========================================================

    hero = StreamField(
        [
            (
                "slide",
                HomeHeroSlideBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="Hero Slides",
        help_text="Homepage Hero Carousel",
    )

    # ==========================================================
    # Hero Statistics
    # ==========================================================

    statistics = StreamField(
        [
            (
                "statistic",
                StatisticBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="Hero Statistics",
        help_text="Homepage Trust Statistics",
    )
    # ==========================================================
    # Introduction
    # ==========================================================

    introduction = StreamField(
        [
            (
                "intro",
                IntroSectionBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="Introduction",
        help_text="Homepage Introduction Section",
    )
    # ==========================================================
    # Mission & Vision
    # ==========================================================

    mission_vision = StreamField(
        [
            (
                "mission_vision",
                MissionVisionSectionBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="Mission & Vision",
    )
    # ==========================================================
    # Development Process
    # ==========================================================

    development_process = StreamField(
        [
            (
                "development_process",
                DevelopmentProcessBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="Development Process",
        help_text="Development Process Section",
    )

    # ==========================================================
    # Technology Stack
    # ==========================================================

    technology_stack = StreamField(
        [
            (
                "technology_stack",
                TechnologyStackSectionBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="Technology Stack",
        help_text="Technology Categories & Technologies",
    )

    # ==========================================================
    # Hire Developers
    # ==========================================================

    hire_developers = StreamField(
        [
            (
                "hire_developers",
                HireDevelopersBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="Hire Developers",
        help_text="Hire Developers Section",
    )

    # ==========================================================
    # Industries
    # ==========================================================

    industries = StreamField(
        [
            (
                "industries",
                IndustriesSectionBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="Industries",
        help_text="Industries We Serve",
    )

    # ==========================================================
    # Clients
    # ==========================================================

    clients = StreamField(
        [
            (
                "clients",
                ClientsSectionBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="Clients",
        help_text="Client Logos",
    )

    # ==========================================================
    # Testimonials
    # ==========================================================

    testimonials = StreamField(
        [
            (
                "testimonials",
                TestimonialsSectionBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="Testimonials",
        help_text="Client Testimonials",
    )
    # ==========================================================
    # Latest Blogs
    # ==========================================================

    blogs_label = models.CharField(
        max_length=100,
        default="Latest Articles",
    )

    blogs_heading = models.CharField(
        max_length=255,
        default="Latest Blogs & Insights",
    )

    blogs_description = RichTextField(
        blank=True,
    )

    blogs_button_text = models.CharField(
        max_length=100,
        default="View All Blogs",
    )

    blogs_button_page = models.ForeignKey(
        "wagtailcore.Page",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    # ==========================================================
    # FAQ
    # ==========================================================

    faq = StreamField(
        [
            (
                "faq",
                FAQSectionBlock(),
            ),
        ],
        use_json_field=True,
        blank=True,
        verbose_name="FAQ",
        help_text="Frequently Asked Questions",
    )

    # ==========================================================
    # Contact Preview
    # ==========================================================

    contact_heading = models.CharField(
        max_length=255,
        default="Let's Build Something Amazing Together",
    )

    contact_description = RichTextField(
        blank=True,
    )

    contact_page = models.ForeignKey(
        "home.ContactPage",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        help_text="Select the Contact Page to display on the homepage.",
    )
    # ==========================================================
    # Wagtail Admin Panels
    # ==========================================================

    content_panels = Page.content_panels + [

        ######################################################
        # Hero Slider
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("hero"),
            ],
            heading="Hero Slider",
        ),

        ######################################################
        # Hero Statistics
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("statistics"),
            ],
            heading="Hero Statistics",
        ),

        ######################################################
        # Introduction
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("introduction"),
            ],
            heading="Introduction Section",
        ),

        ######################################################
        # Mission & Vision
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("mission_vision"),
            ],
            heading="Mission & Vision",
        ),

        ######################################################
        # Development Process
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("development_process"),
            ],
            heading="Development Process",
        ),

        ######################################################
        # Technology Stack
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("technology_stack"),
            ],
            heading="Technology Stack",
        ),

        ######################################################
        # Hire Developers
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("hire_developers"),
            ],
            heading="Hire Developers",
        ),

        ######################################################
        # Industries
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("industries"),
            ],
            heading="Industries",
        ),

        ######################################################
        # Clients
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("clients"),
            ],
            heading="Clients",
        ),

        ######################################################
        # Testimonials
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("testimonials"),
            ],
            heading="Testimonials",
        ),

        ######################################################
        # Latest Blogs
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("blogs_label"),
                FieldPanel("blogs_heading"),
                FieldPanel("blogs_description"),
                FieldPanel("blogs_button_text"),
                FieldPanel("blogs_button_page"),
            ],
            heading="Latest Blogs",
        ),

        ######################################################
        # FAQ
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("faq"),
            ],
            heading="Frequently Asked Questions",
        ),

        ######################################################
        # Contact Preview
        ######################################################

        MultiFieldPanel(
            [
                FieldPanel("contact_heading"),
                FieldPanel("contact_description"),
                FieldPanel("contact_page"),
            ],
            heading="Contact Preview",
        ),
    ]
    # ==========================================================
    # Promote Panels
    # ==========================================================

    promote_panels = Page.promote_panels

    # ==========================================================
    # Settings Panels
    # ==========================================================

    settings_panels = Page.settings_panels

    # ==========================================================
    # Search Fields
    # ==========================================================

    search_fields = Page.search_fields + [

        index.SearchField(
            "title",
            boost=5,
        ),

        index.AutocompleteField(
            "title",
        ),

        index.SearchField(
            "blogs_heading",
        ),

        index.SearchField(
            "contact_heading",
        ),
    ]
    # ==========================================================
    # Helper Properties
    # ==========================================================

    @property
    def card_image(self):
        """
        Returns the homepage card image.

        Uses the first hero slide image.
        """

        if self.hero:
            for block in self.hero:
                if block.block_type == "slide":
                    hero_image = block.value.get("hero_image")
                    if hero_image:
                        return hero_image

        return None

    @property
    def card_description(self):
        """
        Returns a short description for homepage cards.
        Falls back to the Introduction description.
        """

        if self.introduction:
            for block in self.introduction:
                if block.block_type == "intro":
                    description = block.value.get("description")

                    if description:
                        return Truncator(
                            strip_tags(str(description))
                        ).chars(160)

        return ""
    # ==========================================================
    # Meta
    # ==========================================================

    class Meta:
        verbose_name = "Home Page"
        verbose_name_plural = "Home Pages"

class AboutPage(Page):
    """
    About Us Page
    """

    template = "home/about_page.html"

    parent_page_types = ["home.HomePage"]

    subpage_types = []

    # =====================================================
    # HERO SECTION
    # =====================================================

    hero_badge = models.CharField(
        max_length=100,
        blank=True,
        default="About Us"
    )

    hero_title = models.CharField(
        max_length=255,
        default="About Sky Tech AI"
    )

    hero_description = RichTextField(
        blank=True,
        features=[
            "bold",
            "italic",
            "link",
        ]
    )

    hero_background_image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+"
    )

    # =====================================================
    # BREADCRUMB
    # =====================================================

    breadcrumb_title = models.CharField(
        max_length=100,
        default="About"
    )

    # =====================================================
    # OUR STORY
    # =====================================================

    story_badge = models.CharField(
        max_length=100,
        blank=True,
        default="Intelligent Solutions"
    )

    story_label = models.CharField(
        max_length=100,
        default="Our Story"
    )

    story_title = models.CharField(
        max_length=255,
        default="15+ Years of Building Technology That Matters"
    )

    story_content = RichTextField(
        blank=True
    )

    story_location_title = models.CharField(
        max_length=100,
        default="Headquarters"
    )

    story_location = models.TextField(
        blank=True,
        default="Gandhinagar & Ahmedabad, Gujarat, India"
    )
    # =====================================================
    # MISSION & VISION
    # =====================================================

    purpose_label = models.CharField(
        max_length=100,
        default="Our Purpose",
        blank=True,
    )

    purpose_title = models.CharField(
        max_length=255,
        default="Mission & Vision",
    )

    purpose_description = RichTextField(
        blank=True,
        features=[
            "bold",
            "italic",
            "link",
        ],
    )

    # ------------------------
    # Mission Card
    # ------------------------

    mission_label = models.CharField(
        max_length=100,
        default="Mission Statement",
    )

    mission_content = RichTextField(
        blank=True,
    )

    # ------------------------
    # Vision Card
    # ------------------------

    vision_label = models.CharField(
        max_length=100,
        default="Vision Statement",
    )

    vision_content = RichTextField(
        blank=True,
    )

    # =====================================================
    # CORE VALUES SECTION
    # =====================================================

    core_values_label = models.CharField(
        max_length=100,
        default="What Drives Us",
    )

    core_values_title = models.CharField(
        max_length=255,
        default="Our Core Values",
    )

    core_values_description = RichTextField(
        blank=True,
    )

    # =====================================================
    # COMPANY TIMELINE
    # =====================================================

    timeline_label = models.CharField(
        max_length=100,
        default="Our Journey",
    )

    timeline_title = models.CharField(
        max_length=255,
        default="Company Milestones",
    )

    timeline_description = RichTextField(
        blank=True,
    )

    # =====================================================
    # WHY CHOOSE US
    # =====================================================

    why_choose_label = models.CharField(
        max_length=100,
        default="Why Choose Us",
    )

    why_choose_title = models.CharField(
        max_length=255,
        default="Why Businesses Choose Sky Tech AI",
    )

    why_choose_description = RichTextField(
        blank=True,
    )

    # =====================================================
    # LEADERSHIP TEAM
    # =====================================================

    team_label = models.CharField(
        max_length=100,
        default="Leadership Team",
    )

    team_title = models.CharField(
        max_length=255,
        default="Meet Our Leadership",
    )

    team_description = RichTextField(
        blank=True,
    )

    # =====================================================
    # CULTURE & CTA
    # =====================================================

    culture_label = models.CharField(
        max_length=100,
        default="Our Culture",
    )

    culture_title = models.CharField(
        max_length=255,
        default="People, Innovation & Excellence",
    )

    culture_description = RichTextField(
        blank=True,
    )

    cta_button_text = models.CharField(
        max_length=100,
        default="Join Our Team",
    )

    cta_button_url = models.CharField(
        max_length=255,
        blank=True,
        default="/careers/",
    )

    contact_email = models.EmailField(
        blank=True,
        default="careers@skytechai.com",
    )
    # =====================================================
    # WAGTAIL ADMIN PANELS
    # =====================================================

    content_panels = Page.content_panels + [

        # =====================================================
        # HERO
        # =====================================================

        MultiFieldPanel(
            [
                FieldPanel("hero_badge"),
                FieldPanel("hero_title"),
                FieldPanel("hero_description"),
                FieldPanel("hero_background_image"),
            ],
            heading="Hero Section",
        ),

        # =====================================================
        # BREADCRUMB
        # =====================================================

        MultiFieldPanel(
            [
                FieldPanel("breadcrumb_title"),
            ],
            heading="Breadcrumb",
        ),

        # =====================================================
        # STORY
        # =====================================================

        MultiFieldPanel(
            [
                FieldPanel("story_badge"),
                FieldPanel("story_label"),
                FieldPanel("story_title"),
                FieldPanel("story_content"),
                FieldPanel("story_location_title"),
                FieldPanel("story_location"),
            ],
            heading="Our Story",
        ),

        # =====================================================
        # STATISTICS
        # =====================================================

        MultiFieldPanel(
            [
                InlinePanel(
                    "statistics",
                    label="Statistics",
                ),
            ],
            heading="Statistics",
        ),

        # =====================================================
        # MISSION & VISION
        # =====================================================

        MultiFieldPanel(
            [
                FieldPanel("purpose_label"),
                FieldPanel("purpose_title"),
                FieldPanel("purpose_description"),

                FieldPanel("mission_label"),
                FieldPanel("mission_content"),

                FieldPanel("vision_label"),
                FieldPanel("vision_content"),
            ],
            heading="Mission & Vision",
        ),

        # =====================================================
        # CORE VALUES
        # =====================================================

        MultiFieldPanel(
            [
                FieldPanel("core_values_label"),
                FieldPanel("core_values_title"),
                FieldPanel("core_values_description"),

                InlinePanel(
                    "core_values",
                    label="Core Values",
                ),
            ],
            heading="Core Values",
        ),

        # =====================================================
        # COMPANY TIMELINE
        # =====================================================

        MultiFieldPanel(
            [
                FieldPanel("timeline_label"),
                FieldPanel("timeline_title"),
                FieldPanel("timeline_description"),

                InlinePanel(
                    "timeline_items",
                    label="Timeline Items",
                ),
            ],
            heading="Company Timeline",
        ),

        # =====================================================
        # WHY CHOOSE US
        # =====================================================

        MultiFieldPanel(
            [
                FieldPanel("why_choose_label"),
                FieldPanel("why_choose_title"),
                FieldPanel("why_choose_description"),

                InlinePanel(
                    "why_choose_items",
                    label="Why Choose Cards",
                ),
            ],
            heading="Why Choose Us",
        ),

        # =====================================================
        # LEADERSHIP TEAM
        # =====================================================

        MultiFieldPanel(
            [
                FieldPanel("team_label"),
                FieldPanel("team_title"),
                FieldPanel("team_description"),

                InlinePanel(
                    "team_members",
                    label="Leadership Team",
                ),
            ],
            heading="Leadership Team",
        ),

        # =====================================================
        # CULTURE & CTA
        # =====================================================

        MultiFieldPanel(
            [
                FieldPanel("culture_label"),
                FieldPanel("culture_title"),
                FieldPanel("culture_description"),

                FieldPanel("cta_button_text"),
                FieldPanel("cta_button_url"),
                FieldPanel("contact_email"),

                InlinePanel(
                    "culture_features",
                    label="Culture Features",
                ),

                InlinePanel(
                    "certifications",
                    label="Certifications",
                ),
            ],
            heading="Culture & CTA",
        ),

        # =====================================================
        # SEO
        # =====================================================

        # MultiFieldPanel(
        #     [
        #         FieldPanel("seo_title"),
        #         FieldPanel("seo_description"),
        #         FieldPanel("seo_keywords"),
        #         FieldPanel("search_description"),
        #     ],
        #     heading="SEO Settings",
        # ),
    ]
# ============================================================
# ABOUT PAGE STATISTICS
# ============================================================

class AboutStatistic(Orderable):
    """
    Statistics shown in the About Page.

    Example:
    15+ Years Experience
    """

    page = ParentalKey(
        "home.AboutPage",
        related_name="statistics",
        on_delete=models.CASCADE,
    )

    number = models.CharField(
        max_length=30,
        help_text="Example: 15+, 100+, 50+"
    )

    title = models.CharField(
        max_length=150,
        help_text="Example: Years Experience"
    )

    display_order = models.PositiveIntegerField(
        default=0
    )

    panels = [
        FieldPanel("number"),
        FieldPanel("title"),
    ]

    class Meta(Orderable.Meta):
        ordering = ["display_order"]
        verbose_name = "Statistic"
        verbose_name_plural = "Statistics"

    def __str__(self):
        return f"{self.number} - {self.title}"

# ============================================================
# CORE VALUES
# ============================================================

class CoreValue(Orderable):
    """
    Core Values displayed on About Page.
    """

    page = ParentalKey(
        "home.AboutPage",
        related_name="core_values",
        on_delete=models.CASCADE,
    )

    icon = models.CharField(
        max_length=100,
        default="bi bi-stars",
        help_text="Bootstrap Icon class. Example: bi bi-stars"
    )

    title = models.CharField(
        max_length=150
    )

    description = models.TextField()

    display_order = models.PositiveIntegerField(
        default=0
    )

    panels = [
        FieldPanel("icon"),
        FieldPanel("title"),
        FieldPanel("description"),
    ]

    class Meta(Orderable.Meta):
        ordering = ["display_order"]
        verbose_name = "Core Value"
        verbose_name_plural = "Core Values"

    def __str__(self):
        return self.title

# ============================================================
# COMPANY TIMELINE
# ============================================================

class CompanyTimeline(Orderable):
    """
    Company Timeline / Milestones
    """

    page = ParentalKey(
        "home.AboutPage",
        related_name="timeline_items",
        on_delete=models.CASCADE,
    )

    year = models.CharField(
        max_length=10,
        help_text="Example: 2009"
    )

    title = models.CharField(
        max_length=255
    )

    description = models.TextField()

    display_order = models.PositiveIntegerField(
        default=0
    )

    panels = [
        FieldPanel("year"),
        FieldPanel("title"),
        FieldPanel("description"),
    ]

    class Meta(Orderable.Meta):
        ordering = ["display_order"]
        verbose_name = "Timeline Item"
        verbose_name_plural = "Timeline Items"

    def __str__(self):
        return f"{self.year} - {self.title}"

# ============================================================
# WHY CHOOSE US
# ============================================================

class WhyChooseItem(Orderable):
    """
    Why Choose Us cards
    """

    page = ParentalKey(
        "home.AboutPage",
        related_name="why_choose_items",
        on_delete=models.CASCADE,
    )

    icon = models.CharField(
        max_length=100,
        default="bi bi-check-circle",
        help_text="Bootstrap Icon class. Example: bi bi-lightning-charge"
    )

    title = models.CharField(
        max_length=200,
    )

    description = models.TextField()

    display_order = models.PositiveIntegerField(
        default=0,
    )

    panels = [
        FieldPanel("icon"),
        FieldPanel("title"),
        FieldPanel("description"),
    ]

    class Meta(Orderable.Meta):
        ordering = ["display_order"]
        verbose_name = "Why Choose Item"
        verbose_name_plural = "Why Choose Items"

    def __str__(self):
        return self.title

# ============================================================
# TEAM MEMBERS
# ============================================================

class TeamMember(Orderable):
    """
    Leadership Team Members
    """

    page = ParentalKey(
        "home.AboutPage",
        related_name="team_members",
        on_delete=models.CASCADE,
    )

    photo = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    name = models.CharField(
        max_length=200,
    )

    designation = models.CharField(
        max_length=200,
    )

    description = RichTextField(
        blank=True,
    )

    linkedin = models.URLField(
        blank=True,
    )

    email = models.EmailField(
        blank=True,
    )

    display_order = models.PositiveIntegerField(
        default=0,
    )

    panels = [
        FieldPanel("photo"),
        FieldPanel("name"),
        FieldPanel("designation"),
        FieldPanel("description"),
        FieldPanel("linkedin"),
        FieldPanel("email"),
    ]

    class Meta(Orderable.Meta):
        ordering = ["display_order"]
        verbose_name = "Team Member"
        verbose_name_plural = "Team Members"

    def __str__(self):
        return self.name

# ============================================================
# CULTURE FEATURES
# ============================================================

class CultureFeature(Orderable):

    page = ParentalKey(
        "home.AboutPage",
        related_name="culture_features",
        on_delete=models.CASCADE,
    )

    icon = models.CharField(
        max_length=100,
        default="bi bi-check-circle-fill",
        help_text="Bootstrap Icon class",
    )

    title = models.CharField(
        max_length=200,
    )

    display_order = models.PositiveIntegerField(
        default=0,
    )

    panels = [
        FieldPanel("icon"),
        FieldPanel("title"),
    ]

    class Meta(Orderable.Meta):
        ordering = ["display_order"]
        verbose_name = "Culture Feature"
        verbose_name_plural = "Culture Features"

    def __str__(self):
        return self.title

# ============================================================
# CERTIFICATIONS
# ============================================================

class Certification(Orderable):

    page = ParentalKey(
        "home.AboutPage",
        related_name="certifications",
        on_delete=models.CASCADE,
    )

    name = models.CharField(
        max_length=200,
    )

    icon = models.CharField(
        max_length=100,
        blank=True,
        default="bi bi-patch-check-fill",
        help_text="Bootstrap Icon class (optional)",
    )

    display_order = models.PositiveIntegerField(
        default=0,
    )

    panels = [
        FieldPanel("name"),
        FieldPanel("icon"),
    ]

    class Meta(Orderable.Meta):
        ordering = ["display_order"]
        verbose_name = "Certification"
        verbose_name_plural = "Certifications"

    def __str__(self):
        return self.name

class ServicesIndexPage(Page):
    """
    Parent page for all Service Pages.
    Automatically lists all live child ServicePage pages.
    """

    template = "home/services_index_page.html"

    parent_page_types = [
        "home.HomePage",
    ]

    subpage_types = [
        "home.ServicePage",
    ]

    ####################################################
    # Hero Section
    ####################################################

    hero = StreamField(
        [
            ("hero", ServicesHeroBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Hero Statistics
    ####################################################

    statistics = StreamField(
        [
            ("statistic", StatisticBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Introduction
    ####################################################

    intro_label = models.CharField(
        max_length=100,
        default="What We Do",
        help_text="Small label displayed above the introduction heading.",
    )

    intro_heading = models.CharField(
        max_length=255,
        default="Comprehensive Digital Solutions",
        help_text="Main introduction heading.",
    )

    intro_description = RichTextField(
        blank=True,
        help_text="Introduction description displayed below the heading.",
    )

    ####################################################
    # Categories
    ####################################################

    categories = StreamField(
        [
            ("category", CategoryBlock()),
        ],
        use_json_field=True,
        blank=True,
        help_text="Service categories displayed as filter buttons.",
    )

    ####################################################
    # Engagement Section
    ####################################################

    engagement_label = models.CharField(
        max_length=100,
        default="How We Engage",
        help_text="Small label displayed above the engagement heading.",
    )

    engagement_heading = models.CharField(
        max_length=255,
        default="Flexible Engagement Models",
        help_text="Main engagement section heading.",
    )

    engagement_description = RichTextField(
        blank=True,
        help_text="Short description shown below the engagement heading.",
    )

    engagement_models = StreamField(
        [
            ("model", EngagementModelBlock()),
        ],
        use_json_field=True,
        blank=True,
        help_text="Add one or more engagement models.",
    )

    ####################################################
    # Closing CTA
    ####################################################

    cta_section = StreamField(
        [
            ("cta", CTASectionBlock()),
        ],
        use_json_field=True,
        blank=True,
        help_text="Closing Call To Action section.",
    )
    ####################################################
    # Wagtail Admin Panels
    ####################################################

    content_panels = Page.content_panels + [

        ####################################################
        # Hero
        ####################################################

        MultiFieldPanel(
            [
                FieldPanel("hero"),
            ],
            heading="Hero Section",
        ),

        ####################################################
        # Hero Statistics
        ####################################################

        MultiFieldPanel(
            [
                FieldPanel("statistics"),
            ],
            heading="Hero Statistics",
        ),

        ####################################################
        # Introduction
        ####################################################

        MultiFieldPanel(
            [
                FieldPanel("intro_label"),
                FieldPanel("intro_heading"),
                FieldPanel("intro_description"),
            ],
            heading="Introduction",
        ),

        ####################################################
        # Categories
        ####################################################

        # MultiFieldPanel(
        #     [
        #         FieldPanel("categories"),
        #     ],
        #     heading="Service Categories",
        # ),

        ####################################################
        # Engagement Models
        ####################################################

        MultiFieldPanel(
            [
                FieldPanel("engagement_label"),
                FieldPanel("engagement_heading"),
                FieldPanel("engagement_description"),
                FieldPanel("engagement_models"),
            ],
            heading="Engagement Models",
        ),

        ####################################################
        # Closing CTA
        ####################################################

        MultiFieldPanel(
            [
                FieldPanel("cta_section"),
            ],
            heading="Call To Action",
        ),

    ]
    ####################################################
    # Promote Panels
    ####################################################

    promote_panels = Page.promote_panels

    ####################################################
    # Settings Panels
    ####################################################

    settings_panels = Page.settings_panels

    ####################################################
    # Search Configuration
    ####################################################

    search_fields = Page.search_fields + [

        ####################################################
        # Introduction
        ####################################################

        index.SearchField(
            "intro_heading",
            boost=5,
            partial_match=True,
        ),

        index.SearchField(
            "intro_description",
        ),

        ####################################################
        # Engagement
        ####################################################

        index.SearchField(
            "engagement_heading",
            boost=3,
            partial_match=True,
        ),

        index.SearchField(
            "engagement_description",
        ),

        ####################################################
        # Autocomplete
        ####################################################

        index.AutocompleteField(
            "title",
        ),

        ####################################################
        # Filter Keywords
        ####################################################

        index.FilterField(
            "title",
        ),

    ]

    ####################################################
    # Helper Properties
    ####################################################

    @property
    def service_count(self):
        """
        Returns the total number of live child ServicePage pages.
        """

        return (
            self.get_children()
            .live()
            .public()
            .type(ServicePage)
            .count()
        )

    @property
    def category_count(self):
        """
        Returns the total number of configured service categories.
        """

        return len(self.categories or [])

    @property
    def engagement_model_count(self):
        """
        Returns the total number of engagement models.
        """

        return len(self.engagement_models or [])

    @property
    def services(self):
        """
        Returns all live child ServicePage instances.
        """

        return (
            self.get_children()
            .live()
            .public()
            .type(ServicePage)
            .specific()
            .order_by("path")
        )

    @property
    def categories_list(self):
        """
        Returns all configured category blocks.
        Useful in templates and APIs.
        """

        return list(self.categories or [])

    @property
    def has_services(self):
        """
        True if at least one ServicePage exists.
        """

        return self.service_count > 0

    @property
    def has_categories(self):
        """
        True if categories have been configured.
        """

        return self.category_count > 0

    @property
    def has_engagement_models(self):
        """
        True if engagement models have been configured.
        """

        return self.engagement_model_count > 0

    ####################################################
    # Page Context
    ####################################################

    def get_context(self, request):

        context = super().get_context(request)

        ####################################################
        # Request Parameters
        ####################################################

        selected_category = request.GET.get(
            "category",
            ""
        ).strip()

        search_query = request.GET.get(
            "q",
            ""
        ).strip()

        ####################################################
        # Get All Live Service Pages
        ####################################################

        services = (
            self.get_children()
            .live()
            .public()
            .type(ServicePage)
            .specific()
            .order_by("path")
        )

        ####################################################
        # Category Filter
        ####################################################

        if selected_category:

            filtered_services = []

            for service in services:

                if (
                    hasattr(service, "service_category")
                    and service.service_category
                    and service.service_category.slug == selected_category
                ):
                    filtered_services.append(service)

            services = filtered_services

        ####################################################
        # Categories
        ####################################################

        categories = ServiceCategory.objects.all().order_by(
            "sort_order",
            "title",
        )

        ####################################################
        # Context
        ####################################################

        context["services"] = services

        context["categories"] = categories

        context["selected_category"] = selected_category

        context["search_query"] = search_query

        context["service_count"] = len(services)

        context["category_count"] = categories.count()

        context["engagement_count"] = self.engagement_model_count

        context["has_services"] = len(services) > 0

        context["engagement_models"] = self.engagement_models

        return context

        ####################################################
        # Search Filter
        ####################################################

        if search_query:

            filtered_services = []

            for service in services:

                matched = False

                ####################################################
                # Page Title
                ####################################################

                if search_query.lower() in service.title.lower():
                    matched = True

                ####################################################
                # Services Heading
                ####################################################

                elif hasattr(service, "services_heading"):

                    if (
                        service.services_heading
                        and search_query.lower()
                        in service.services_heading.lower()
                    ):
                        matched = True

                ####################################################
                # Technologies Heading
                ####################################################

                elif hasattr(service, "technologies_heading"):

                    if (
                        service.technologies_heading
                        and search_query.lower()
                        in service.technologies_heading.lower()
                    ):
                        matched = True

                ####################################################
                # Benefits Heading
                ####################################################

                elif hasattr(service, "benefits_heading"):

                    if (
                        service.benefits_heading
                        and search_query.lower()
                        in service.benefits_heading.lower()
                    ):
                        matched = True

                ####################################################
                # Industries Heading
                ####################################################

                elif hasattr(service, "industries_heading"):

                    if (
                        service.industries_heading
                        and search_query.lower()
                        in service.industries_heading.lower()
                    ):
                        matched = True

                if matched:
                    filtered_services.append(service)

            services = filtered_services

        ####################################################
        # Context
        ####################################################

        context["services"] = services

        context["selected_category"] = selected_category

        context["search_query"] = search_query

        context["service_count"] = len(services)

        context["category_count"] = self.category_count

        context["engagement_count"] = self.engagement_model_count

        context["has_services"] = len(services) > 0

        context["categories"] = self.categories

        context["engagement_models"] = self.engagement_models

        return context

    ####################################################
    # Meta
    ####################################################

    class Meta:
        verbose_name = "Services Index Page"
        verbose_name_plural = "Services Index Pages"

class ServicePage(Page):
    template = "home/service_page.html"

    parent_page_types = ["home.ServicesIndexPage"]

    subpage_types = []

    ####################################################
    # Category
    ####################################################

    service_category = models.ForeignKey(
        "home.ServiceCategory",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="services",
    )

    ####################################################
    # Homepage Card
    ####################################################

    service_card_image = models.ForeignKey(
        get_image_model_string(),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
        help_text="Optional homepage card image. If empty, Hero image will be used.",
    )

    ####################################################
    # Hero
    ####################################################

    hero = StreamField(
        [
            ("hero", HeroSectionBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Statistics
    ####################################################

    statistics = StreamField(
        [
            ("stat", StatisticBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Introduction
    ####################################################

    introduction = StreamField(
        [
            ("intro", IntroSectionBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Consultation Form
    ####################################################

    consultation_form = StreamField(
        [
            ("consultation", ConsultationFormBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Services
    ####################################################

    services_heading = models.CharField(
        max_length=255,
        default="Our Services",
    )

    services_description = RichTextField(
        blank=True,
    )

    services = StreamField(
        [
            ("service", ServiceCardBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Technologies
    ####################################################

    technologies_heading = models.CharField(
        max_length=255,
        default="Technologies",
    )

    technologies_description = RichTextField(
        blank=True,
    )

    technologies = StreamField(
        [
            ("technology", TechnologyBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Benefits
    ####################################################

    benefits_heading = models.CharField(
        max_length=255,
        default="Benefits",
    )

    benefits_description = RichTextField(
        blank=True,
    )

    benefits = StreamField(
        [
            ("benefit", BenefitBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Industries
    ####################################################

    industries_heading = models.CharField(
        max_length=255,
        default="Industries",
    )

    industries_description = RichTextField(
        blank=True,
    )

    industries = StreamField(
        [
            ("industry", IndustryBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Why Choose Us
    ####################################################

    why_choose_heading = models.CharField(
        max_length=255,
        default="Why Choose Sky Tech AI",
    )
    why_choose_description = RichTextField(
        blank=True,
    )

    why_choose_items = StreamField(
        [
            ("item", WhyChooseBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # CTA Section
    ####################################################

    cta_section = StreamField(
        [
            ("cta", CTASectionBlock()),
        ],
        use_json_field=True,
        blank=True,
    )

    ####################################################
    # Contact Section
    ####################################################

    contact_section = StreamField(
        [
            ("contact", ContactSectionBlock()),
        ],
        use_json_field=True,
        blank=True,
    )
    ####################################################
    # Wagtail Admin Panels
    ####################################################

    content_panels = Page.content_panels + [

        MultiFieldPanel(
            [
                FieldPanel("service_category"),
                FieldPanel("service_card_image"),
            ],
            heading="Service Information",
        ),

        MultiFieldPanel(
            [
                FieldPanel("hero"),
            ],
            heading="Hero Section",
        ),

        MultiFieldPanel(
            [
                FieldPanel("statistics"),
            ],
            heading="Statistics",
        ),

        MultiFieldPanel(
            [
                FieldPanel("introduction"),
            ],
            heading="Introduction",
        ),

        MultiFieldPanel(
            [
                FieldPanel("consultation_form"),
            ],
            heading="Consultation Form",
        ),

        MultiFieldPanel(
            [
                FieldPanel("services_heading"),
                FieldPanel("services_description"),
                FieldPanel("services"),
            ],
            heading="Services",
        ),

        MultiFieldPanel(
            [
                FieldPanel("technologies_heading"),
                FieldPanel("technologies_description"),
                FieldPanel("technologies"),
            ],
            heading="Technologies",
        ),

        MultiFieldPanel(
            [
                FieldPanel("benefits_heading"),
                FieldPanel("benefits_description"),
                FieldPanel("benefits"),
            ],
            heading="Benefits",
        ),

        MultiFieldPanel(
            [
                FieldPanel("industries_heading"),
                FieldPanel("industries_description"),
                FieldPanel("industries"),
            ],
            heading="Industries",
        ),

        MultiFieldPanel(
            [
                FieldPanel("why_choose_heading"),
                FieldPanel("why_choose_description"),
                FieldPanel("why_choose_items"),
            ],
            heading="Why Choose Us",
        ),

        MultiFieldPanel(
            [
                FieldPanel("cta_section"),
            ],
            heading="Call To Action",
        ),

        MultiFieldPanel(
            [
                FieldPanel("contact_section"),
            ],
            heading="Contact Section",
        ),
    ]
    promote_panels = Page.promote_panels

    settings_panels = Page.settings_panels

    ####################################################
    # Search
    ####################################################

    search_fields = Page.search_fields + [
        index.SearchField("title", boost=5),
        index.AutocompleteField("title"),
        index.SearchField("services_heading"),
        index.SearchField("technologies_heading"),
        index.SearchField("benefits_heading"),
        index.SearchField("industries_heading"),
        index.SearchField("why_choose_heading"),
    ]

    ####################################################
    # Helper Properties
    ####################################################

    @property
    def service_count(self):
        return len(self.services or [])

    @property
    def technology_count(self):
        return len(self.technologies or [])

    @property
    def benefit_count(self):
        return len(self.benefits or [])

    @property
    def industry_count(self):
        return len(self.industries or [])

    @property
    def why_choose_count(self):
        return len(self.why_choose_items or [])

    @property
    def card_image(self):
        """
        Returns the homepage card image.

        Priority:
        1. Dedicated service_card_image
        2. Hero image
        """

        if self.service_card_image:
            return self.service_card_image

        if self.hero:
            for block in self.hero:
                if block.block_type == "hero":
                    hero_image = block.value.get("hero_image")
                    if hero_image:
                        return hero_image

        return None

    @property
    def card_description(self):
        """
        Returns a short description for homepage/service cards.
        Falls back to the Introduction description.
        """

        if self.introduction:
            for block in self.introduction:
                if block.block_type == "intro":
                    description = block.value.get("description")

                    if description:
                        return Truncator(
                            strip_tags(str(description))
                        ).chars(160)

        return ""

    ####################################################
    # Meta
    ####################################################

    class Meta:
        verbose_name = "Service Page"
        verbose_name_plural = "Service Pages"

class BlogIndexPage(Page):
    template = "home/blog_index_page.html"

    parent_page_types = ["home.HomePage"]
    subpage_types = ["home.BlogPage"]

    hero_title = models.CharField(
        max_length=255,
        default="Insightful Blogs",
    )

    hero_description = RichTextField(
        blank=True,
        default="Explore our collection of articles on AI, software development, cloud, and digital transformation.",
    )

    def get_context(self, request):
        context = super().get_context(request)

        posts = (
            BlogPage.objects.live()
            .public()
            .descendant_of(self)
        )

        print("=" * 80)
        print("TOTAL BLOGS :", posts.count())

        search = request.GET.get("q", "").strip()
        print("SEARCH :", search)

        if search:
            posts = posts.filter(title__icontains=search)

        print("AFTER SEARCH :", posts.count())

        for post in posts:
            print("MATCH:", post.title)
            print("AFTER SEARCH :", posts.count())

        selected_category = request.GET.get("category_fk", "").strip()

        if selected_category:
            posts = posts.filter(category_fk__slug=selected_category)
            print("AFTER CATEGORY :", posts.count())

        posts = posts.order_by("-publish_date", "-first_published_at")

        featured_post = posts.first()

        if featured_post:
            posts = posts.exclude(pk=featured_post.pk)

        paginator = Paginator(posts, 9)
        page_number = request.GET.get("page")

        context["featured_post"] = featured_post
        context["posts"] = paginator.get_page(page_number)
        context["categories"] = BlogCategory.objects.all()
        context["search"] = search
        context["selected_category"] = selected_category

        return context


class BlogPage(Page):
    template = "home/blog_page.html"

    parent_page_types = ["home.BlogIndexPage"]
    subpage_types = []

    # =====================================================
    # Hero Section
    # =====================================================

    hero_badge = models.CharField(
        max_length=150,
        blank=True,
        default="Technology",
    )

    hero_title = models.CharField(
        max_length=255,
        blank=True,
        default="",
    )

    # =====================================================
    # Breadcrumb
    # =====================================================

    breadcrumb_title = models.CharField(
        max_length=200,
        default="Blog",
    )

    # =====================================================
    # Blog Information
    # =====================================================

    featured_svg = models.ForeignKey(
        get_document_model(),
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    category_fk = models.ForeignKey(
        "home.BlogCategory",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="blogs",
    )

    publish_date = models.DateField(
        null=True,
        blank=True,
    )

    read_time = models.CharField(
        max_length=50,
        default="5 min read",
    )

    # =====================================================
    # Author
    # =====================================================

    author_name = models.CharField(
        max_length=200,
        blank=True,
        default="",
    )

    author_designation = models.CharField(
        max_length=200,
        blank=True,
        default="",
    )

    author_photo = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    author_bio = RichTextField(
        blank=True,
    )

    # =====================================================
    # Blog Content
    # =====================================================

    excerpt = RichTextField(
        blank=True,
    )

    body = RichTextField(
        blank=True,
    )

    # =====================================================
    # Call To Action
    # =====================================================

    cta_heading = models.CharField(
        max_length=200,
        default="Need AI Expertise?",
    )

    cta_description = RichTextField(
        blank=True,
    )

    cta_button_text = models.CharField(
        max_length=100,
        default="Get a Quote",
    )

    cta_button_url = models.CharField(
        max_length=255,
        blank=True,
    )

    # =====================================================
    # Wagtail Admin Panels
    # =====================================================

    content_panels = Page.content_panels + [

        MultiFieldPanel(
            [
                FieldPanel("hero_badge"),
                FieldPanel("hero_title"),
            ],
            heading="Hero Section",
        ),

        MultiFieldPanel(
            [
                FieldPanel("breadcrumb_title"),
            ],
            heading="Breadcrumb",
        ),

        MultiFieldPanel(
            [
                FieldPanel("category_fk"),
                FieldPanel("publish_date"),
                FieldPanel("read_time"),
            ],
            heading="Blog Information",
        ),

        MultiFieldPanel(
            [
                FieldPanel("featured_svg"),
                FieldPanel("excerpt"),
                FieldPanel("body"),
            ],
            heading="Blog Content",
        ),

        MultiFieldPanel(
            [
                FieldPanel("author_name"),
                FieldPanel("author_designation"),
                FieldPanel("author_photo"),
                FieldPanel("author_bio"),
            ],
            heading="Author Information",
        ),

        MultiFieldPanel(
            [
                FieldPanel("cta_heading"),
                FieldPanel("cta_description"),
                FieldPanel("cta_button_text"),
                FieldPanel("cta_button_url"),
            ],
            heading="Call To Action",
        ),
    ]

    @property
    def card_image(self):
        """
        Returns author photo as a fallback card image.
        Replace this with a dedicated featured image if you add one later.
        """
        return self.author_photo


    @property
    def card_description(self):
        """
        Short description for listing cards.
        """
        if self.excerpt:
            return Truncator(
                strip_tags(str(self.excerpt))
            ).chars(160)

        return ""

    def get_context(self, request):
        context = super().get_context(request)

        context["recent_posts"] = (
            BlogPage.objects.live()
            .public()
            .exclude(id=self.id)
            .order_by("-publish_date")[:5]
        )

        context["related_articles"] = (
            BlogPage.objects.live()
            .public()
            .exclude(id=self.id)
            .order_by("-publish_date")[:3]
        )

        return context

    class Meta:
        verbose_name = "Blog Page"
        verbose_name_plural = "Blog Pages"

    def __str__(self):
        return self.title

class ContactPage(Page):
    """
    Contact Us page with:
    - Hero section
    - Contact cards
    - Contact form
    - Office information
    - Process section
    - Bottom CTA
    - SEO
    """

    template = "home/contact_page.html"

    parent_page_types = [
        "home.HomePage",
    ]

    subpage_types = []

    # ======================================================
    # Hero Section
    # ======================================================

    hero_badge = models.CharField(
        max_length=150,
        default="CONTACT US",
        blank=True,
    )

    hero_title = models.CharField(
        max_length=250,
        default="Get in Touch",
    )

    hero_description = RichTextField(
        blank=True,
        features=[
            "bold",
            "italic",
            "link",
            "ul",
            "ol",
        ],
    )

    breadcrumb_title = models.CharField(
        max_length=100,
        default="Contact",
    )

    # ======================================================
    # Contact Form Section
    # ======================================================

    form_heading = models.CharField(
        max_length=200,
        default="Send a Message",
    )

    form_description = models.TextField(
        blank=True,
    )

    submit_button_text = models.CharField(
        max_length=100,
        default="Send Message",
    )

    success_message = models.CharField(
        max_length=255,
        default="Thank you! Your message has been sent successfully.",
    )

    # ======================================================
    # Quick Information Bar
    # ======================================================

    quick_bar_1_icon = models.CharField(
        max_length=50,
        default="bi-lightning-charge",
    )

    quick_bar_1_title = models.CharField(
        max_length=100,
        default="Fast Response",
    )

    quick_bar_1_description = models.CharField(
        max_length=255,
        default="Within 24 hours",
    )

    quick_bar_2_icon = models.CharField(
        max_length=50,
        default="bi-shield-lock",
    )

    quick_bar_2_title = models.CharField(
        max_length=100,
        default="NDA Available",
    )

    quick_bar_2_description = models.CharField(
        max_length=255,
        default="Available on request",
    )

    quick_bar_3_icon = models.CharField(
        max_length=50,
        default="bi-gift",
    )

    quick_bar_3_title = models.CharField(
        max_length=100,
        default="Free Consultation",
    )

    quick_bar_3_description = models.CharField(
        max_length=255,
        default="Initial consultation included",
    )

    # ======================================================
    # Contact Information Cards
    # ======================================================

    email_title = models.CharField(
        max_length=100,
        default="Email Us",
    )

    email_description = models.CharField(
        max_length=255,
        blank=True,
        default="For proposals and general inquiries",
    )

    email_address = models.EmailField(
        default="business@skytechai.co",
    )

    phone_title = models.CharField(
        max_length=100,
        default="Call Us",
    )

    phone_description = models.CharField(
        max_length=255,
        blank=True,
        default="Mon–Sat, 9:00 AM – 7:00 PM IST",
    )

    phone_number_1 = models.CharField(
        max_length=30,
        blank=True,
    )

    phone_number_2 = models.CharField(
        max_length=30,
        blank=True,
    )

    whatsapp_title = models.CharField(
        max_length=100,
        default="WhatsApp",
    )

    whatsapp_description = models.CharField(
        max_length=255,
        blank=True,
        default="Quick sales & support chat",
    )

    whatsapp_number = models.CharField(
        max_length=30,
        blank=True,
    )

    address_title = models.CharField(
        max_length=100,
        default="Visit Our Office",
    )

    address = RichTextField(
        blank=True,
        features=[
            "bold",
            "italic",
            "link",
            "ul",
            "ol",
        ],
    )

    # ======================================================
    # Office Information
    # ======================================================

    office_heading = models.CharField(
        max_length=200,
        default="Our Offices",
    )

    office_description = RichTextField(
        blank=True,
        features=[
            "bold",
            "italic",
            "link",
            "ul",
            "ol",
        ],
    )

    office_address = RichTextField(
        blank=True,
        features=[
            "bold",
            "italic",
            "link",
            "ul",
            "ol",
        ],
    )

    office_map_heading = models.CharField(
        max_length=200,
        default="Find Us on the Map",
    )

    office_map_description = RichTextField(
        blank=True,
        features=[
            "bold",
            "italic",
            "link",
            "ul",
            "ol",
        ],
    )

    # Optional Google Maps Embed URL
    office_map_embed_url = models.URLField(
        blank=True,
        help_text="Paste the Google Maps embed URL.",
    )

    # ======================================================
    # What Happens Next
    # ======================================================

    process_heading = models.CharField(
        max_length=200,
        default="What Happens Next?",
    )

    process_step_1 = models.CharField(
        max_length=255,
        default="We review your inquiry within one business day.",
    )

    process_step_2 = models.CharField(
        max_length=255,
        default="Our consultant contacts you for a discovery discussion.",
    )

    process_step_3 = models.CharField(
        max_length=255,
        default="We prepare a customized proposal and timeline.",
    )

    process_step_4 = models.CharField(
        max_length=255,
        default="Project kickoff with agile planning and onboarding.",
    )

    # ======================================================
    # Bottom Call To Action
    # ======================================================

    cta_title = models.CharField(
        max_length=200,
        default="Need Immediate Assistance?",
    )

    cta_description = RichTextField(
        blank=True,
        features=[
            "bold",
            "italic",
            "link",
            "ul",
            "ol",
        ],
    )

    cta_phone = models.CharField(
        max_length=30,
        blank=True,
    )

    cta_whatsapp = models.CharField(
        max_length=30,
        blank=True,
    )

    cta_button_text = models.CharField(
        max_length=100,
        default="Contact Us Today",
    )

    # ======================================================
    # Wagtail Admin Panels
    # ======================================================

    content_panels = Page.content_panels + [

        # -----------------------------------------
        # Hero Section
        # -----------------------------------------
        MultiFieldPanel(
            [
                FieldPanel("hero_badge"),
                FieldPanel("hero_title"),
                FieldPanel("hero_description"),
                FieldPanel("breadcrumb_title"),
            ],
            heading="Hero Section",
        ),

        # -----------------------------------------
        # Contact Form
        # -----------------------------------------
        MultiFieldPanel(
            [
                FieldPanel("form_heading"),
                FieldPanel("form_description"),
                FieldPanel("submit_button_text"),
                FieldPanel("success_message"),
            ],
            heading="Contact Form",
        ),

        # -----------------------------------------
        # Quick Information Bar
        # -----------------------------------------
        MultiFieldPanel(
            [
                FieldPanel("quick_bar_1_icon"),
                FieldPanel("quick_bar_1_title"),
                FieldPanel("quick_bar_1_description"),

                FieldPanel("quick_bar_2_icon"),
                FieldPanel("quick_bar_2_title"),
                FieldPanel("quick_bar_2_description"),

                FieldPanel("quick_bar_3_icon"),
                FieldPanel("quick_bar_3_title"),
                FieldPanel("quick_bar_3_description"),
            ],
            heading="Quick Information Bar",
        ),

        # -----------------------------------------
        # Contact Cards
        # -----------------------------------------
        MultiFieldPanel(
            [
                FieldPanel("email_title"),
                FieldPanel("email_description"),
                FieldPanel("email_address"),

                FieldPanel("phone_title"),
                FieldPanel("phone_description"),
                FieldPanel("phone_number_1"),
                FieldPanel("phone_number_2"),

                FieldPanel("whatsapp_title"),
                FieldPanel("whatsapp_description"),
                FieldPanel("whatsapp_number"),

                FieldPanel("address_title"),
                FieldPanel("address"),
            ],
            heading="Contact Information",
        ),

        # -----------------------------------------
        # Office Information
        # -----------------------------------------
        MultiFieldPanel(
            [
                FieldPanel("office_heading"),
                FieldPanel("office_description"),
                FieldPanel("office_address"),
                FieldPanel("office_map_heading"),
                FieldPanel("office_map_description"),
                FieldPanel("office_map_embed_url"),
            ],
            heading="Office Information",
        ),

        # -----------------------------------------
        # What Happens Next
        # -----------------------------------------
        MultiFieldPanel(
            [
                FieldPanel("process_heading"),
                FieldPanel("process_step_1"),
                FieldPanel("process_step_2"),
                FieldPanel("process_step_3"),
                FieldPanel("process_step_4"),
            ],
            heading="What Happens Next",
        ),

        # -----------------------------------------
        # Bottom CTA
        # -----------------------------------------
        MultiFieldPanel(
            [
                FieldPanel("cta_title"),
                FieldPanel("cta_description"),
                FieldPanel("cta_phone"),
                FieldPanel("cta_whatsapp"),
                FieldPanel("cta_button_text"),
            ],
            heading="Bottom Call To Action",
        ),

        # -----------------------------------------
        # SEO
        # -----------------------------------------
        # MultiFieldPanel(
        #     [
        #         FieldPanel("meta_title"),
        #         FieldPanel("meta_description"),
        #     ],
        #     heading="SEO",
        # ),
    ]

    # ======================================================
    # Default Wagtail Panels
    # ======================================================

    promote_panels = Page.promote_panels

    settings_panels = Page.settings_panels

    # ======================================================
    # Get Client IP Address
    # ======================================================

    def get_client_ip(self, request):
        """
        Return the client's IP address.
        """
        x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")

        if x_forwarded_for:
            return x_forwarded_for.split(",")[0].strip()

        return request.META.get("REMOTE_ADDR", "")

    # ======================================================
    # Handle Contact Form
    # ======================================================

    def serve(self, request):

        if request.method == "POST":

            form = ContactForm(request.POST)

            if form.is_valid():

                inquiry = ContactInquiry.objects.create(
                    full_name=form.cleaned_data["full_name"],
                    email=form.cleaned_data["email"],
                    phone=form.cleaned_data["phone"],
                    company=form.cleaned_data["company"],
                    help_type=form.cleaned_data["help_type"],
                    service=form.cleaned_data["service"],
                    project_details=form.cleaned_data["project_details"],
                    nda=form.cleaned_data["nda"],
                    ip_address=self.get_client_ip(request),
                    user_agent=request.META.get("HTTP_USER_AGENT", ""),
                )

                self.send_notification_email(inquiry)

                messages.success(
                    request,
                    self.success_message,
                )

                return redirect(request.path)

        else:

            form = ContactForm()

        context = self.get_context(request)
        context["form"] = form

        return TemplateResponse(
            request,
            self.get_template(request),
            context,
        )

    # ======================================================
    # Send Email Notification
    # ======================================================

    def send_notification_email(self, inquiry):
        """
        Send email notification to sales team.
        """

        recipient = getattr(
            settings,
            "CONTACT_EMAIL",
            "business@skytechai.co",
        )

        subject = f"New Contact Inquiry - {inquiry.full_name}"

        message = f"""
A new contact inquiry has been received.

----------------------------------------

Name:
{inquiry.full_name}

Email:
{inquiry.email}

Phone:
{inquiry.phone}

Company:
{inquiry.company}

Help Type:
{inquiry.help_type}

Service:
{inquiry.service}

Project Details:
{inquiry.project_details or "N/A"}

NDA Required:
{"Yes" if inquiry.nda else "No"}

----------------------------------------

IP Address:
{inquiry.ip_address}

Browser:
{inquiry.user_agent}
"""

        try:
            send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[recipient],
                fail_silently=False,
            )
        except Exception:
            # Don't stop the form submission if email fails.
            pass