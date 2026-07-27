import React from "react";
import "./CinevestorTiers.css";
import Header from "../../Components/Header/Header";
import Footer from "../../Components/Footer/Footer";

const CinevestorTiers = () => {
  const tiers = [
    {
      name: "Spotlight Contributor",
      icon: "🎥",
      range: "₹5,000 – ₹9,999",
      profit: "10–12%",
      benefits: [
        "Personalized thank-you mail from the production",
        "Early access to behind-the-scenes content",
        "Name listed in Supporter Wall (if space available)",
      ],
      credit: "Website (Limited slots)",
    },
    {
      name: "Silver Reel",
      icon: "🎞️",
      range: "₹10,000 – ₹19,999",
      profit: "13–15%",
      benefits: [
        "All previous perks",
        "Access to Contributor-only updates channel",
        "Digital Cinevestor certificate",
      ],
      credit: "Website (Priority)",
    },
    {
      name: "Golden Frame",
      icon: "🏆",
      range: "₹20,000 – ₹29,999",
      profit: "16–18%",
      benefits: [
        "All previous perks",
        "Invitation to an exclusive online meet with cast/crew",
        "Early premiere access (online link)",
      ],
      credit: "Website + Optional Movie Credit (if selected)",
    },
    {
      name: "Platinum Take",
      icon: "🎬",
      range: "₹30,000 – ₹39,999",
      profit: "19–22%",
      benefits: [
        "All previous perks",
        "Name consideration for “Special Thanks” in film credits (limit of 20)",
        "Signed poster (digital or physical)",
      ],
      credit: "Website + Movie",
    },
    {
      name: "Producer’s Circle",
      icon: "🎞️",
      range: "₹40,000 – ₹50,000",
      profit: "23–25%",
      benefits: [
        "All previous perks",
        "Chance to spend one day on the film set (self-managed travel)",
        "Personalized certificate signed by Director & Producer",
      ],
      credit: "Website + Movie",
    },
  ];

  return (

  <>
  <Header/>
    <div className="tiers-container-ct">
      <h1 className="tiers-title-ct">🎬 Cinevestor Contribution Tiers</h1>
      <p className="tiers-subtitle-ct">
        Choose your tier and be part of the cinematic journey.
      </p>

      <div className="tiers-grid-ct">
        {tiers.map((tier, index) => (
          <div className="tier-card-ct" key={index}>
            <div className="tier-header-ct">
              <span className="tier-icon-ct">{tier.icon}</span>
              <h2>{tier.name}</h2>
            </div>
            <div className="tier-details-ct">
              <p>
                <strong>Contribution Range:</strong> {tier.range}
              </p>
              <p>
                <strong>Potential Profit:</strong> {tier.profit}
              </p>
              <p>
                <strong>Credit Eligibility:</strong> {tier.credit}
              </p>
            </div>
            <ul className="tier-benefits-ct">
              {tier.benefits.map((b, i) => (
                <li key={i}>• {b}</li>
              ))}
            </ul>
          </div>
        ))}
      </div>

      <div className="note-box">
        ⚙️ <strong>Note:</strong> Potential Profit percentage is dynamic and viewable only after login. 
        Credit spots are limited and assigned by the Cinevestor team.
      </div>
    </div>
    <Footer/>
  </>
  );
};

export default CinevestorTiers;
