import React, { useState, useEffect, useRef } from "react";
import { useParams, Link } from "react-router-dom";
import { Helmet } from "react-helmet-async";
import DOMPurify from "dompurify";
import "./BlogDetail.css";
import Header from "../../Components/Header/Header";
import Footer from "../../Components/Footer/Footer";
import placeholderImage from "../../assets/Updates/hero-placeholder.avif";
import {
  FaFacebook,
  FaWhatsapp,
  FaLinkedin,
  FaShareAlt,
} from "react-icons/fa";
import { FaXTwitter } from "react-icons/fa6";
import { LOCAL_API_URL } from "../../constants";

/* ---------------- HELPERS ---------------- */

const getAbsoluteUrl = (path) => {
  if (!path) return "";
  if (path.startsWith("http")) return path;
  const origin = typeof window !== "undefined" ? window.location.origin : "";
  return `${origin}${path.startsWith("/") ? "" : "/"}${path}`;
};

const transformBlogData = (data) => {
  const safeParse = (v) => {
    try {
      return typeof v === "string" ? JSON.parse(v) : v;
    } catch {
      return [];
    }
  };

  return {
    ...data,
    tags: safeParse(data.tags),
    categories: safeParse(data.categories),
  };
};

/* ---------------- COMPONENT ---------------- */

