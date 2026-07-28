(function () {
  const base = document.body.getAttribute("data-base") || "";

  const footer = document.getElementById("site-footer");
  if (!footer) return;

  footer.className = "site-footer pt-5 pb-4";
  footer.innerHTML = `
    <div class="container">
      <div class="row g-4">
        <div class="col-lg-4 footer-brand">
          <a href="${base}index.html" class="text-decoration-none d-inline-block mb-3">
            <div class="brand-name"><img src="${base}assets/logo.png" alt="" class="logo-footer"></div>
          </a>
          <p class="small mb-3">Delivering cutting-edge AI/ML solutions and custom software excellence for businesses worldwide. A brand of Sky Tech AI.</p>
          <div class="tagline-divider mb-3"><span>Intelligent Solutions</span></div>
          <div class="footer-social d-flex gap-2">
            <a href="#" class="footer-social-link" aria-label="LinkedIn"><i class="bi bi-linkedin"></i></a>
            <a href="#" class="footer-social-link" aria-label="Twitter"><i class="bi bi-twitter-x"></i></a>
            <a href="#" class="footer-social-link" aria-label="Facebook"><i class="bi bi-facebook"></i></a>
            <a href="#" class="footer-social-link" aria-label="Instagram"><i class="bi bi-instagram"></i></a>
            <a href="https://wa.me/919999999999" class="footer-social-link" aria-label="WhatsApp" target="_blank" rel="noopener noreferrer"><i class="bi bi-whatsapp"></i></a>
          </div>
        </div>
        <div class="col-6 col-md-4 col-lg-2">
          <h6 class="text-white mb-3">Company</h6>
          <ul class="list-unstyled small footer-links">
            <li class="mb-2"><a href="${base}index.html">Home</a></li>
            <li class="mb-2"><a href="${base}about.html">About Us</a></li>
            <li class="mb-2"><a href="${base}blog/index.html">Blog</a></li>
            <li class="mb-2"><a href="${base}contact.html">Contact</a></li>
            <li class="mb-2"><a href="${base}services/index.html">Services</a></li>
          </ul>
        </div>
        <div class="col-6 col-md-4 col-lg-3">
          <h6 class="text-white mb-3">Services</h6>
          <ul class="list-unstyled small footer-links">
            <li class="mb-2"><a href="${base}services/ai.html">AI / ML Development</a></li>
            <li class="mb-2"><a href="${base}services/web-dev.html">Web Development</a></li>
            <li class="mb-2"><a href="${base}services/app-dev.html">Mobile App Development</a></li>
            <li class="mb-2"><a href="${base}services/liferay.html">Liferay Development</a></li>
            <li class="mb-2"><a href="${base}services/cloud.html">Cloud Services</a></li>
            <li class="mb-2"><a href="${base}services/uiux.html">UI/UX Design</a></li>
            <li class="mb-2"><a href="${base}services/index.html">View All Services</a></li>
          </ul>
        </div>
        <div class="col-md-4 col-lg-3">
          <h6 class="text-white mb-3">Contact Us</h6>
          <ul class="list-unstyled small footer-contact mb-0">
            <li class="mb-2"><i class="bi bi-envelope me-2"></i><a href="mailto:business@skytechai.co">business@skytechai.co</a></li>
            <li class="mb-2"><i class="bi bi-telephone me-2"></i><a href="tel:+919999999999">+91-9999999999</a></li>
            <li class="mb-2"><i class="bi bi-telephone me-2"></i><a href="tel:+919999999999">+91-9999999999</a></li>
            <li class="mb-2"><i class="bi bi-geo-alt me-2"></i>Gandhinagar, Gujarat, India</li>
            <li><i class="bi bi-geo-alt me-2"></i>Ahmedabad, Gujarat, India</li>
          </ul>
        </div>
      </div>
      <hr class="border-secondary my-4">
      <div class="d-flex flex-wrap justify-content-between align-items-center gap-3 small">
        <span>&copy; ${new Date().getFullYear()} Sky Tech AI. All rights reserved.</span>
        <div class="d-flex flex-wrap gap-3 footer-legal">
          <a href="#">Terms of Use</a>
          <a href="#">Privacy Policy</a>
          <a href="#">Security</a>
        </div>
      </div>
    </div>
  `;
})();
