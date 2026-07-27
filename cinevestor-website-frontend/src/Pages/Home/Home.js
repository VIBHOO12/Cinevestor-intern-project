import React, { useState, useEffect, useRef } from "react";
import { Helmet } from "react-helmet-async"; // SEO Library
import "./Home.css";
import Footer from "../../Components/Footer/Footer";
import MoviePoster from "../../assets/Home/MoviePoster.jpg";
import Header from "../../Components/Header/Header";
import logo1 from "../../assets/Home/logo1.png";
import logo2 from "../../assets/Home/logo2.png";
import logo3 from "../../assets/Home/logo3.png";
import logo4 from "../../assets/Home/logo4.png";
import logo5 from "../../assets/Home/logo5.png";
import logo6 from "../../assets/Home/logo6.png";
import newswire from "../../assets/Home/newswire.png";
import dailyhunt from "../../assets/Home/dailyhunt.png";
import unstopable from "../../assets/Home/unstopable.png";
import { LOCAL_API_URL } from "../../constants";
import DOMPurify from "dompurify";
import { useNavigate } from "react-router-dom";


// SINGLE FINAL BLOG CARD COMPONENT (FIXED)
const BlogCard = ({ blog }) => {
  const navigate = useNavigate();

  const htmlToPlainText = (html = "") => {
    const clean = DOMPurify.sanitize(html || "");
    const div = document.createElement("div");
    div.innerHTML = clean;
    return div.textContent || div.innerText || "";
  };

  const dateToDisplay = blog.scheduleDate || blog.dateCreated;
  const date = dateToDisplay
    ? new Date(dateToDisplay).toLocaleDateString()
    : "N/A";

  const categories = Array.isArray(blog.categories)
    ? blog.categories.join(", ")
    : blog.categories || "General";

  // const goToBlog = () => {
  //   navigate(`/blog/${blog.slug}`);
  // };
  
  const goToBlog = () => {
  const cleanSlug = blog.slug?.includes("/")
    ? blog.slug.split("/").pop()
    : blog.slug;

  navigate(`/blog/${cleanSlug}`);
};

  return (
    <div className="blog-card" onClick={goToBlog}>
      {blog.featuredImage ? (
        <img
          src={blog.featuredImage}
          alt={blog.title}
          loading="lazy"
          className="blog-card-image"
        />
      ) : (
        <div className="blog-card-placeholder">No Image</div>
      )}

      <div className="blog-card-content">
        <span className="blog-card-category">{categories}</span>

        <h3 className="blog-card-title">{blog.title}</h3>

        <p className="blog-card-excerpt">
          {htmlToPlainText(blog.excerpt || blog.content).slice(0, 150)}...
        </p>

        <div className="blog-card-footer">
          <span className="blog-card-date">Published: {date}</span>
          <button
            className="button tertiary"
            onClick={(e) => {
              e.stopPropagation();
              goToBlog();
            }}
          >
            Read More
          </button>
        </div>
      </div>
    </div>
  );
};


// --- HELPER COMPONENTS ---

const FAQItem = ({ question, answer, isOpen, onClick }) => (
  <div className="faq-item">
    <div className={`faq-question ${isOpen ? "open" : ""}`} onClick={onClick}>
      <span>{question}</span>
      <span className="faq-toggle-icon">
        {isOpen ? <strong>—</strong> : "⮟"}
      </span>
    </div>
    <div className={`faq-answer ${isOpen ? "open" : ""}`}>
      <p>{answer}</p>
    </div>
  </div>
);

