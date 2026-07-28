document.addEventListener("DOMContentLoaded", () => {
  const navbar = document.querySelector(".navbar");
  if (navbar) {
    const onScroll = () => navbar.classList.toggle("scrolled", window.scrollY > 20);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  const heroCarousel = document.getElementById("heroCarousel");
  if (heroCarousel) {
    heroCarousel.addEventListener("slide.bs.carousel", (e) => {
      const indicators = heroCarousel.querySelectorAll(".carousel-indicators button");
      indicators.forEach((btn, i) => {
        btn.setAttribute("aria-label", `Slide ${i + 1}${i === e.to ? " (current)" : ""}`);
      });
    });
  }

  const currentPath = window.location.pathname.replace(/\\/g, "/");
  document.querySelectorAll(".nav-link, .dropdown-item").forEach((link) => {
    const href = link.getAttribute("href");
    if (!href || href.startsWith("#")) return;
    try {
      const linkPath = new URL(href, window.location.origin).pathname;
      if (linkPath === currentPath || (currentPath.endsWith("/") && linkPath === currentPath.slice(0, -1))) {
        link.classList.add("active");
      }
    } catch {
      /* ignore invalid URLs */
    }
  });

  enhanceServiceDetailPages();
  initPageAnimations();
});

function initPageAnimations() {
  const animatedSelectors = [
    "main section",
    ".section-label",
    ".section-title",
    ".card-service",
    ".service-card",
    ".service-list-card",
    ".service-enhanced-card",
    ".service-enhanced-panel",
    ".service-highlight-chip",
    ".step-card",
    ".why-card",
    ".values-card",
    ".mission-card",
    ".team-card",
    ".testimonial-card",
    ".blog-card",
    ".blog-list-card",
    ".contact-info-card",
    ".contact-form-panel",
    ".contact-preview",
    ".blog-detail-content",
    ".blog-sidebar",
    ".cta-band",
    ".feature-tile",
    ".industry-card",
    ".choice-card",
    ".stat-item",
    ".footer-brand",
    ".footer-links",
    ".footer-contact",
    ".footer-social-link"
  ];

  const targets = Array.from(document.querySelectorAll(animatedSelectors.join(",")))
    .filter((element) => !element.closest(".navbar") && !element.closest(".carousel-indicators"));

  const uniqueTargets = [...new Set(targets)];
  uniqueTargets.forEach((element, index) => {
    element.classList.add("reveal-on-scroll");
    element.style.setProperty("--reveal-delay", `${Math.min(index % 4, 3) * 70}ms`);

    if (element.classList.contains("blog-sidebar") || element.classList.contains("contact-preview")) {
      element.classList.add("reveal-right");
    }

    if (element.classList.contains("blog-detail-content") || element.classList.contains("contact-form-panel")) {
      element.classList.add("reveal-left");
    }

    if (
      element.classList.contains("card-service") ||
      element.classList.contains("service-card") ||
      element.classList.contains("blog-card") ||
      element.classList.contains("service-list-card")
    ) {
      element.classList.add("reveal-scale");
    }
  });

  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches || !("IntersectionObserver" in window)) {
    uniqueTargets.forEach((element) => element.classList.add("is-visible"));
    return;
  }

  const revealObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("is-visible");
      observer.unobserve(entry.target);
    });
  }, {
    threshold: 0.12,
    rootMargin: "0px 0px -8% 0px"
  });

  uniqueTargets.forEach((element) => revealObserver.observe(element));
}

function enhanceServiceDetailPages() {
  const path = window.location.pathname.replace(/\\/g, "/");
  const serviceMatch = path.match(/\/services\/([^/]+)\.html$/);
  if (!serviceMatch || serviceMatch[1] === "index") return;

  const serviceKey = serviceMatch[1];
  const config = getServiceConfig(serviceKey);
  if (!config) return;

  const introSection = document.querySelector("main section.py-5, section.py-5");
  const processSection = Array.from(document.querySelectorAll("section"))
    .find((section) => /our process/i.test(section.textContent || ""));
  const ctaSection = Array.from(document.querySelectorAll("section"))
    .find((section) => /ready to discuss/i.test(section.textContent || ""));

  if (!introSection || !processSection || !ctaSection) return;

  document.body.classList.add("service-detail-enhanced");

  const snapshotSection = buildSnapshotSection(config);
  introSection.insertAdjacentHTML("afterend", snapshotSection);

  const expertiseSection = buildExpertiseSection(config);
  processSection.insertAdjacentHTML("afterend", expertiseSection);

  const faqSection = buildFaqSection(config);
  ctaSection.insertAdjacentHTML("beforebegin", faqSection);
}

