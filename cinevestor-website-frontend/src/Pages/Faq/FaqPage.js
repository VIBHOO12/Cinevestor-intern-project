import React, { useState } from "react";
import "./faq.css";
import Header from "../../Components/Header/Header";
import Footer from "../../Components/Footer/Footer";

// const faqData = [
//   {
//     question: "What is Cinevestor?",
//     answer:
//       "Cinevestor is India’s first non-equity crowdfunding platform dedicated to films...",
//   },
//   {
//     question: "Can I get a refund?",
//     answer:
//       "Refunds are subject to the refund policy mentioned on our refund page...",
//   },
//   {
//     question: "Do I get creative control?",
//     answer:
//       "No, contributors do not get creative control. Creative control remains with filmmakers.",
//   },
//   // 👉 Add all your FAQs here
// ];

const faqData = [
  {
    question: "What is Cinevestor?",
    answer:
      "Cinevestor is India’s contribution-based film fundraising and co-creation platform. Supporters can contribute to films they believe in and receive exclusive rewards or potential benefits depending on the project’s terms.",
  },
  {
    question: "Is my contribution an investment in the film?",
    answer:
      "No. Cinevestor does not offer equity or investment opportunities. Contributions are voluntary and do not provide ownership, securities, or financial guarantees.",
  },
  {
    question: "Can I get a refund?",
    answer:
      "Contributions are generally non-refundable. Refunds may only be considered before the funds are transferred to the filmmaker, as per Cinevestor’s official refund policy.",
  },
  {
    question: "Do contributors get profit-sharing?",
    answer:
      "Some projects may offer potential profit-sharing benefits, but these are not guaranteed. Contributors should carefully read project-specific terms before contributing.",
  },
  {
    question: "Do I get creative control over the film?",
    answer:
      "No. All creative decisions remain with the filmmaker and production team. Contributors do not receive creative rights or decision-making power.",
  },
  {
    question: "Are my payments secure?",
    answer:
      "Yes. All payments on Cinevestor are processed through trusted, secure, and compliant payment gateways with encryption and fraud protection.",
  },
  {
    question: "What rewards do contributors get?",
    answer:
      "Rewards vary by project and may include shoutouts, behind-the-scenes access, premiere or screening invitations, merchandise, set visits, digital collectibles, and more—as defined in each project’s reward tiers.",
  },
  {
    question: "How will I know project progress?",
    answer:
      "Contributors receive updates directly on the project page, along with email or notification alerts whenever filmmakers post new progress updates.",
  },
  {
    question: "Is Cinevestor a government-recognized startup?",
    answer:
      "Yes. Cinevestor operates under Vithal Visions Pvt. Ltd., which is officially recognized by DPIIT under Startup India.",
  },
  {
    question: "What happens if a project fails to reach its funding goal?",
    answer:
      "If a project does not reach its target, filmmakers may still continue with alternate plans. Refund eligibility depends on the project’s funding model and Cinevestor’s refund policy.",
  },
  {
    question: "Can international contributors participate?",
    answer:
      "Yes. International supporters can contribute as long as their payment method is supported by our payment gateway partners.",
  },
];

const FaqPage = () => {
  const [activeIndex, setActiveIndex] = useState(null);

  const toggleFAQ = (index) => {
    setActiveIndex(activeIndex === index ? null : index);
  };

  return (
    <>
      <Header />

      <section className="faq">
        <div className="faq-container">
          {faqData.map((item, index) => (
            <div
              key={index}
              className={`faq-item ${activeIndex === index ? "active" : ""}`}
            >
              <div className="faq-question" onClick={() => toggleFAQ(index)}>
                <h3>{item.question}</h3>
                <i className="fa-solid fa-chevron-down"></i>
              </div>

              <div className="faq-answer">
                <p>{item.answer}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      <Footer />
    </>
  );
};

export default FaqPage;