const BlogDetailPage = () => {
  const { slug } = useParams(); // ✅ ONLY SLUG

  const [blog, setBlog] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const [showShareModal, setShowShareModal] = useState(false);
  const [copySuccess, setCopySuccess] = useState("Copy Link");

  const modalRef = useRef(null);

  /* ---------------- FETCH BLOG (SLUG ONLY) ---------------- */

  useEffect(() => {
    if (!slug) return;

    setLoading(true);
    setError("");

    // fetch(`/api/blog/slug/${slug}`)
    fetch(`${LOCAL_API_URL}/api/blog/slug/${slug}`)
      .then((res) => {
        if (!res.ok) throw new Error("Blog not found");
        return res.json();
      })
      .then((data) => {
        setBlog(transformBlogData(data));
        setLoading(false);
      })
      .catch(() => {
        setError("Blog not found");
        setLoading(false);
      });
  }, [slug]);

  /* ---------------- STATES ---------------- */

  if (loading) return <div className="loading">Loading blog...</div>;
  if (error) return <div className="not-found">{error}</div>;
  if (!blog) return null;

  /* ---------------- DERIVED DATA ---------------- */

  const origin = typeof window !== "undefined" ? window.location.origin : "";
  const currentUrl = `${origin}/blog/${blog.slug}`;

  // const rawImage = blog.featuredImage || placeholderImage;
  // const rawImage = blog.featuredImage
  // ? blog.featuredImage.startsWith("http")
  //   ? blog.featuredImage
  //   : `${LOCAL_API_URL}${blog.featuredImage}`
  // : placeholderImage;
  const rawImage = blog.featuredImage
  ? blog.featuredImage.startsWith("data:image") ||
    blog.featuredImage.startsWith("http")
    ? blog.featuredImage
    // : `${LOCAL_API_URL}${blog.featuredImage}`
    : `${LOCAL_API_URL}/${blog.featuredImage.replace(/^\/+/, "")}`
  : placeholderImage;
  // const absoluteImageURL = getAbsoluteUrl(rawImage);
  const absoluteImageURL = rawImage;
  console.log(blog.featuredImage);
console.log("IMAGE:", blog.featuredImage);
console.log("FINAL URL:", rawImage);
  const rawDescription =
    blog.meta_description || blog.excerpt || blog.content || "";
  const plainTextDescription =
    rawDescription.replace(/<[^>]*>/g, "").slice(0, 160);

  const dateValue = blog.dateCreated || blog.scheduleDate;
  const date = dateValue
    ? new Date(dateValue).toLocaleDateString("en-US", {
        year: "numeric",
        month: "long",
        day: "numeric",
      })
    : "Date unavailable";

  /* ---------------- SHARE ---------------- */

  const handleSocialShare = (platform) => {
    const text = encodeURIComponent(blog.title);
    const url = encodeURIComponent(currentUrl);
    let shareUrl = "";

    switch (platform) {
      case "facebook":
        shareUrl = `https://www.facebook.com/sharer/sharer.php?u=${url}`;
        break;
      case "whatsapp":
        shareUrl = `https://api.whatsapp.com/send?text=${text}%0A${url}`;
        break;
      case "x":
        shareUrl = `https://twitter.com/intent/tweet?text=${text}&url=${url}`;
        break;
      case "linkedin":
        shareUrl = `https://www.linkedin.com/shareArticle?mini=true&url=${url}&title=${text}`;
        break;
      default:
        return;
    }

    window.open(shareUrl, "_blank", "noopener,noreferrer");
  };

  const copyToClipboard = () => {
    navigator.clipboard.writeText(currentUrl).then(() => {
      setCopySuccess("Copied!");
      setTimeout(() => setCopySuccess("Copy Link"), 2000);
    });
  };

  const sanitizedContent = DOMPurify.sanitize(blog.content, {
    ALLOWED_TAGS: [
      "p",
      "br",
      "strong",
      "em",
      "u",
      "span",
      "h1",
      "h2",
      "h3",
      "h4",
      "ul",
      "ol",
      "li",
      "a",
      "img",
      "blockquote",
      "iframe",
      "table",
    ],
    ALLOWED_ATTR: [
      "href",
      "src",
      "alt",
      "title",
      "class",
      "style",
      "allow",
      "allowfullscreen",
      "frameborder",
    ],
  });

  /* ---------------- RENDER ---------------- */

  return (
    <div className="blog-details-page">
      <Helmet>
        <title>{blog.title} | Cinevestor</title>
        <meta name="description" content={plainTextDescription} />
        <meta property="og:type" content="article" />
        <meta property="og:title" content={blog.title} />
        <meta property="og:description" content={plainTextDescription} />
        <meta property="og:image" content={absoluteImageURL} />
        <meta property="og:url" content={currentUrl} />
        <meta name="twitter:card" content="summary_large_image" />
        <meta name="twitter:title" content={blog.title} />
        <meta name="twitter:description" content={plainTextDescription} />
        <meta name="twitter:image" content={absoluteImageURL} />
        <link rel="canonical" href={currentUrl} />
      </Helmet>

      <Header />

      <section className="blog-hero-section">
        <img
          src={absoluteImageURL}
          alt={blog.title}
          className="blog-hero-image"
          onError={(e) => (e.target.src = placeholderImage)}
        />
        <div className="blog-hero-overlay">
          <h1>{blog.title}</h1>
          <p className="blog-date">{date}</p>
        </div>
      </section>

      <section className="blog-details-container">
        <div className="share-section">
          <h3>🎬 Roll credits → Share</h3>

          <div className="share-buttons">
            <button onClick={() => handleSocialShare("facebook")}>
              <FaFacebook />
            </button>
            <button onClick={() => handleSocialShare("whatsapp")}>
              <FaWhatsapp />
            </button>
            <button onClick={() => handleSocialShare("x")}>
              <FaXTwitter />
            </button>
            <button onClick={() => handleSocialShare("linkedin")}>
              <FaLinkedin />
            </button>
            <button onClick={() => setShowShareModal(true)}>
              <FaShareAlt />
            </button>
          </div>
        </div>

        <div
          className="blog-content"
          dangerouslySetInnerHTML={{ __html: sanitizedContent }}
        />

        <Link to="/updates" className="back-btn">
          ← Back to Updates
        </Link>
      </section>

      {showShareModal && (
        <div className="modal-overlay" onClick={() => setShowShareModal(false)}>
          <div className="share-modal" onClick={(e) => e.stopPropagation()}>
            <h3>Share this article</h3>
            <input readOnly value={currentUrl} />
            <button onClick={copyToClipboard}>{copySuccess}</button>
          </div>
        </div>
      )}

      <Footer />
    </div>
  );
};

export default BlogDetailPage;