function getServiceConfig(key) {
  const commonFaq = [
    {
      q: "How quickly can this service start?",
      a: "Most projects start within 1-2 weeks after discovery, scope sign-off, and team allocation."
    },
    {
      q: "Do you support post-launch maintenance?",
      a: "Yes. We provide ongoing support, enhancements, monitoring, and SLA-based maintenance options."
    },
    {
      q: "Can we hire a dedicated team instead of project mode?",
      a: "Absolutely. You can engage fixed-price, T&M, or a dedicated team model based on your goals."
    }
  ];

  const map = {
    ai: {
      metrics: ["95%+ model accuracy goals", "40% faster decision cycles", "24/7 intelligent automation"],
      useCases: ["AI copilots for operations", "Forecasting and anomaly detection", "NLP and document intelligence"],
      highlights: ["LLM integration", "RAG architecture", "MLOps and retraining", "Responsible AI guardrails"],
      faqs: commonFaq
    },
    liferay: {
      metrics: ["Enterprise-ready architecture", "Faster portal rollout", "Centralized digital experiences"],
      useCases: ["Employee intranets", "Partner portals", "Customer self-service hubs"],
      highlights: ["Liferay DXP expertise", "Portlet customization", "Upgrade and migration", "Integration layer design"],
      faqs: commonFaq
    },
    "web-dev": {
      metrics: ["Core Web Vitals focus", "Scalable codebase design", "Secure production pipelines"],
      useCases: ["SaaS web platforms", "Business workflow portals", "High-conversion websites"],
      highlights: ["Full-stack teams", "API-first architecture", "Performance engineering", "SEO-friendly builds"],
      faqs: commonFaq
    },
    portal: {
      metrics: ["Unified user experience", "Role-based access control", "Reduced operational friction"],
      useCases: ["B2B partner collaboration", "Vendor management portals", "Client service dashboards"],
      highlights: ["Portal UX strategy", "Secure authentication", "Workflow orchestration", "Data integration"],
      faqs: commonFaq
    },
    cms: {
      metrics: ["Faster content publishing", "Multi-channel consistency", "Governance-ready architecture"],
      useCases: ["Corporate websites", "Knowledge bases", "Campaign landing ecosystems"],
      highlights: ["Headless CMS", "Editorial workflows", "Localization support", "Content governance"],
      faqs: commonFaq
    },
    "front-end-dev": {
      metrics: ["Pixel-perfect delivery", "Accessibility compliance", "Reusable component systems"],
      useCases: ["Design system implementation", "Dashboard interfaces", "Public web experiences"],
      highlights: ["React/Angular/Vue expertise", "State management", "Performance optimization", "Design-dev alignment"],
      faqs: commonFaq
    },
    "app-dev": {
      metrics: ["Fast mobile MVP launch", "Cross-device consistency", "App store readiness"],
      useCases: ["Consumer mobile apps", "Enterprise mobility", "Field workforce apps"],
      highlights: ["Native + cross-platform", "Offline-first architecture", "Push and analytics", "Secure mobile APIs"],
      faqs: commonFaq
    },
    cloud: {
      metrics: ["Reliable cloud operations", "Reduced infrastructure cost", "Improved deployment speed"],
      useCases: ["Cloud migration", "DevOps modernization", "High availability platforms"],
      highlights: ["AWS/Azure/GCP", "IaC automation", "CI/CD and observability", "Security hardening"],
      faqs: commonFaq
    },
    saas: {
      metrics: ["Subscription-ready platform", "Scalable tenant architecture", "Faster product iteration"],
      useCases: ["B2B SaaS products", "Multi-tenant platforms", "Product analytics systems"],
      highlights: ["Billing integration", "Tenant isolation", "SaaS metrics instrumentation", "Product-led workflows"],
      faqs: commonFaq
    },
    uiux: {
      metrics: ["Higher conversion journeys", "Reduced usability friction", "Consistent product language"],
      useCases: ["Product redesign", "New feature UX", "Design system modernization"],
      highlights: ["UX research", "Information architecture", "Interactive prototyping", "Design handoff quality"],
      faqs: commonFaq
    },
    qa: {
      metrics: ["Fewer production defects", "Faster release confidence", "Improved product stability"],
      useCases: ["Regression automation", "Performance testing", "Release quality gates"],
      highlights: ["Manual + automation QA", "Test strategy planning", "CI-integrated testing", "Security/perf validation"],
      faqs: commonFaq
    }
  };

  return map[key] || null;
}

