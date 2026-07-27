import React, { useState, useEffect } from "react";
import "./Updates.css";
import "../Home/Home.css";
import Header from "../../Components/Header/Header";
import Footer from "../../Components/Footer/Footer";
import heroImage from "../../assets/Updates/hero-placeholder.avif";
import articleImage1 from "../../assets/Updates/article-placeholder1.avif";
import DOMPurify from "dompurify";
import { LOCAL_API_URL } from "../../constants";

// --- Helper Functions ---
const createSlug = (title) => {
  if (!title) return "";
  return title
    .toLowerCase()
    .trim()
    .replace(/[^\w\s-]/g, "")
    .replace(/[\s_-]+/g, "-")
    .replace(/^-+|-+$/g, "");
};

const htmlToPlainText = (html = "") => {
  const clean = DOMPurify.sanitize(html || "");
  const div = document.createElement("div");
  div.innerHTML = clean;
  return div.textContent || div.innerText || "";
};

// --- Hero Section ---
const UpdatesHero = () => (
  <section className="updates-hero">
    <div className="updates-content">
      <h1>Updates</h1>
      <p>
        Stay updated with the latest news, announcements, and insights from
        Cinevestor
      </p>
    </div>
  </section>
);

// --- Main Blog ---
const MainUpdate = ({ blog }) => {
  const displayImage = blog.featuredImage || heroImage;

  const date = new Date(
    blog.dateCreated || blog.scheduleDate,
  ).toLocaleDateString();

  const description =
    htmlToPlainText(blog.excerpt || blog.content)?.substring(0, 200) + "...";
  console.log(blog);
  const cleanSlug = blog.slug?.includes("/")
    ? blog.slug.split("/").pop()
    : blog.slug;
  return (
    // <a href={`/blog/${blog.slug}`} className="main-update-container-link">
    <a href={`/blog/${cleanSlug}`} className="main-update-container-link">
      <div className="main-update-container">
        <div className="main-update-card">
          <div className="main-update-image">
            <img src={displayImage} alt={blog.title} />
          </div>

          <div className="main-update-details">
            <h2>{blog.title}</h2>
            <p>{description}</p>
            <span>{date}</span>
          </div>
        </div>
      </div>
    </a>
  );
};

// --- Small Cards ---
const ArticleCard = ({ blog }) => {
  const displayImage = blog.featuredImage || articleImage1;

  const date = new Date(
    blog.dateCreated || blog.scheduleDate,
  ).toLocaleDateString();

  const description =
    htmlToPlainText(blog.excerpt || blog.content)?.substring(0, 100) + "...";
  const cleanSlug = blog.slug?.includes("/")
    ? blog.slug.split("/").pop()
    : blog.slug;
  return (
    // <a href={`/blog/${blog.slug}`} className="article-card-link">
    <a href={`/blog/${cleanSlug}`} className="article-card-link">
      <div className="article-card">
        <img src={displayImage} alt={blog.title} />
        <h3>{blog.title}</h3>
        <p>{description}</p>
        <span>{date}</span>
      </div>
    </a>
  );
};
// --- Articles Section ---
const ArticlesSection = ({ articles }) => (
  <section className="articles-container">
    {articles.map((blog) => (
      <ArticleCard key={blog.id || blog.slug} blog={blog} />
    ))}
  </section>
);

// --- MAIN PAGE ---
const UpdatesPage = () => {
  const [blogs, setBlogs] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`${LOCAL_API_URL}/api/get-blogs`)
      .then((res) => {
        if (!res.ok) throw new Error("API Error");
        return res.json();
      })
      .then((data) => {
        const parsed = data
          .map((blog) => ({
            ...blog,
            // categories:
            //   typeof blog.categories === "string"
            //     ? JSON.parse(blog.categories || "[]")
            //     : blog.categories,
            // tags:
            //   typeof blog.tags === "string"
            //     ? JSON.parse(blog.tags || "[]")
            //     : blog.tags,
            categories: (() => {
              try {
                if (!blog.categories) return [];

                // JSON format
                if (blog.categories.startsWith("[")) {
                  return JSON.parse(blog.categories);
                }

                // comma separated
                return blog.categories.split(",");
              } catch {
                return [];
              }
            })(),
            tags: (() => {
              try {
                if (!blog.tags) return [];

                if (blog.tags.startsWith("[")) {
                  return JSON.parse(blog.tags);
                }

                return blog.tags.split(",");
              } catch {
                return [];
              }
            })(),
          }))
          .sort((a, b) => new Date(b.dateCreated) - new Date(a.dateCreated));

        setBlogs(parsed);
        setLoading(false);
      })
      .catch((err) => {
        console.error("Fetch error:", err);
        setLoading(false);
      });
  }, []);

  const mainUpdate = blogs[0];
  const articles = blogs.slice(1);

  return (
    <div className="updates-page">
      <Header />
      <UpdatesHero />

      {loading ? (
        <p style={{ textAlign: "center" }}>Loading...</p>
      ) : blogs.length > 0 ? (
        <>
          {mainUpdate && <MainUpdate blog={mainUpdate} />}
          <ArticlesSection articles={articles} />
        </>
      ) : (
        <p style={{ textAlign: "center" }}>No updates found</p>
      )}

      <Footer />
    </div>
  );
};

export default UpdatesPage;
