


import React from "react";
import "./Footer.css";
import FooterLogo from "../../assets/Footer/CinevestorLogo-removebg-preview.png";
import DPIIT_Logo from "../../assets/Footer/startup-india.png";
import { Link } from "react-router-dom";

const Footer = () => {
  return (
    <footer className="main-footer">
      <div className="container">
        <div className="footer-columns">
          {/* Column 1: About */}
          <div className="footer-column">
            {/* <img src={FooterLogo} alt="Cinevestor" className="logo-icon" /> */}
            {/* <Link to="/home">
  <img 
    src={FooterLogo} 
    alt="Cinevestor" 
    className="logo-icon"
    style={{ cursor: "pointer" }}
  />
</Link> */}
            <a href="home"><img src={FooterLogo} alt="Cinevestor" className="logo-icon" /></a>
            <p className="contact-us-info mt-2">
              Cinevestor redefines film financing through innovative sponsorship
              models that connect supporters with exceptional cinematic projects.
            </p>
            {/* <img src={DPIIT_Logo} alt="DPIIT Recognised Startup" className="dpiit-logo mt-3" /> */}
            {/* <a href="https://www.startupindia.gov.in/"><img src={DPIIT_Logo} alt="DPIIT Recognised Startup" className="dpiit-logo mt-3" /></a> */}
            {/* <Link to={"https://www.startupindia.gov.in/"}> <img src={DPIIT_Logo} alt="DPIIT Recognised Startup" className="dpiit-logo mt-3" /></Link> */}
            <a
              href="https://www.startupindia.gov.in/"
              target="_blank"
              rel="noopener noreferrer"
            >
              <img
                src={DPIIT_Logo}
                alt="DPIIT Recognised Startup"
                className="dpiit-logo mt-3"
              />
            </a>

            <p className="contact-us-info mt-2">
              Startup India DPIIT Recognized Startup <br />
              Registered Name: Vithal Visions Private Limited <br />
              CIN: U59114TN2023PTC159150 <br />
              DPIIT: DIPP188934 |
              GST: 27AAKCV6810E1Z9
              <br /> Udyam : UDYAM-MH-11-0038675
            </p>

            {/* Social Icons */}
            <div className="social-icons">
  <a
    href="https://www.instagram.com/cinevestor/"
    target="_blank"
    rel="noopener noreferrer"
    className="social-icon"
    aria-label="Instagram"
  >
    <i className="fab fa-instagram"></i>
  </a>

  <a
    href="https://www.linkedin.com/showcase/officialcinevestor/"
    target="_blank"
    rel="noopener noreferrer"
    className="social-icon"
    aria-label="LinkedIn"
  >
    <i className="fab fa-linkedin-in"></i>
  </a>

  <a
    href="https://www.facebook.com/cinevestor"
    target="_blank"
    rel="noopener noreferrer"
    className="social-icon"
    aria-label="Facebook"
  >
    <i className="fab fa-facebook-f"></i>
  </a>

  <a
    href="https://www.youtube.com/@Cinevestor"
    target="_blank"
    rel="noopener noreferrer"
    className="social-icon"
    aria-label="YouTube"
  >
    <i className="fab fa-youtube"></i>
  </a>
</div>

          </div>

          {/* Column 2: Quick Links */}
          <div className="footer-column">
            <h3>Quick Links</h3>
            <ul>
              <li><a href="/home">Home</a></li>
              <li><a href="/about">About Us</a></li>
              <li><a href="/contribution-option">Contribution Options</a></li>
              <li><a href="/explore">Current Projects</a></li>
              <li><a href="/updates">Updates</a></li>
              <li><a href="/contact">Contact</a></li>
            </ul>
            <a
              href="https://docs.google.com/forms/d/e/1FAIpQLSerpd300IHSi3bipmsmsKpA13k11eEplj-qQsyp8cS86DQWkw/viewform"
              target="_blank"
              rel="noopener noreferrer"
            >
              <button className="feedback">Feedback</button>
            </a>
          </div>

          {/* Column 3: Legal */}
          <div className="footer-column">
            <h3>Legal</h3>
            <ul>
              <li><a href="/term">Terms & Conditions</a></li>
              <li><a href="/privacy">Privacy Policy</a></li>
              <li><a href="/disclaimer">Risk Disclaimer</a></li>
              <li><a href="/refund-policy">Refund Policy</a></li>
              <li><a href="faq">FAQ</a></li>
            </ul>
          </div>

          {/* Column 4: Contact */}
          <div className="footer-column">
            <h3>Contact Us</h3>
            <p className="contact-us-info">
              Have questions about our contribution opportunities? Our team is here to help.
            </p>
            <p className="contact-us-info mt-1">
              <strong>Email:</strong>{" "}
              <a href="mailto:reach@cinevestor.in" style={{ color: "inherit" }}>
                reach@cinevestor.in
              </a>
            </p>
            <p className="contact-us-info disclaimer mt-2">
              Cinevestor is a creative collaboration platform, not an investment portal.
              Profit sharing (up to 25%) is not guaranteed and depends on project success.
              Contributions are non-refundable except as per Agreement.
              By using this platform, you agree to our{" "}
              <a href="/term">Terms</a> and <a href="/privacy">Privacy Policy</a>.
            </p>
          </div>
        </div>

        {/* Bottom Footer */}
        <div className="footer-bottom">
          <span>© {new Date().getFullYear()} Cinevestor. All Rights Reserved.</span>
          <div className="footer-bottom-links">
            <a href="/privacy">Privacy Policy</a>
            <a href="/term">Terms & Conditions</a>
            <a href="/disclaimer">Risk Disclaimer</a>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
