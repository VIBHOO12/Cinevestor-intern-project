import React from "react";
import "./Disclaimer.css";
import Footer from "../../Components/Footer/Footer";
import Header from "../../Components/Header/Header";
// import "../css/GlobalStyles.css";

const Disclaimer = () => {
  return (
    <>
    <Header/>
      <section className="page-header">
        <div className="container">
          <h1>Disclaimer</h1>
          <p>Last Updated: 27/06/2025</p>
        </div>
      </section>

      <section className="disclaimer-content">
        <div className="container">
          {/* 1. Nature of Platform */}
          <div className="disclaimer-section">
            <h2>1. Nature of Platform</h2>
            <p>
              <strong>Cinevestor.in is a creative collaboration platform, not:</strong>
            </p>
            <ul>
              <li>A financial investment portal (SEBI/RBI exempt)</li>
              <li>A guaranteed profit-generating scheme</li>
              <li>A film production company (unless explicitly stated)</li>
            </ul>
          </div>

          {/* 2. No Guarantees */}
          <div className="disclaimer-section">
            <h2>2. No Guarantees</h2>
            <ul>
              <li>
                <strong>Profit Sharing:</strong> Up to 25% profit potential is{" "}
                <strong>not guaranteed</strong> and depends on project success
              </li>
              <li>
                <strong>Project Outcomes:</strong> Budgets, release dates, and revenue
                are estimates only
              </li>
              <li>
                <strong>Refunds:</strong> Strictly limited to conditions in the Contributor
                Agreement
              </li>
            </ul>
          </div>

          {/* 3. Third-Party Links */}
          <div className="disclaimer-section">
            <h2>3. Third-Party Links</h2>
            <p>
              <strong>We may link to:</strong>
            </p>
            <ul>
              <li>Filmmaker websites</li>
              <li>Payment gateways (Razorpay/Stripe)</li>
              <li>Social media pages</li>
            </ul>
            <div className="highlight-box">
              <p>Note: We don't control third-party content -- access at your own risk.</p>
            </div>
          </div>

          {/* 4. Intellectual Property */}
          <div className="disclaimer-section">
            <h2>4. Intellectual Property</h2>
            <ul>
              <li>
                All platform content (logos, UI) is owned by{" "}
                <strong>Vithal Visions Pvt Ltd</strong>
              </li>
              <li>Film/script rights remain with respective creators</li>
              <li>
                Unauthorized use will trigger legal action under{" "}
                <strong>Copyright Act, 1957</strong>
              </li>
            </ul>
          </div>

          {/* 5. Limitation of Liability */}
          <div className="disclaimer-section">
            <h2>5. Limitation of Liability</h2>
            <p>
              <strong>Cinevestor is not liable for:</strong>
            </p>
            <ul>
              <li>Project failures or financial losses</li>
              <li>Technical issues beyond 72-hour outages</li>
              <li>Misrepresentations by filmmakers (for listed projects)</li>
            </ul>
            <div className="highlight-box">
              <p>
                Maximum Liability Cap: ₹25,000 or contribution amount (whichever
                lower)
              </p>
            </div>
          </div>

          {/* 6. Jurisdiction */}
          <div className="disclaimer-section">
            <h2>6. Jurisdiction</h2>
            <p>
              <strong>
                Disputes subject to exclusive jurisdiction of Gondia Courts,
                Maharashtra.
              </strong>
            </p>
          </div>

          {/* 7. Updates */}
          <div className="disclaimer-section">
            <h2>7. Updates</h2>
            <p>
              <strong>
                We may revise this disclaimer -- check periodically for changes.
              </strong>
            </p>
          </div>

          {/* Final Box */}
          <div className="disclaimer-section">
            <div className="highlight-box">
              <p>
                <strong>
                  By using Cinevestor.in, you acknowledge this disclaimer. For queries,
                  contact{" "}
                  <a
                    href="mailto:legal@cinevestor.in"
                    style={{ color: "var(--accent-1)" }}
                  >
                    legal@cinevestor.in
                  </a>
                </strong>
              </p>
            </div>
            <p>
              Cinevestor is a creative collaboration platform, not an investment
              portal. Profit-sharing (up to 25%) is not guaranteed and depends on
              project success. Contributions are non-refundable except as per
              Agreement. We are not liable for third-party content or project
              outcomes. By using this platform, you agree to our{" "}
              <a href="#" style={{ color: "var(--accent-1)" }}>
                Terms
              </a>{" "}
              and{" "}
              <a href="#" style={{ color: "var(--accent-1)" }}>
                Privacy Policy
              </a>
              .
            </p>
          </div>
        </div>
      </section>
      <Footer/>
    </>
  );
};

export default Disclaimer;