function buildSnapshotSection(config) {
  const metricCards = config.metrics.map((item) => `
    <div class="col-md-4">
      <div class="service-enhanced-card h-100">
        <div class="service-enhanced-icon"><i class="bi bi-graph-up-arrow"></i></div>
        <p class="mb-0 fw-semibold">${item}</p>
      </div>
    </div>
  `).join("");

  const useCases = config.useCases.map((item) => `<li>${item}</li>`).join("");

  return `
    <section class="py-5 service-enhanced-snapshot">
      <div class="container">
        <div class="row g-4 mb-4">
          ${metricCards}
        </div>
        <div class="service-enhanced-panel">
          <p class="section-label mb-2">Where It Adds Value</p>
          <h2 class="section-title h3 mb-3">Common Use Cases We Deliver</h2>
          <ul class="feature-list list-unstyled mb-0">
            ${useCases}
          </ul>
        </div>
      </div>
    </section>
  `;
}

function buildExpertiseSection(config) {
  const chips = config.highlights.map((item) => `<span class="service-highlight-chip">${item}</span>`).join("");
  return `
    <section class="py-5 bg-brand-lavender service-enhanced-expertise">
      <div class="container">
        <div class="row g-4 align-items-center">
          <div class="col-lg-7">
            <p class="section-label mb-2">Delivery Excellence</p>
            <h2 class="section-title h3 mb-3">Why Our Execution Stands Out</h2>
            <p class="text-secondary mb-0">Our cross-functional squads combine domain expertise, engineering rigor, and transparent communication to deliver outcomes, not just code.</p>
          </div>
          <div class="col-lg-5">
            <div class="service-highlight-wrap">
              ${chips}
            </div>
          </div>
        </div>
      </div>
    </section>
  `;
}

function buildFaqSection(config) {
  const idBase = "serviceFaq";
  const items = config.faqs.map((item, idx) => `
    <div class="accordion-item border-0 mb-2 rounded-3 overflow-hidden shadow-sm">
      <h3 class="accordion-header" id="${idBase}h${idx}">
        <button class="accordion-button ${idx === 0 ? "" : "collapsed"}" type="button" data-bs-toggle="collapse" data-bs-target="#${idBase}${idx}" aria-expanded="${idx === 0 ? "true" : "false"}">
          ${item.q}
        </button>
      </h3>
      <div id="${idBase}${idx}" class="accordion-collapse collapse ${idx === 0 ? "show" : ""}" data-bs-parent="#${idBase}">
        <div class="accordion-body text-secondary">${item.a}</div>
      </div>
    </div>
  `).join("");

  return `
    <section class="py-5 service-enhanced-faq">
      <div class="container">
        <div class="row g-5">
          <div class="col-lg-4">
            <p class="section-label mb-2">FAQ</p>
            <h2 class="section-title h3 mb-3">Questions We Often Get</h2>
            <p class="text-secondary mb-0">Need more details on timelines, engagement, or scope? Our team can walk you through everything in a free consultation.</p>
          </div>
          <div class="col-lg-8">
            <div class="accordion" id="${idBase}">
              ${items}
            </div>
          </div>
        </div>
      </div>
    </section>
  `;
}
// Contact Form Button Animation Only
document.querySelectorAll("form.contact-form").forEach((form) => {
    form.addEventListener("submit", (event) => {

        // Don't interfere with normal GET forms
        if (form.method.toLowerCase() === "get") {
            return;
        }

        const button = form.querySelector('button[type="submit"]');
        if (!button) return;

        const originalLabel = button.innerHTML;

        button.disabled = true;
        button.innerHTML =
            '<i class="bi bi-check2-circle me-2"></i>Sending...';

        setTimeout(() => {
            button.disabled = false;
            button.innerHTML = originalLabel;
        }, 1800);
    });
});
