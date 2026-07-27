import React from "react";
import "./RefundPolicy.css";
import Header from "../../Components/Header/Header";
import Footer from "../../Components/Footer/Footer";
// import "../css/GlobalStyles.css";

const RefundPolicy = () => {
  return (
    <>
      {/* Decorative Circles */}
      <Header/>
      <div className="decorative-circle circle-1"></div>
      <div className="decorative-circle circle-2"></div>
      <div className="decorative-circle circle-3"></div>

      {/* Policy Header */}
      <header className="policy-header">
        <div className="container">
          <h1>Refund Policy</h1>
          <p>Last Updated: 27/06/2025</p>
        </div>
      </header>

      {/* Policy Content */}
      <main className="policy-content">
        <div className="container">
          {/* Intro */}
          <section className="policy-section">
            <p>
              At Cinevestor, we are committed to maintaining transparency and
              accountability in all contributor engagements. As a creative
              collaboration platform, refunds are processed based on specific
              conditions outlined below:
            </p>
          </section>

          {/* Eligibility */}
          <section className="policy-section">
            <h2>Eligibility for Refund</h2>
            <p>You may be eligible for a refund under the following situations:</p>

            <table className="policy-table">
              <thead>
                <tr>
                  <th>Scenario</th>
                  <th>Refund Eligibility</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>No progress on the project within 140 days from contribution</td>
                  <td>
                    <span className="badge badge-eligible">Full refund</span>
                  </td>
                </tr>
                <tr>
                  <td>
                    Project is officially canceled by Cinevestor or the Filmmaker
                  </td>
                  <td>
                    <span className="badge badge-eligible">
                      Pro-rata refund (after deductions)
                    </span>
                  </td>
                </tr>
                <tr>
                  <td>Contributor voluntarily withdraws from the project</td>
                  <td>
                    <span className="badge badge-not-eligible">
                      No refund (funds are locked)
                    </span>
                  </td>
                </tr>
              </tbody>
            </table>
          </section>

          {/* Processing Guidelines */}
          <section className="policy-section">
            <h2>Refund Processing Guidelines</h2>
            <ul>
              <li>Refunds must be formally requested via email at support@cinevestor.in.</li>
              <li>Requests will be evaluated within 7 business days of submission.</li>
              <li>
                Approved refunds will be processed within 15 working days to the
                original payment method.
              </li>
              <li>
                Platform fees (1.5% + GST) and third-party charges (e.g., payment
                gateway fees) are non-refundable.
              </li>
              <li>
                Pro-rata refunds will deduct any fixed production, pre-production, or
                consulting costs already committed.
              </li>
            </ul>
          </section>

          {/* Non-Refundable */}
          <section className="policy-section">
            <h2>Non-Refundable Conditions</h2>
            <p>Refunds will not be issued under the following circumstances:</p>
            <ul>
              <li>
                Contributor requests withdrawal after funds have been committed to
                production activities.
              </li>
              <li>
                Delays due to Force Majeure (e.g., pandemic, regulatory restrictions,
                gateway failures).
              </li>
              <li>
                Refund requested after 180 days from contribution unless otherwise
                legally mandated.
              </li>
            </ul>
          </section>

          {/* Request Process */}
          <section className="policy-section">
            <h2>How to Request a Refund</h2>
            <ol>
              <li>
                Send an email to support@cinevestor.in with the following details:
                <ul>
                  <li>Your full name and registered email</li>
                  <li>Contribution reference ID</li>
                  <li>Project title</li>
                  <li>Reason for the refund request</li>
                </ul>
              </li>
              <li>Attach payment proof (transaction receipt or bank statement).</li>
            </ol>
          </section>

          {/* Dispute & Arbitration */}
          <section className="policy-section">
            <h2>Dispute & Arbitration</h2>
            <p>
              Any unresolved refund-related disputes shall follow the dispute
              resolution procedure outlined in our Terms of Service, including:
            </p>
            <ul>
              <li>30-day mediation</li>
              <li>Binding arbitration at Mumbai, Maharashtra</li>
            </ul>
          </section>

          {/* Important Note */}
          <section className="policy-section">
            <h2>Important Note</h2>
            <p>Cinevestor is responsible only for:</p>
            <ul>
              <li>Projects marked as "Cinevestor In-House Film"</li>
              <li>
                Third-party filmmaker projects only if they have opted for Cinevestor
                addon services (promotion, consulting, distribution, etc.)
              </li>
            </ul>
            <p>Always check the project listing status before contributing.</p>
          </section>

          {/* Contact */}
          <div className="text-center" style={{ marginTop: "3rem" }}>
            <a href="Contact" className="cta-button">
              Contact Support
            </a>
          </div>
        </div>
      </main>
      <Footer/>
    </>
  );
};

export default RefundPolicy;
