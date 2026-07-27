import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import Header from "../../Components/Header/Header";
import Footer from "../../Components/Footer/Footer";
import "./ProjectPage.css";
import ProjectPlaceholder from "../../assets/Home/MoviePoster.jpg";

/* Utility to safely parse JSON */
const safeJsonParse = (str) => {
  if (!str || typeof str !== "string") return null;
  try {
    return JSON.parse(str.replace(/\\"/g, '"'));
  } catch {
    try {
      return JSON.parse(str);
    } catch {
      return null;
    }
  }
};

const ProjectPage = () => {
  const { id, title } = useParams(); // get both project ID and title
  const [project, setProject] = useState(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState("Synopsis");

  const [lightboxOpen, setLightboxOpen] = useState(false);
  const [currentPosterIndex, setCurrentPosterIndex] = useState(0);
  const [copySuccess, setCopySuccess] = useState(""); // For Copy Feedback

  useEffect(() => {
    if (!id || !title) return;

    const encodedTitle = encodeURIComponent(title);

    fetch(`/api/projects/${id}/${encodedTitle}`)
      .then((res) =>
        res.ok ? res.json() : Promise.reject(`HTTP ${res.status}`)
      )
      .then((data) => {
        setProject(data);
        setLoading(false);
      })
      .catch((err) => {
        console.error("Error loading project:", err);
        setLoading(false);
      });
  }, [id, title]);

  // Derived Values needed for Meta & Sharing
  const posters = project ? (Array.isArray(project.posters) ? project.posters : safeJsonParse(project.posters)) : [];
  const AZURE_BASE_URL = "https://cinevestorimages.blob.core.windows.net/uploads/";
  const galleryPosters = posters && posters.length > 0
      ? posters.map((p) => p.startsWith("http") ? p : `${AZURE_BASE_URL}${p}`)
      : [ProjectPlaceholder];
  
  const displayImage = galleryPosters[0];
  const pageUrl = window.location.href;

  /** 🔥 SEO Updating Without Helmet */
  useEffect(() => {
    if (!project) return;

    document.title = `${project.title} | Project Details`;

    const desc =
      project.whySupport ||
      project.synopsis ||
      "Support this film project on Cinevestor";

    const setMeta = (selector, attr, content) => {
      let tag = document.querySelector(selector);
      if (!tag) {
        tag = document.createElement("meta");
        document.head.appendChild(tag);
      }
      tag.setAttribute(attr, content);
    };

    setMeta('meta[name="description"]', "content", desc);
    setMeta('meta[property="og:title"]', "content", project.title);
    setMeta('meta[property="og:description"]', "content", desc);
    setMeta('meta[property="og:image"]', "content", displayImage);
    setMeta('meta[property="og:url"]', "content", pageUrl);

    setMeta('meta[name="twitter:title"]', "content", project.title);
    setMeta('meta[name="twitter:description"]', "content", desc);
    setMeta('meta[name="twitter:image"]', "content", displayImage);
    setMeta('meta[name="twitter:card"]', "content", "summary_large_image");
  }, [project, displayImage, pageUrl]);

  /* ---------------- NEW SHARE HANDLERS (Matches Blog Logic) ---------------- */

  const formatWhySupportForShare = (text) => {
    if (!text) return "Support this amazing film project on Cinevestor!";
    return text.substring(0, 150) + "..."; // Short description for preview
  };

  const plainTextDescription = project ? formatWhySupportForShare(project.whySupport || project.synopsis) : "";

  // 1. Native Share (Triggered by the Share/Copy button)
  const handleNativeShare = async () => {
    if (navigator.share) {
      try {
        await navigator.share({
          title: project.title,
          text: `Check out this project: ${project.title} on Cinevestor!`,
          url: pageUrl,
        });
      } catch (err) {
        console.log("Share cancelled or failed", err);
      }
    } else {
      copyToClipboard();
    }
  };

  // 2. Direct Social Links
  const handleSocialShare = (platform) => {
    let shareUrl = "";
    const text = encodeURIComponent(project.title);
    const url = encodeURIComponent(pageUrl);
    const desc = encodeURIComponent(plainTextDescription);

    switch (platform) {
      case 'facebook':
        shareUrl = `https://www.facebook.com/sharer/sharer.php?u=${url}`;
        break;
      case 'instagram':
        // Instagram doesn't allow direct link sharing via web, open profile/home
        shareUrl = `https://www.instagram.com/`; 
        break;
      
case 'whatsapp': {
  const rawText =
    project.whySupport ||
    project.synopsis ||
    "A powerful cinematic project with strong creative potential.";

  // Split by sentences instead of newlines
  const bullets = rawText
    .split(".")
    .map(line => line.trim())
    .filter(line => line.length > 25)
    .slice(0, 5)
    .map(line => `• ${line}.`)
    .join("\n");

  const waMessage = `
🎬 *Cinevestor Exclusive Project*

*Title:* ${project.title}

*Why Support This Film?*
${bullets}

*🎞️ Roll  🎥 Camera  ₹ Contribute :*
${pageUrl}
  `.trim();

  shareUrl = `https://api.whatsapp.com/send?text=${encodeURIComponent(waMessage)}`;
  break;
}


      case 'x': // Twitter
        shareUrl = `https://twitter.com/intent/tweet?text=${text}&url=${url}`;
        break;
      case 'linkedin':
        shareUrl = `https://www.linkedin.com/shareArticle?mini=true&url=${url}&title=${text}&summary=${desc}`;
        break;
      default:
        return;
    }
    
    window.open(shareUrl, '_blank', 'noopener,noreferrer');
  };

  const copyToClipboard = () => {
    navigator.clipboard.writeText(pageUrl).then(() => {
      setCopySuccess("Link Copied!");
      setTimeout(() => setCopySuccess(""), 2000);
    }).catch(() => {
       // Fallback
       const textArea = document.createElement("textarea");
       textArea.value = pageUrl;
       document.body.appendChild(textArea);
       textArea.select();
       document.execCommand('copy');
       document.body.removeChild(textArea);
       setCopySuccess("Link Copied!");
       setTimeout(() => setCopySuccess(""), 2000);
    });
  };


  /* ---------------- RENDERING ---------------- */

  if (loading)
    return (
      <>
        <Header />
        <div className="pp-loading">Loading project details...</div>
        <Footer />
      </>
    );

  if (!project)
    return (
      <>
        <Header />
        <div className="pp-error">Project not found.</div>
        <Footer />
      </>
    );

  const team = Array.isArray(project.team)
    ? project.team
    : safeJsonParse(project.team) || [];

  const fundingGoal = project.fundingGoal || 0;
  const raised = project.AmountRaised || 0;
  const progress = fundingGoal
    ? Math.min((raised / fundingGoal) * 100, 100)
    : 0;

  const currencyFormatter = new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    minimumFractionDigits: 0,
  });

  const openLightbox = (index) => {
    setCurrentPosterIndex(index);
    setLightboxOpen(true);
  };
  const closeLightbox = () => setLightboxOpen(false);
  const prevPoster = () =>
    setCurrentPosterIndex(
      (currentPosterIndex - 1 + galleryPosters.length) % galleryPosters.length
    );
  const nextPoster = () =>
    setCurrentPosterIndex((currentPosterIndex + 1) % galleryPosters.length);


  return (
    <>
      <Header />

      {/* ---------------- HERO SECTION ---------------- */}
      <section
        className="pp-hero-section"
        style={{ backgroundImage: `url(${galleryPosters[0]})` }}
      >
        <div className="pp-hero-overlay">
          <div className="pp-hero-info">
            <h1>{project.title}</h1>
            <p className="pp-stage">{project.stage || "Stage N/A"}</p>
            <p className="pp-genres">
              {project.genreCategory}
              {project.genres && project.genres !== project.genreCategory
                ? ` (${project.genres})`
                : ""}
            </p>

            {/* Progress Bar */}
            <div className="pp-funding-bar">
              <div
                className="pp-progress"
                style={{ width: `${progress}%` }}
              ></div>
            </div>
            <p className="pp-funding-text">
              {Math.round(progress)}% Funded • Goal:{" "}
              {currencyFormatter.format(fundingGoal)}
            </p>
          </div>
        </div>
      </section>

      {/* ---------------- SOCIAL SHARE (UPDATED ICON UI) ---------------- */}
<div className="pp-share-section">
  <h3>Share This Project</h3>

  <div className="pp-share-icons">

    <button
      onClick={() => handleSocialShare("facebook")}
      className="pp-share-btn"
      title="Share on Facebook"
    >
      <i className="fab fa-facebook-f"></i>
    </button>

    <button
      onClick={() => handleSocialShare("whatsapp")}
      className="pp-share-btn"
      title="Share on WhatsApp"
    >
      <i className="fab fa-whatsapp"></i>
    </button>

    <button
      onClick={() => handleSocialShare("x")}
      className="pp-share-btn"
      title="Share on X"
    >
      <i className="fab fa-x-twitter"></i>
    </button>

    <button
      onClick={() => handleSocialShare("linkedin")}
      className="pp-share-btn"
      title="Share on LinkedIn"
    >
      <i className="fab fa-linkedin-in"></i>
    </button>

    <button
      onClick={handleNativeShare}
      className="pp-share-btn"
      title="Copy / Share Link"
      style={{ position: "relative" }}
    >
      <i className="fas fa-share-nodes"></i>
      {copySuccess && <span className="copy-tooltip">{copySuccess}</span>}
    </button>

  </div>
</div>

      

      {/* ---------------- GALLERY ---------------- */}
      <section className="pp-gallery-section">
        <h2>Project Posters</h2>
        <div className="pp-gallery-grid">
          {galleryPosters.slice(0, 2).map((poster, idx) => (
            <div
              key={idx}
              className="pp-gallery-card"
              onClick={() => openLightbox(idx)}
            >
              <img src={poster} alt={`Poster ${idx + 1}`} />
              {galleryPosters.length > 2 && idx === 1 && (
                <div className="pp-overlay">+{galleryPosters.length - 2}</div>
              )}
            </div>
          ))}
        </div>
      </section>

      {/* ---------------- LIGHTBOX ---------------- */}
      {lightboxOpen && (
        <div className="pp-lightbox">
          <span className="pp-lightbox-close" onClick={closeLightbox}>
            &times;
          </span>
          <img
            src={galleryPosters[currentPosterIndex]}
            alt=""
            className="pp-lightbox-img"
          />
          {galleryPosters.length > 1 && (
            <>
              <span className="pp-lightbox-prev" onClick={prevPoster}>
                &#10094;
              </span>
              <span className="pp-lightbox-next" onClick={nextPoster}>
                &#10095;
              </span>
            </>
          )}
        </div>
      )}

      {/* ---------------- TABS ---------------- */}
      <section className="pp-tabs-section">
        <div className="pp-tabs">
          {["Synopsis", "About", "WhySupport", "Finance", "Team", "Video"].map(
            (tab) => (
              <button
                key={tab}
                className={`pp-tab-btn ${activeTab === tab ? "active" : ""}`}
                onClick={() => setActiveTab(tab)}
              >
                {tab}
              </button>
            )
          )}
        </div>

        <div className="pp-tab-content">
          {activeTab === "Synopsis" && <p>{project.synopsis}</p>}
          {activeTab === "About" && <p>{project.aboutProject}</p>}
          {activeTab === "WhySupport" && <p>{project.whySupport}</p>}

          {activeTab === "Finance" && (
            <>
              <p>
                <strong>Funding Goal:</strong>{" "}
                {currencyFormatter.format(fundingGoal)}
              </p>
              <p>
                <strong>Raised:</strong> {currencyFormatter.format(raised)}
              </p>
              <p>
                <strong>Min Contribution:</strong>{" "}
                {currencyFormatter.format(project.minContribution)}
              </p>
              <p>
                <strong>Recovery Plan:</strong> {project.recoveryPlan}
              </p>
              <p>
                <strong>Profit Plan:</strong> {project.profitPlan}
              </p>
            </>
          )}

         
          {activeTab === "Team" && team.length > 0 && (
            <div className="pp-team-scroll-container">
              <div className="pp-team-scroll">
                {team.map((member, idx) => {
                  // Define your Azure Container Base URL (Hardcoded for safety)
                  const AZURE_BASE_URL = "https://cinevestorimages.blob.core.windows.net/uploads/";
                  
                  let photoUrl = ProjectPlaceholder; // Default fallback

                  if (member.photo) {
                    if (member.photo.startsWith("http")) {
                      // Case A: It's already a full Azure URL -> Use it directly
                      photoUrl = member.photo;
                    } else {
                      // Case B: It's just a filename -> Construct the Azure URL manually!
                      photoUrl = `${AZURE_BASE_URL}${encodeURIComponent(member.photo)}`;
                    }
                  }

                  return (
                    <div key={idx} className="pp-team-card">
                      <div className="pp-team-photo-wrapper">
                        <img 
                          src={photoUrl} 
                          alt={member.name} 
                          onError={(e) => { e.target.src = ProjectPlaceholder; }} // Fallback if image fails to load
                        />
                      </div>
                      <div className="pp-team-info">
                        <h4>{member.name}</h4>
                        <span className="pp-team-role">{member.role}</span>
                        {member.bio && (
                          <p className="pp-team-bio">{member.bio}</p>
                        )}
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          )}

          {activeTab === "Video" && project.videoLink && (
            <div className="pp-video-wrapper">
              {(() => {
                const link = project.videoLink.trim();
                if (link.includes("youtu")) {
                  let id = "";
                  if (link.includes("youtu.be")) id = link.split("/").pop();
                  else if (link.includes("watch"))
                    id = link.split("v=")[1]?.split("&")[0];

                  return (
                    <iframe
                      width="100%"
                      height="450"
                      src={`https://www.youtube.com/embed/${id}`}
                      allowFullScreen
                      title="Project Video"
                    ></iframe>
                  );
                }

                if (link.endsWith(".mp4")) {
                  return (
                    <video width="100%" height="450" controls>
                      <source src={link} type="video/mp4" />
                    </video>
                  );
                }

                return <p style={{ color: "#ff3cac" }}>Invalid video link</p>;
              })()}
            </div>
          )}
        </div>
      </section>

      {/* ---------------- CONTRIBUTE BUTTON ---------------- */}
      <div className="pp-bottom-cta">
        <button
          className="featured-btn small-btn"
          onClick={() =>
            window.open("https://contributor.cinevestor.in", "_blank")
          }
        >
          Contribute Now
        </button>
      </div>

      <Footer />
    </>
  );
};

export default ProjectPage;