// --- DATA ARRAYS ---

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
const testimonials = [
  { 
    name: "Rahul Sharma", 
    city: "Mumbai", 
    text: "I’ve always loved independent films but never really knew how to support them. Cinevestor made it simple and transparent. The updates, the communication, everything feels very genuine. It honestly feels like I’m part of the film’s journey." 
  },
  { 
    name: "Ananya Iyer", 
    city: "Chennai", 
    text: "What I liked the most was how clearly everything was explained. No confusing terms, no pressure. Just a simple way to support good cinema and stay updated about the project. It feels more personal than any other platform." 
  },
  { 
    name: "Vikram Singh", 
    city: "Delhi", 
    text: "Cinevestor is a very refreshing idea. Instead of just watching films, you actually get to be part of the process. The dashboard is easy to use and the updates keep you connected to the project." 
  },
  { 
    name: "Arjun Patel", 
    city: "Ahmedabad", 
    text: "I really appreciate what the team is trying to build here. It gives smaller filmmakers a chance and also makes contributors feel involved. The process was smooth and the support team was very responsive." 
  },
  { 
    name: "Karthik Reddy", 
    city: "Hyderabad", 
    text: "Seeing my name associated with a film project felt surprisingly special. It’s not just about contributing money, it’s about being part of something creative. The experience has been very positive so far." 
  },
  { 
    name: "Priya Mehta", 
    city: "Pune", 
    text: "The platform is very clean and easy to understand. I didn’t have to struggle with anything. Within a few minutes I was able to explore projects and contribute. The communication from the team has been excellent." 
  },
  { 
    name: "Rohit Verma", 
    city: "Jaipur", 
    text: "I’ve always been curious about how films are made. Through Cinevestor, I feel like I’m getting a small glimpse into that world. The updates and behind-the-scenes content make it exciting." 
  },
  { 
    name: "Neha Kapoor", 
    city: "Delhi", 
    text: "The platform feels trustworthy and professional. Everything from the interface to the emails is well structured. It doesn’t feel like some random site—it feels like a proper, serious initiative." 
  },
  { 
    name: "Amit Das", 
    city: "Kolkata", 
    text: "Supporting creative cinema has always mattered to me. Cinevestor gives people like us a simple and structured way to do that. The whole journey feels transparent and engaging." 
  },
  { 
    name: "Divya Menon", 
    city: "Bengaluru", 
    text: "I love the concept of contributor perks and the idea of being connected to a film’s progress. It feels more interactive than just watching a movie after release." 
  },
  { 
    name: "Sandeep Gupta", 
    city: "Noida", 
    text: "The team communicates very professionally. Every step was clear and there were no surprises. That level of transparency builds a lot of trust." 
  },
  { 
    name: "Pooja Shah", 
    city: "Surat", 
    text: "From signup to contribution, everything was smooth. I also like how the platform focuses on storytelling and creativity instead of just numbers." 
  },
  { 
    name: "Nikhil Joshi", 
    city: "Nagpur", 
    text: "It feels good to support something artistic instead of just another business idea. Cinevestor makes the whole experience simple and enjoyable." 
  },
  { 
    name: "Meera Krishnan", 
    city: "Coimbatore", 
    text: "The regular updates keep me excited about the project. It feels like I’m watching the film grow step by step instead of just waiting for the release." 
  },
  { 
    name: "Aditya Kulkarni", 
    city: "Mumbai", 
    text: "As a cinema lover, this platform feels made for people like me. It’s a great way to support meaningful stories and be part of something creative." 
  },
  { 
    name: "Shreya Banerjee", 
    city: "Kolkata", 
    text: "I’ve always wanted to support films directly, and Cinevestor makes that possible. The experience feels personal and well managed." 
  },
  { 
    name: "Rakesh Yadav", 
    city: "Lucknow", 
    text: "The process is very simple and transparent. I never felt confused at any step. Everything is explained clearly." 
  },
  { 
    name: "Kavya Nair", 
    city: "Trivandrum", 
    text: "I love how the platform connects contributors to the filmmaking journey. It feels more meaningful than just watching a movie in a theatre." 
  },
  { 
    name: "Manish Choudhary", 
    city: "Indore", 
    text: "It’s an exciting concept. You feel involved, you get updates, and you know your contribution is helping a real project move forward." 
  },
  { 
    name: "Ayesha Khan", 
    city: "Bhopal", 
    text: "Everything feels professional and well organized. The contributor terms are clearly explained, which gives a lot of confidence." 
  },
  { 
    name: "Tarun Malhotra", 
    city: "Chandigarh", 
    text: "A very fresh idea. It’s nice to see a platform focused on creative projects instead of the usual stuff." 
  },
  { 
    name: "Ritu Saxena", 
    city: "Kanpur", 
    text: "The interface is easy to use and the support team responds quickly. It makes the whole experience stress-free." 
  },
  { 
    name: "Deepak Shetty", 
    city: "Mangalore", 
    text: "I’m happy to support independent cinema through a platform that feels structured and trustworthy." 
  },
  { 
    name: "Sonia Arora", 
    city: "Gurgaon", 
    text: "The platform feels safe, clean, and well thought out. It gives contributors confidence while supporting creative work." 
  }
];



