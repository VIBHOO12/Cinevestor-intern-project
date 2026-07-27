
import React from "react";
import "./About.css";
import Header from "../../Components/Header/Header";
import Footer from "../../Components/Footer/Footer";

// Founder Images
import kamal from "../../assets/About/kamal.jpg";
import puja from "../../assets/About/puja2.jpg";

// Institutional Logos
import tie from "../../assets/About/tie.jpg";
import wadhwani from "../../assets/About/Wadhwani-Foundation-Logo.webp";
import ciif from "../../assets/About/ciif-logo.png";
import amity from "../../assets/About/amity.jpg";

const About = () => {
  return (
    <div className="about-page-container">
      {/* Header */}
      <Header />

      {/* Hero Section */}
      <section className="about-hero-section">
        <h1>About Cinevestor</h1>
        <p>
          Where cinematic dreams come to life through innovative sponsorship and
          community support
        </p>
      </section>

      {/* Welcome & Vision */}
      <section className="section text-section">
        <h2>Welcome to Cinevestor.in</h2>
        <p>
          At Cinevestor.in, we are more than just a crowdfunding platform; we
          are a community of film enthusiasts, creators, and contributors
          dedicated to bringing captivating stories to the big screen.
        </p>

        <h2>Our Vision</h2>
        <p>
          At the heart of Cinevestor's vision is a commitment to democratizing
          the filmmaking process. We believe that great stories can come from
          anywhere, and by providing a platform for creators to connect directly
          with their audience, we empower storytellers to transform their
          visions into reality.
        </p>
      </section>

      {/* Founders Section */}
      <section className="section founders-section">
        <h2>
          A Vision Born in a Small Town, Built for the Future of Indian Cinema
        </h2>
        <p>
          Cinevestor is the story of a dream that started in Tirora, a small
          town in Maharashtra — and grew into a movement to democratize
          filmmaking in India. Founded by <strong>Kamal Meshram</strong> and{" "}
          <strong>Puja Kamal Meshram</strong>, Cinevestor is India’s first
          contribution-based film funding platform where cinema lovers can
          support films, participate in their journey, and earn potential
          profits when the film succeeds.
        </p>

        <h2>Our Founders’ Story</h2>
        <div className="founders-container">
          <div className="founder-card">
            <div className="founder-img-wrapper">
              <img src={kamal} alt="Kamal Meshram" className="founder-photo" />
            </div>
            <h4>Kamal Meshram</h4>
            <p>
              A filmmaker, HR strategist, singer, and entrepreneur from Tirora —
              Kamal grew up surrounded by stories, folk culture, and the belief
              that creativity belongs to everyone, not just large studios. His
              journey through corporate HR, creative arts, and filmmaking
              revealed one truth —{" "}
              <strong>
                great stories exist everywhere, but funding rarely reaches the
                right creators.
              </strong>
            </p>
          </div>

          <div className="founder-card">
            <div className="founder-img-wrapper">
              <img src={puja} alt="Puja Kamal Meshram" className="founder-photo" />
            </div>
            <h4>Puja Kamal Meshram</h4>
            <p>
              A dynamic creative professional and strategic leader, Puja
              co-founded Cinevestor with a mission to create a transparent, fair
              and accessible space for storytellers. Together, they built a
              platform where filmmakers get a fair chance, contributors become
              part of the filmmaking experience, and stories find life without
              financial bottlenecks.
            </p>
          </div>
        </div>
      </section>

      {/* Journey */}
      <section className="section text-section">
        <h2>The Cinevestor Journey</h2>
        <p>
          From its inception, Cinevestor has been shaped by India’s growing
          entrepreneurship ecosystem and the unwavering support of institutions
          and mentors.
        </p>

        <h3>🌟 Key Milestones</h3>
        <ul>
          <li>
            <strong>2025 — Startup Mahakumbh Representation:</strong> Cinevestor
            proudly represented at Startup Mahakumbh 2025 — India’s largest
            platform for emerging startups.
          </li>
          <li>
            <strong>2025 — Delegate at WAVES Summit:</strong> The founders were
            invited as official delegates at WAVES Summit 2025 — a validation of
            Cinevestor’s vision to transform Indian filmmaking.
          </li>
        </ul>
      </section>

      {/* Institutional Associations */}
      <section className="core-values-section">
        <h2>Institutional Associations & Support</h2>
        <p>
          Cinevestor is supported, guided, and strengthened through associations
          with India’s top entrepreneurial and innovation organizations.
        </p>

        <div className="logo-grid">
          <div className="logo-card">
            <img src={tie} alt="TiE Nagpur" />
            <h4>TiE Nagpur</h4>
            <p>
              A strong ecosystem of entrepreneurs and mentors helping us shape
              our growth strategy.
            </p>
          </div>

          <div className="logo-card">
            <img src={wadhwani} alt="Wadhwani Foundation" />
            <h4>Wadhwani Foundation</h4>
            <p>
              Support in business excellence, scaling frameworks, and
              entrepreneurial mindset development.
            </p>
          </div>

          <div className="logo-card">
            <img src={ciif} alt="CIIF" />
            <h4>Chitkara Innovation Incubation Foundation</h4>
            <p>
              Guidance on technology development, startup structuring, and
              innovation-driven growth.
            </p>
          </div>

          <div className="logo-card">
            <img src={amity} alt="Amity Innovation Center" />
            <h4>Amity Innovation Incubation Center</h4>
            <p>
              Support for refining Cinevestor’s tech platform, market
              positioning, and partnerships.
            </p>
          </div>
        </div>
      </section>

      {/* Mentorship */}
      <section className="section text-section">
        <h2>Powered by Mentorship From Industry Experts</h2>
        <p>
          Across filmmaking, technology, finance, and business strategy —
          Cinevestor has been mentored by renowned experts ensuring a robust,
          ethical, and scalable business model.
        </p>
      </section>

      {/* Why Cinevestor Exists */}
      <section className="section text-section">
        <h2>Why Cinevestor Exists</h2>
        <ul>
          <li>Stories are universal — talent can come from anywhere.</li>
          <li>
            Cinema should be accessible — not only for big studios but for
            passionate creators and supporters.
          </li>
          <li>
            Contribution should be transparent — with clarity, updates, and
            potential profit participation.
          </li>
          <li>
            Filmmaking should be a community experience — not an isolated
            journey.
          </li>
        </ul>
      </section>

      {/* Core Values */}
      <section className="core-values-section">
        <h2>Our Core Values</h2>
        <div className="core-values-container">
          {[
            ["Innovation", "We push boundaries to create new models for film financing that benefit everyone."],
            ["Transparency", "Clear communication and honesty are at our core."],
            ["Community", "We believe in the power of people coming together."],
            ["Creativity", "We champion original storytelling and diverse voices."],
            ["Integrity", "We operate with the highest ethical standards."],
            ["Passion", "Our love for cinema drives everything we do."],
          ].map(([title, desc], idx) => (
            <div className="value-card" key={idx}>
              <h4>{title}</h4>
              <p>{desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="cta-section">
        <h2>Ready to Join Our Cinematic Journey?</h2>
        <p>
          Become part of an exciting film project while potentially earning
          attractive profits. Our team is ready to guide you through the
          contribution process.
        </p>
        <a href="explore" className="waitlist-btn">
          Start Contributing Now
        </a>
      </section>

      {/* Footer */}
      <Footer />
    </div>
  );
};

export default About;



// import React from "react";
// import "./About.css";
// import Header from "../../Components/Header/Header";
// import Footer from "../../Components/Footer/Footer";

// // Founder Images
// import kamal from "../../assets/About/kamal.jpg";
// import puja from "../../assets/About/puja.jpg";

// // Institutional Logos
// import tie from "../../assets/About/tie.jpg";
// import wadhwani from "../../assets/About/Wadhwani-Foundation-Logo.webp";
// import ciif from "../../assets/About/ciif-logo.png";
// import amity from "../../assets/About/amity.jpg";

// const About = () => {
//   return (
//     <div className="about-page-container">
//       {/* Header */}
//       <Header />

//       {/* Hero Section */}
//       <section className="about-hero-section">
//         <h1>About Cinevestor</h1>
//         <p>
//           Where cinematic dreams come to life through innovative sponsorship and
//           community support
//         </p>
//       </section>

//       {/* Welcome & Vision Section */}
//       <section className="section text-section">
//         <h2>Welcome to Cinevestor.in</h2>
//         <p>
//           At Cinevestor.in, we are more than just a crowdfunding platform; we
//           are a community of film enthusiasts, creators, and contributors
//           dedicated to bringing captivating stories to the big screen.
//         </p>

//         <h2>Our Vision</h2>
//         <p>
//           At the heart of Cinevestor's vision is a commitment to democratizing
//           the filmmaking process. We believe that great stories can come from
//           anywhere, and by providing a platform for creators to connect directly
//           with their audience, we aim to empower storytellers to transform their
//           visions into reality.
//         </p>
//       </section>

//       {/* Founders’ Story Section */}
//       <section className="section text-section">
//         <h2>
//           A Vision Born in a Small Town, Built for the Future of Indian Cinema
//         </h2>
//         <p>
//           Cinevestor is the story of a dream that started in Tirora, a small
//           town in Maharashtra — and grew into a movement to democratize
//           filmmaking in India. Founded by <strong>Kamal Meshram</strong> and{" "}
//           <strong>Puja Kamal Meshram</strong>, Cinevestor is India’s first
//           contribution-based film funding platform where cinema lovers can
//           support films, participate in their journey, and earn potential
//           profits when the film succeeds.
//         </p>

//         <h2>Our Founders’ Story</h2>
//         <div className="founders-container">
//           <div className="founder-card">
//             <img src={kamal} alt="Kamal Meshram" className="founder-photo" />
//             <h4>Kamal Meshram</h4>
//             <p>
//               A filmmaker, HR strategist, singer, and entrepreneur from Tirora —
//               Kamal grew up surrounded by stories, folk culture, and the belief
//               that creativity belongs to everyone, not just large studios. His
//               journey through corporate HR, creative arts, and filmmaking
//               revealed the biggest challenge in Indian cinema —{" "}
//               <strong>
//                 great stories exist everywhere, but funding rarely reaches the
//                 right creators.
//               </strong>
//             </p>
//           </div>

//           <div className="founder-card">
//             <img src={puja} alt="Puja Kamal Meshram" className="founder-photo" />
//             <h4>Puja Kamal Meshram</h4>
//             <p>
//               A dynamic creative professional and strategic leader, Puja
//               co-founded Cinevestor with a mission to create a transparent, fair
//               and accessible space for storytellers. Together, they built a
//               platform where talented filmmakers get a fair chance, contributors
//               become part of the filmmaking experience, and stories find life
//               without financial bottlenecks.
//             </p>
//           </div>
//         </div>
//       </section>

//       {/* Journey Section */}
//       <section className="section text-section">
//         <h2>The Cinevestor Journey</h2>
//         <p>
//           From its inception, Cinevestor has been shaped by India’s growing
//           entrepreneurship ecosystem and the unwavering support of institutions
//           and mentors.
//         </p>

//         <h3>🌟 Key Milestones</h3>
//         <ul>
//           <li>
//             <strong>2025 — Startup Mahakumbh Representation:</strong> Cinevestor
//             proudly represented at Startup Mahakumbh 2025, India’s largest
//             platform for emerging startups — a defining moment of visibility
//             among investors, policymakers, and innovators.
//           </li>
//           <li>
//             <strong>2025 — Delegate at WAVES Summit:</strong> The founders were
//             invited as official delegates at WAVES Summit 2025, a global
//             gathering of innovators and creators — validating Cinevestor’s
//             vision of transforming Indian filmmaking.
//           </li>
//         </ul>
//       </section>

//       {/* Institutional Associations Section */}
//       <section className="core-values-section">
//         <h2>Institutional Associations & Support</h2>
//         <p>
//           Cinevestor is supported, guided, and strengthened through associations
//           with some of India’s most prominent entrepreneurial and innovation
//           organizations.
//         </p>

//         <div className="logo-grid">
//           <div className="logo-card">
//             <img src={tie} alt="TiE Nagpur" />
//             <h4>TiE Nagpur</h4>
//             <p>
//               A strong ecosystem of entrepreneurs and mentors helping us shape
//               our growth strategy.
//             </p>
//           </div>

//           <div className="logo-card">
//             <img src={wadhwani} alt="Wadhwani Foundation" />
//             <h4>Wadhwani Foundation</h4>
//             <p>
//               Support in business excellence, scaling frameworks, and
//               entrepreneurial mindset development.
//             </p>
//           </div>

//           <div className="logo-card">
//             <img src={ciif} alt="CIIF" />
//             <h4>Chitkara Innovation Incubation Foundation</h4>
//             <p>
//               Guidance on technology development, startup structuring, and
//               innovation-driven growth.
//             </p>
//           </div>

//           <div className="logo-card">
//             <img src={amity} alt="Amity Innovation Center" />
//             <h4>Amity Innovation Incubation Center</h4>
//             <p>
//               Support for refining Cinevestor’s tech platform, market
//               positioning, and partnerships.
//             </p>
//           </div>
//         </div>
//       </section>

//       {/* Mentorship Section */}
//       <section className="section text-section">
//         <h2>Powered by Mentorship From Industry Experts</h2>
//         <p>
//           Across filmmaking, technology, finance, and business strategy —
//           Cinevestor has been mentored by renowned experts ensuring a robust,
//           ethical, and scalable business model.
//         </p>
//       </section>

//       {/* Why Cinevestor Exists Section */}
//       <section className="section text-section">
//         <h2>Why Cinevestor Exists</h2>
//         <ul>
//           <li>Stories are universal — talent can come from anywhere.</li>
//           <li>
//             Cinema should be accessible — not only for big studios but for
//             passionate creators and supporters.
//           </li>
//           <li>
//             Contribution should be transparent — with clarity, updates, and
//             potential profit participation.
//           </li>
//           <li>
//             Filmmaking should be a community experience — not an isolated
//             journey.
//           </li>
//         </ul>
//       </section>

//       {/* Core Values Section */}
//       <section className="core-values-section">
//         <h2>Our Core Values</h2>
//         <div className="core-values-container">
//           <div className="value-card">
//             <h4>Innovation</h4>
//             <p>
//               We constantly push boundaries to create new models for film
//               financing that benefit both creators and supporters.
//             </p>
//           </div>
//           <div className="value-card">
//             <h4>Transparency</h4>
//             <p>
//               Clear communication and honest dealings form the foundation of all
//               our relationships.
//             </p>
//           </div>
//           <div className="value-card">
//             <h4>Community</h4>
//             <p>
//               We believe in the power of bringing people together to create
//               something greater than the sum of its parts.
//             </p>
//           </div>
//           <div className="value-card">
//             <h4>Creativity</h4>
//             <p>We champion original storytelling and diverse voices in cinema.</p>
//           </div>
//           <div className="value-card">
//             <h4>Integrity</h4>
//             <p>We operate with the highest ethical standards in all we do.</p>
//           </div>
//           <div className="value-card">
//             <h4>Passion</h4>
//             <p>Our love for cinema drives everything we do.</p>
//           </div>
//         </div>
//       </section>

//       {/* CTA Section */}
//       <section className="cta-section">
//         <h2>Ready to Join Our Cinematic Journey?</h2>
//         <p>
//           Become part of an exciting film project while potentially earning
//           attractive profits. Our team is ready to guide you through the
//           contribution process and answer any questions.
//         </p>
//         <a href="#" className="waitlist-btn">
//           Start Contributing Now
//         </a>
//       </section>

//       {/* Footer */}
//       <Footer />
//     </div>
//   );
// };

// export default About;



// import React from 'react';
// import './About.css';
// import Header from '../../Components/Header/Header';
// import Footer from '../../Components/Footer/Footer';
// // import Kamal from "../../assets/About/kamal.jpg";
// import kamal from "../../assets/About/kamal.jpg";
// import puja from "../../assets/About/puja.jpg";
// import tie from "../../assets/About/tie.jpg";
// import wadhwani from "../../assets/About/Wadhwani-Foundation-Logo.webp";
// import ciif from "../../assets/About/ciif-logo.png";
// import amity from "../../assets/About/amity.jpg";
// // =======================
// // About Us Page Component
// // =======================
// const About = () => {
//     return (
//         <div className="about-page-container">
//             {/* Header */}
//             <Header />

//             {/* Hero Section */}
//             <section className="about-hero-section">
//                 <h1>About Cinevestor</h1>
//                 <p>Where cinematic dreams come to life through innovative sponsorship and community support</p>
//             </section>

//             {/* Welcome & Vision Section */}
//             <section className="section text-section">
//                 <h2>Welcome to Cinevestor.in</h2>
//                 <p>
//                     At Cinevestor.in, we are more than just a crowdfunding platform; we are a community of film enthusiasts,
//                     creators, and contributors dedicated to bringing captivating stories to the big screen.
//                 </p>

//                 <h2>Our Vision</h2>
//                 <p>
//                     At the heart of Cinevestor's vision is a commitment to democratizing the filmmaking process.
//                     We believe that great stories can come from anywhere, and by providing a platform for creators
//                     to connect directly with their audience, we aim to empower storytellers to transform their visions into reality.
//                 </p>
//             </section>

//             {/* Founders’ Story Section */}
//             <section className="section text-section">
//                 <h2>A Vision Born in a Small Town, Built for the Future of Indian Cinema</h2>
//                 <p>
//                     Cinevestor is the story of a dream that started in Tirora, a small town in Maharashtra —
//                     and grew into a movement to democratize filmmaking in India.
//                     Founded by <strong>Kamal Meshram</strong> and <strong>Puja Kamal Meshram</strong>,
//                     Cinevestor is India’s first contribution-based film funding platform where cinema lovers
//                     can support films, participate in their journey, and earn potential profits when the film succeeds.
//                 </p>

//                 <h2>Our Founders’ Story</h2>
//                 <div className="founders-container">
//                     <div className="founder-card">
//                         <img src={kamal} alt="Kamal Meshram" className="founder-photo" />
//                         <h4>Kamal Meshram</h4>
//                         <p>
//                             A filmmaker, HR strategist, singer, and entrepreneur from Tirora — Kamal grew up surrounded by
//                             stories, folk culture, and the belief that creativity belongs to everyone, not just large studios.
//                             His journey through corporate HR, creative arts, and filmmaking revealed the biggest challenge
//                             in Indian cinema — <strong>great stories exist everywhere, but funding rarely reaches the right creators.</strong>
//                         </p>
//                     </div>

//                     <div className="founder-card">
//                         <img src={puja} alt="Puja Kamal Meshram" className="founder-photo" />
//                         <h4>Puja Kamal Meshram</h4>
//                         <p>
//                             A dynamic creative professional and strategic leader, Puja co-founded Cinevestor with a mission
//                             to create a transparent, fair, and accessible space for storytellers.
//                             Together, they built a platform where talented filmmakers get a fair chance, contributors
//                             become part of the filmmaking experience, and stories find life without financial bottlenecks.
//                         </p>
//                     </div>
//                 </div>
//             </section>

//             {/* Cinevestor Journey Section */}
//             <section className="section text-section">
//                 <h2>The Cinevestor Journey</h2>
//                 <p>
//                     From its inception, Cinevestor has been shaped by India’s growing entrepreneurship ecosystem and
//                     the unwavering support of institutions and mentors.
//                 </p>

//                 <h3>🌟 Key Milestones</h3>
//                 <ul>
//                     <li>
//                         <strong>2025 — Startup Mahakumbh Representation:</strong> Cinevestor proudly represented at
//                         Startup Mahakumbh 2025, India’s largest platform for emerging startups — a defining moment
//                         of visibility among investors, policymakers, and innovators.
//                     </li>
//                     <li>
//                         <strong>2025 — Delegate at WAVES Summit:</strong> The founders were invited as official delegates
//                         at WAVES Summit 2025, a global gathering of innovators and creators — validating Cinevestor’s
//                         vision of transforming Indian filmmaking.
//                     </li>
//                 </ul>
//             </section>

//             {/* Institutional Associations Section */}
//             <section className="core-values-section">
//                 <h2>Institutional Associations & Support</h2>
//                 <p>
//                     Cinevestor is supported, guided, and strengthened through associations with some of India’s most prominent
//                     entrepreneurial and innovation organizations.
//                 </p>

//                 <div className="logo-grid">
//                     <div className="logo-card">
//                         <img src={tie} alt="TiE Nagpur" />
//                         <h4>TiE Nagpur</h4>
//                         <p>A strong ecosystem of entrepreneurs and mentors helping us shape our growth strategy.</p>
//                     </div>

//                     <div className="logo-card">
//                         <img src={wadhwani} alt="Wadhwani Foundation" />
//                         <h4>Wadhwani Foundation</h4>
//                         <p>Support in business excellence, scaling frameworks, and entrepreneurial mindset development.</p>
//                     </div>

//                     <div className="logo-card">
//                         <img src={ciif} alt="CIIF" />
//                         <h4>Chitkara Innovation Incubation Foundation</h4>
//                         <p>Guidance on technology development, startup structuring, and innovation-driven growth.</p>
//                     </div>

//                     <div className="logo-card">
//                         <img src={amity} alt="Amity Innovation Center" />
//                         <h4>Amity Innovation Incubation Center</h4>
//                         <p>Support for refining Cinevestor’s tech platform, market positioning, and partnerships.</p>
//                     </div>
//                 </div>
//             </section>

//             {/* Mentorship Section */}
//             <section className="section text-section">
//                 <h2>Powered by Mentorship From Industry Experts</h2>
//                 <p>
//                     Across filmmaking, technology, finance, and business strategy — Cinevestor has been mentored by
//                     renowned experts ensuring a robust, ethical, and scalable business model.
//                 </p>
//                 <p>
//                     Their mentorship has helped shape our approach to film industry dynamics, financial modeling,
//                     legal frameworks for contribution models, and platform trust-building.
//                 </p>
//             </section>

//             {/* Why Cinevestor Exists Section */}
//             <section className="section text-section">
//                 <h2>Why Cinevestor Exists</h2>
//                 <ul>
//                     <li>Stories are universal — talent can come from anywhere.</li>
//                     <li>Cinema should be accessible — not only for big studios but for passionate creators and supporters.</li>
//                     <li>Contribution should be transparent — with clarity, updates, and potential profit participation.</li>
//                     <li>Filmmaking should be a community experience — not an isolated journey.</li>
//                 </ul>
//                 <p>
//                     Cinevestor stands for the future of Indian filmmaking:
//                     <strong> Democratic. Data-enabled. Transparent. Community-driven.</strong>
//                 </p>
//             </section>

//             {/* Core Values Section (Existing) */}
//             <section className="core-values-section">
//                 <h2>Our Core Values</h2>
//                 <div className="core-values-container">
//                     <div className="value-card">
//                         <h4>Innovation</h4>
//                         <p>We constantly push boundaries to create new models for film financing that benefit both creators and supporters.</p>
//                     </div>
//                     <div className="value-card">
//                         <h4>Transparency</h4>
//                         <p>Clear communication and honest dealings form the foundation of all our relationships.</p>
//                     </div>
//                     <div className="value-card">
//                         <h4>Community</h4>
//                         <p>We believe in the power of bringing people together to create something greater than the sum of its parts.</p>
//                     </div>
//                     <div className="value-card">
//                         <h4>Creativity</h4>
//                         <p>We champion original storytelling and diverse voices in cinema.</p>
//                     </div>
//                     <div className="value-card">
//                         <h4>Integrity</h4>
//                         <p>We operate with the highest ethical standards in all our business practices.</p>
//                     </div>
//                     <div className="value-card">
//                         <h4>Passion</h4>
//                         <p>Our love for cinema drives everything we do.</p>
//                     </div>
//                 </div>
//             </section>

//             {/* CTA Section */}
//             <section className="cta-section">
//                 <h2>Ready to Join Our Cinematic Journey?</h2>
//                 <p>
//                     Become part of an exciting film project while potentially earning attractive profits.
//                     Our team is ready to guide you through the contribution process and answer any questions.
//                 </p>
//                 <a href="#" className="waitlist-btn">Start Contributing Now</a>
//             </section>

//             {/* Footer */}
//             <Footer/>
//         </div>
//     );
// };

// export default About;