const Home = () => {
  const navigate = useNavigate()
  const [openFAQ, setOpenFAQ] = useState(null);
  const [featuredProjects, setFeaturedProjects] = useState([]);
  const [featuredBlogs, setFeaturedBlogs] = useState([]);
  const [showNewsletter, setShowNewsletter] = useState(false);
  const [currentTestimonial, setCurrentTestimonial] = useState(0);

  const marqueeRef = useRef(null);

  const handleWheel = (e) => {
  if (marqueeRef.current) {
    e.preventDefault();
    marqueeRef.current.scrollLeft += e.deltaY;
  }
};




  const toggleFAQ = (index) => {
    setOpenFAQ(openFAQ === index ? null : index);
  };

  const faqs = [
    {
      question: "Is my contribution refundable if the project doesn't proceed?",
      answer:
        "Contributions are generally non-refundable once production commences, as funds are allocated to essential production expenses. Please review our refund policy for full details before contributing.",
    },
    {
      question: "Do I have any creative control over the film as a contributor?",
      answer:
        "Creative decisions are made by our professional production team to maintain the film’s integrity and artistic vision. Contributors participate financially and receive rewards but do not influence creative aspects.",
    },
    {
      question: "How is Cinevestor's contribution model different?",
      answer:
        "Cinevestor offers a non-equity-based contribution model. Instead of acquiring ownership or shares, contributors support film projects and receive profit-sharing benefits based on their contribution amount.",
    },
    {
      question: "How much potential profit can I expect?",
      answer:
        "Depending on the project performance, contributors may achieve potential profits of up to 25% within approximately 12-18 months. However, profits are subject to the success of the project.",
    },
    {
      question: "Is there a minimum contribution amount?",
      answer:
        "Yes, contributors can start participating with amounts as low as INR 5000, depending on the available tiers for each project.",
    },
    {
      question: "Do I receive ownership or voting rights in the project?",
      answer:
        "No. Contributors participate financially and enjoy profit-sharing and exclusive benefits but do not acquire any equity, ownership, or creative control.",
    },
    {
      question: "What are the additional perks for contributors?",
      answer:
        "Depending on your contribution tier, you may receive Executive Producer credits, sponsor recognition, logo placements, premiere invitations, behind-the-scenes access, and limited-edition merchandise.",
    },
    {
      question: "Can I control or delete my data?",
      answer:
        "Yes, you can access, correct, or request deletion of your data via your dashboard. Some financial data may be retained as per legal obligations.",
    },
  ];

 // --- API FETCHING + TESTIMONIAL AUTO SCROLL ---
useEffect(() => {
  // 1. Fetch Projects
  fetch(`${LOCAL_API_URL}/api/projects`)
    .then((res) => {
      if (!res.ok) throw new Error("Network response was not ok");
      return res.json();
    })
    .then((data) => {
      const featured = data.filter((project) => {
        if (project.status !== "Approved") return false;
        let supportArray = project.supportNeeded;
        try {
          if (
            typeof project.supportNeeded === "string" &&
            project.supportNeeded.trim()
          ) {
            supportArray = JSON.parse(project.supportNeeded);
          }
        } catch (e) {
          return false;
        }
        return (
          Array.isArray(supportArray) &&
          supportArray.includes("Featured")
        );
      });
      setFeaturedProjects(featured);
    })
    .catch((err) => console.error("Error fetching projects:", err));

  // 2. Fetch Blogs
  fetch(`${LOCAL_API_URL}/api/get-blogs`)
    .then((res) => {
      if (!res.ok) throw new Error("Network response");
      return res.json();
    })
    .then((data) => {
      const parsedBlogs = data.map((blog) => {
        let categoriesArray = blog.categories;
        let tagsArray = blog.tags;

        try {
          if (typeof blog.categories === "string")
            categoriesArray = JSON.parse(blog.categories);
        } catch (e) {}

        try {
          if (typeof blog.tags === "string")
            tagsArray = JSON.parse(blog.tags);
        } catch (e) {}

        return {
          ...blog,
          categories: categoriesArray,
          tags: tagsArray,
        };
      });

      // setFeaturedBlogs(parsedBlogs);
      const now = new Date();

const filteredBlogs = parsedBlogs.filter((blog) => {
  if (blog.status === "published") return true;

  if (blog.status === "scheduled" && blog.scheduleDate) {
    return new Date(blog.scheduleDate) <= now;
  }

  return false;
});

setFeaturedBlogs(filteredBlogs);
    })
    .catch((err) => console.error("Error fetching blogs:", err));
    }, []);
    



  // --- JSON-LD SCHEMA FOR SEO ---
  const structuredData = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "Cinevestor",
    "url": "https://cinevestor.com",
    "logo": logo1,
    "description": "Creative collaboration platform for film sponsorship.",
    "sameAs": [
      "https://www.instagram.com/cinevestor",
      "https://www.facebook.com/cinevestor"
    ]
  };

  return (
    <>
      <Helmet>
      <title>Cinevestor | Sponsor Movies & Earn Potential Profits</title>
      <meta
        name="description"
        content="Join Cinevestor to sponsor independent films. Contribute to movies and earn potential profits. Not an investment scheme."
      />
      <meta name="google-site-verification" content="google12d87fbf995b694f" />
      <link rel="canonical" href="https://cinevestor.com/" />

      <script type="application/ld+json">
        {JSON.stringify({
          "@context": "https://schema.org",
          "@type": "Organization",
          "name": "Cinevestor",
          "url": "https://cinevestor.com",
          "description": "Film sponsorship platform."
        })}
      </script>
    </Helmet>

      <div className="App">
        <Header />

        {/* Hero Section */}
        <section id="home" className="hero-section">
          <div className="hero-bg"></div>
          <div className="hero-overlay"></div>
          <div className="hero-content">
            {/* H1 for SEO */}
            <h1 className="hero-title">Welcome to Cinevestor</h1>
            <p className="hero-subtitle">
              "Where the art of storytelling meets the spirit of support. We've
              reshaped the model for film projects, enabling contributors to 
              participate in the project's potential profits up to 25%."
            </p>
            <div className="hero-buttons">
              <a href="explore" className="button secondary">Explore Projects</a>
              <a href="about" className="button secondary">Learn More</a>
            </div>
          </div>
        </section>

        {/* Featured Logos */}
        {/* <section className="featured-section">
          <div className="featured-container">
            <div className="featured-text">
              <h2>Featured in</h2>
              <p>Top Channels</p>
              <div className="underline"></div>
            </div>
            <div className="featured-marquee">
              <div className="featured-marquee-content">
                {[logo1, logo2, logo3, logo4, logo5].map((logo, idx) => (
                  <img key={idx} src={logo} alt={`Media Partner ${idx}`} />
                ))}
                {[logo1, logo2, logo3, logo4, logo5].map((logo, idx) => (
                  <img key={`dup-${idx}`} src={logo} alt={`Media Partner ${idx}`} />
                ))}
              </div>
            </div>
          </div>
        </section> */}
      
<section className="featured-section">
  <div className="featured-container">
    
    <div className="featured-text">
      <h2>Featured in</h2>
      <p>Top Channels</p>
      <div className="underline"></div>
    </div>

    <div className="featured-marquee">
      <div className="featured-marquee-content">

        {[
          { logo: logo1, link: "https://www.hindustanmetro.com/" },
          { logo: logo2, link: "https://www.hindustanbytes.com/" },
          { logo: logo3, link: "https://www.thekhabari.co.in/2025/12/a-new-era-for-indian-cinema-cinevestor.html" },
          { logo: logo4, link: "https://www.entrepreneurhunt.com/" },
          { logo: logo5, link: "https://english.punjabbytes.com/" },
          { logo: logo6, link: "https://www.weeklygossip.co.in/2025/12/a-new-era-for-indian-cinema-cinevestor.html" },
          { logo: unstopable, link: "https://www.unstoppableindia.net/post/cinevestor-redefining-how-cinema-is-created-in-india" },
           { logo: newswire, link: "https://www.newswireofindia.co.in/2025/12/a-new-era-for-indian-cinema-cinevestor.html" },
           { logo: dailyhunt, link: "https://m.dailyhunt.in/news/india/english/loktej%2Benglish-epaper-loktejen/cinevestor%2Blaunches%2Bits%2Bfirst%2Bsprint%2Bbringing%2Bindia%2Bone%2Bstep%2Bcloser%2Bto%2Bcommunitypowered%2Bfilmmaking-newsid-n692259703?sm=Y" },
        ].map((item, idx) => (
          <a 
            key={idx} 
            href={item.link} 
            target="_blank" 
            rel="noopener noreferrer"
          >
            <img src={item.logo} alt={`Media Partner ${idx}`} />
          </a>
        ))}

        {/* Duplicate for infinite scroll */}
        {[
          { logo: logo1, link: "https://www.hindustanmetro.com/" },
          { logo: logo2, link: "https://www.hindustanbytes.com/" },
          { logo: logo3, link: "https://www.thekhabari.co.in/2025/12/a-new-era-for-indian-cinema-cinevestor.html" },
          { logo: logo4, link: "https://www.entrepreneurhunt.com/" },
          { logo: logo5, link: "https://english.punjabbytes.com/" },
          { logo: logo6, link: "https://www.weeklygossip.co.in/2025/12/a-new-era-for-indian-cinema-cinevestor.html" },
          { logo: unstopable, link: "https://www.unstoppableindia.net/post/cinevestor-redefining-how-cinema-is-created-in-india" },
          { logo: newswire, link: "https://www.newswireofindia.co.in/2025/12/a-new-era-for-indian-cinema-cinevestor.html" },
          { logo: dailyhunt, link: "https://m.dailyhunt.in/news/india/english/loktej%2Benglish-epaper-loktejen/cinevestor%2Blaunches%2Bits%2Bfirst%2Bsprint%2Bbringing%2Bindia%2Bone%2Bstep%2Bcloser%2Bto%2Bcommunitypowered%2Bfilmmaking-newsid-n692259703?sm=Y" },
        ].map((item, idx) => (
          <a 
            key={`dup-${idx}`} 
            href={item.link} 
            target="_blank" 
            rel="noopener noreferrer"
          >
            <img src={item.logo} alt={`Media Partner ${idx}`} />
          </a>
        ))}

      </div>
    </div>

  </div>
</section>

        {/* About Us */}
        <section id="about" className="about-us-section">
          <div className="container">
            <h2 className="section-title text-center">About Us</h2>
            <div className="about-us-content">
              <p>
                At Cinevestor, we're a passionate team dedicated to bringing
                distinctive stories to life. We blend the enchantment of
                storytelling with the power of meaningful contribution.
              </p>
              <p>
                We embrace the transformative power of film. Whether you're a 
                cinephile or seeking a unique opportunity to share in potential 
                profits, Cinevestor invites you to join us.
              </p>
            </div>
          </div>
        </section>

        {/* Current Production */}
        <section className="current-production-section">
          <div className="container">
            <h2 className="section-title text-center">
              Current Production: "Come in CDK"
            </h2>
            <div className="current-production-content">
              <img
                src={MoviePoster}
                alt="Come in CDK Movie Poster"
                className="production-image"
              />
              <div className="production-details">
                <div className="production-item">
                  <span className="production-item-icon">🗓️</span>
                  <div>
                    <h3 className="production-item-text">Production Timeline</h3>
                    <p className="light-text-color">
                      12-18 month cycle with quarterly contributor updates.
                    </p>
                  </div>
                </div>
                <div className="production-item">
                  <span className="production-item-icon">📈</span>
                  <div>
                    <h3 className="production-item-text">Projected Outcomes</h3>
                    <p className="light-text-color">
                      Anticipated 18-25% Potential Profit based on market projections.
                    </p>
                  </div>
                </div>
                <a href="explore" className="button primary my-10">
                  View Full Project Details
                </a>
              </div>
            </div>
          </div>
        </section>

        {/* Featured Projects (Dynamic) */}
        <section id="featured-projects" className="featured-projects-dark compact">
          <div className="container">
            <h2 className="featured-title text-center">Featured Projects</h2>
            <div className="featured-scroll">
              {featuredProjects.length > 0 ? (
                featuredProjects.slice(0, 9).map((project) => {
                  let posterUrl = null;
                  // Handle Image Parsing
                  if (Array.isArray(project.posters) && project.posters.length > 0) {
                    posterUrl = project.posters[0];
                  } else if (typeof project.posters === "string" && project.posters) {
                    try {
                      const postersArray = JSON.parse(project.posters);
                      if (Array.isArray(postersArray)) posterUrl = postersArray[0];
                    } catch (e) {}
                  }

                  return (
                    <div
                      className="featured-card compact-card"
                      key={project.ProjectID}
                      onClick={() =>
                        navigate(
                          `/project/${project.ProjectID}/${project.title.replace(/\s+/g, "-")}`
                        )
                      }
                    >

                      <div className="featured-image small-image">
                        {posterUrl ? (
                          <img
                            src={posterUrl.startsWith("http") ? posterUrl : `${LOCAL_API_URL}${posterUrl}`}
                            alt={`${project.title} Poster`}
                            className="featured-card-img"
                          />
                        ) : (
                          <div className="featured-card-placeholder">No Image</div>
                        )}
                      </div>
                      <div className="featured-content compact-content">
                        <h3 className="featured-title-text">{project.title}</h3>
                        <div className="featured-info compact-info">
                           <p>Stage: {project.stage || "N/A"}</p>
                           <p>Potential Profit: {project.profitPlan ? `${project.profitPlan}%` : "N/A"}</p>
                        </div>
                        <div className="projectbtn">
                        <button
                        className="featured-btn small-btn"
                        onClick={(e) => {
                          e.stopPropagation();
                          navigate(
                            `/project/${project.ProjectID}/${project.title.replace(/\s+/g, "-")}`
                          );
                        }}
                      >
                        View Details
                      </button>

                      <button
                        className="featured-btn small-btn"
                        onClick={(e) => {
                          e.stopPropagation();
                          window.open("https://contributor.cinevestor.in", "_blank");
                        }}
                      >
                        Contribute Now
                      </button>

                        </div>
                      </div>
                    </div>
                  );
                })
              ) : (
                <p className="text-center">No featured projects found.</p>
              )}
            </div>
            {featuredProjects.length > 0 && (
              <div className="text-center mt-4">
                <a href="/explore" className="featured-explore-btn">View All Projects</a>
              </div>
            )}
          </div>
        </section>


        {/* Blogs */}
        <section id="blogs" className="featured-blogs-section">
          <div className="container">
            <h2 className="section-title text-center">Latest Updates</h2>
            <div className="blog-cards">
              {featuredBlogs.length > 0 ? (
                featuredBlogs.slice(0, 3).map((blog) => (
                  <BlogCard key={blog.BlogPostID || blog.slug} blog={blog} />
                ))
              ) : (
                <p className="text-center">No recent updates.</p>
              )}
            </div>
          </div>
        </section>

        {/* Tiers & Contribution */}
        <section className="contribution-section">
          <section className="tiers-section">
            <h2 className="tiers-title">🎬 Cinevestor Contribution Tiers</h2>
            <div className="tiers-grid">
              {tiers.map((tier, index) => (
                <div className="tier-card" key={index}>
                  <div className="tier-header">
                    <span className="tier-icon">{tier.icon}</span>
                    <h3>{tier.name}</h3>
                  </div>
                  <div className="tier-details">
                    <p><strong>Contribution:</strong> {tier.range}</p>
                    <p><strong>Potential Profit:</strong> {tier.profit}</p>
                  </div>
                </div>
              ))}
            </div>
          </section>

          <div className="container">
            <div className="contribution-box">
              <h2>Film Contribution Opportunity</h2>
              <p>
                Explore the chance to support our film project and potentially
                achieve profits of up to 25% within 12-18 months.
                It's important to note that this opportunity does not entail 
                acquiring equity or ownership stakes.
              </p>
              <a href="/explore" className="button primary my-10">View Current Projects</a>
            </div>
          </div>
        </section>
{/* Scrolling Testimonials Section */}
<section className="testimonials-section">
  <div className="container">
    <h2 className="section-title text-center">
      What Our Contributors Say
    </h2>

   
      <div
     className="testimonial-marquee"
     ref={marqueeRef}
    onWheel={handleWheel}>

      <div className="testimonial-marquee-track">
        {[...testimonials, ...testimonials].map((t, index) => (
          <div className="testimonial-card" key={index}>
            <p className="testimonial-text">“{t.text}”</p>
            <div className="testimonial-user">
              <div className="avatar">
                {t.name.charAt(0)}
              </div>
              <div>
                <h4 className="testimonial-name">{t.name}</h4>
                <span className="testimonial-city">{t.city}</span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  </div>
</section>


        {/* FAQ Section */}
        <section className="faq-section">
          <div className="container">
            <h2 className="section-title text-center">Frequently Asked Questions</h2>
            <div className="faq-accordion">
              {faqs.map((faq, index) => (
                <FAQItem
                  key={index}
                  question={faq.question}
                  answer={faq.answer}
                  isOpen={openFAQ === index}
                  onClick={() => toggleFAQ(index)}
                />
              ))}
            </div>
          </div>
        </section>


        {/* --- 2. NEW DISCLAIMER SECTION --- */}
        <div className="legal-disclaimer-container">
          <div className="container">
            <p className="legal-disclaimer-text">
              <strong>Disclaimer:</strong> Cinevestor is a creative collaboration platform, 
              not an investment portal. Profit sharing (up to 25%) is not guaranteed and 
              depends on project success. Contributions are non-refundable except as per 
              Agreement. By using this platform, you agree to our{" "}
              <a href="/terms" className="legal-link">Terms</a> and{" "}
              <a href="/privacy" className="legal-link">Privacy Policy</a>.
            </p>
          </div>
        </div>
{/* WhatsApp Floating Button */}
<a
  href="https://wa.me/919145594704?text=Hello%20Cinevestor,%20I%20want%20to%20know%20more%20about%20your%20film%20projects."
  className="whatsapp-float-btn"
  target="_blank"
  rel="noopener noreferrer"
>
  <i className="fab fa-whatsapp"></i>
</a>



{/* Email Floating Button */}
<div className="email-float-container">
  <span className="email-float-label">Subscribe</span>
  <button
  className="email-float-btn"
  onClick={() => setShowNewsletter(true)}
>
  <i className="fas fa-envelope"></i>
</button>

</div>

{/* Newsletter Popup */}
{/* Newsletter Popup */}

{showNewsletter && (
  <div
    className="newsletter-overlay"
    onClick={() => setShowNewsletter(false)}
  >
    <div
      className="newsletter-card"
      onClick={(e) => e.stopPropagation()}
    >
      <span
        className="newsletter-close"
        onClick={() => setShowNewsletter(false)}
      >
        ×
      </span>

      <h2 className="newsletter-title">📩 Cinevestor Newsletter</h2>
      <span className="newsletter-badge">NEW</span>

      <p className="newsletter-desc">
        Get exclusive updates on new film projects, blogs & opportunities.
      </p>

      <p className="newsletter-trust">
        No spam • Unsubscribe anytime
      </p>

      <form
        onSubmit={async (e) => {
          e.preventDefault();
          const email = e.target.email.value;

          try {
            const response = await fetch(
            "/api/subscribe",
            {
              method: "POST",
              headers: {
                "Content-Type": "application/json",
              },
              body: JSON.stringify({ email }),
            }
          );

          const data = await response.json();




            if (data.status === "success") {
  alert("✅ Subscribed successfully!");
} else if (data.status === "already_subscribed") {
  alert("⚠️ Email already exists!");
} else {
  alert("❌ Something went wrong.");
}

            setShowNewsletter(false);
          } catch (error) {
            alert("❌ Server error. Please try again.");
          }
        }}
      >
        <input
        type="email"
        name="email"
        placeholder="Enter your email"
        autoComplete="email"
        required
      />

        <button type="submit">Subscribe</button>
      </form>
    </div>
  </div>
)}



        <Footer />
      </div>
    </>
  );
};

export default Home;